"""Reserve one research owner per known creator across weekly submissions."""
import argparse
import csv
import re
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlsplit

HERE = Path(__file__).resolve().parent
BATCHES = [f'M{i:02}' for i in range(1, 31)]
FIELDS = ['batch_id', 'creator_name', 'primary_profile_url', 'instagram_handles',
          'youtube_channel_ids', 'youtube_handles', 'aliases']
LEDGER = FIELDS + ['lead_id', 'status', 'claimed_at_utc', 'source_file', 'source_row']
REVIEW = FIELDS + ['source_file', 'source_row', 'reason', 'match']


def read(path, required):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream)
        if not set(required).issubset(reader.fieldnames or []):
            raise ValueError(f'{path}: missing columns {set(required) - set(reader.fieldnames or [])}')
        return list(reader)


def write(path, fields, rows):
    temp = path.with_suffix('.tmp')
    with temp.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(rows)
    temp.replace(path)


def normalize(value):
    return ' '.join(unicodedata.normalize('NFKC', value).casefold().split())


def parts(value):
    return [item.strip() for item in value.split('|') if item.strip()]


def profile_key(url):
    parsed = urlsplit(url if '://' in url else 'https://' + url)
    path = unquote(parsed.path).strip('/').split('/')
    if parsed.hostname in ('instagram.com', 'www.instagram.com') and len(path) == 1:
        return 'ig/' + path[0].lstrip('@').lower()
    if parsed.hostname in ('youtube.com', 'www.youtube.com', 'm.youtube.com'):
        if path[0].startswith('@'):
            return 'yt/' + path[0][1:].casefold()
        if len(path) == 2 and path[0] == 'channel':
            return 'yt-id/' + path[1]
        if len(path) == 2 and path[0] in ('user', 'c'):
            return 'yt-' + path[0] + '/' + path[1].lstrip('@').casefold()
        if len(path) == 1 and path[0] not in ('watch', 'live', 'shorts', 'playlist', 'feed'):
            return 'yt-path/' + path[0].casefold()
    raise ValueError('Provide an Instagram profile or YouTube channel URL')


def identity(row):
    if not row['creator_name'].strip():
        raise ValueError('Missing creator name')
    names = {normalize(n) for n in [row['creator_name'], *parts(row['aliases'])]}
    accounts = {profile_key(row['primary_profile_url'].strip())}
    for field, prefix in [('instagram_handles', 'ig/'), ('youtube_handles', 'yt/'),
                          ('youtube_channel_ids', 'yt-id/')]:
        for value in parts(row[field]):
            key = value if prefix == 'yt-id/' else value.lstrip('@').casefold()
            accounts.add(prefix + key)
    for key in accounts:
        if key.startswith('yt-id/'):
            valid = re.fullmatch(r'yt-id/UC[A-Za-z0-9_-]{22}', key)
        elif key.startswith('ig/'):
            valid = re.fullmatch(r'ig/[a-z0-9._]{1,30}', key) and key not in {
                'ig/p', 'ig/reels', 'ig/reel', 'ig/stories', 'ig/explore', 'ig/accounts'}
        else:
            valid = re.fullmatch(r'yt(?:-path|-user|-c)?/[\w.-]+', key)
        if not valid:
            raise ValueError('Check profile URL, handles or channel IDs')
    return accounts, names


def run(args):
    folder = args.workspace
    inbox = folder / 'inbox'
    queues = folder / 'queues'
    inbox.mkdir(parents=True, exist_ok=True)
    queues.mkdir(exist_ok=True)
    ledger_path = folder / 'ledger.csv'
    ledger = read(ledger_path, LEDGER) if ledger_path.exists() else []
    blocked = {r['account_key']: r['source_groups']
               for r in read(args.accounts, ['account_key', 'source_groups'])}
    names = {normalize(r['name_search_key']): r['source_groups']
             for r in read(args.names, ['name_search_key', 'source_groups'])}
    owners, known_names = {}, {}
    ids = set()
    for record in ledger:
        lead = record['lead_id']
        if lead in ids or record['batch_id'] not in BATCHES:
            raise ValueError(f'Invalid or repeated ledger entry {lead}')
        ids.add(lead)
        accounts, aliases = identity(record)
        for key in accounts:
            if key in owners:
                raise ValueError(f'Ledger collision on {key}: {lead} and {owners[key]}')
            owners[key] = lead
        for name in aliases:
            known_names[name] = lead
    review = []
    new = 0
    now = datetime.now(timezone.utc).isoformat(timespec='seconds')
    for file in sorted(inbox.glob('*.csv')):
        for number, row in enumerate(read(file, FIELDS), 2):
            row.update(source_file=file.name, source_row=number)
            batch = row['batch_id']
            if batch not in BATCHES:
                raise ValueError(f'{file}:{number}: batch_id must be M01 through M30')
            try:
                accounts, aliases = identity(row)
            except ValueError as exc:
                review.append(dict(row, reason=str(exc), match=''))
                continue
            existing = {owners[k] for k in accounts if k in owners}
            roster = {blocked[k] for k in accounts if k in blocked}
            similar = {names[n] for n in aliases if n in names}
            similar.update(known_names[n] for n in aliases if n in known_names)
            if roster or existing or similar:
                reason = 'existing account' if roster else 'already reserved' if existing else 'name review'
                review.append(dict(row, reason=reason, match=' | '.join(sorted(roster | existing | similar))))
                continue
            number_id = 1
            while f'{batch}-{number_id:03}' in ids:
                number_id += 1
            lead = f'{batch}-{number_id:03}'
            ids.add(lead)
            ledger.append(dict(row, lead_id=lead, status='reserved', claimed_at_utc=now))
            for key in accounts:
                owners[key] = lead
            for name in aliases:
                known_names[name] = lead
            new += 1
    write(ledger_path, LEDGER, ledger)
    write(folder / 'review.csv', REVIEW, review)
    for batch in BATCHES:
        write(queues / f'{batch}.csv', LEDGER, [r for r in ledger
              if r['batch_id'] == batch and r['status'] == 'reserved'])
    print(f'{new} new reservations, {len(ledger)} total recorded, {len(review)} review rows.')
    print(f'Check {folder / "review.csv"} and send each researcher their own queue.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('workspace', type=Path, help='Permanent private folder for the ledger and weekly inbox')
    parser.add_argument('--names', type=Path, required=True, help='Internal name check CSV')
    parser.add_argument('--accounts', type=Path, default=HERE / 'screening-accounts.csv')
    args = parser.parse_args()
    try:
        run(args)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
