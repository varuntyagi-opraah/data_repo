"""Rebuild the five public graph and post-level CSVs from an Opraah workspace."""
import argparse
import csv
import re
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import parse_qs, urlsplit

CONTACT_OR_LINK = re.compile(
    r'[\w.%+-]+@[\w.-]+\.[A-Za-z]{2,}|(?<![\w-])(?:\+?91[ -]?)?[6-9]\d{9}(?![\w-])|https?://|www\.',
    re.IGNORECASE,
)
IG_POST = re.compile(r'/(p|reel|tv)/([\w-]+)/?')
VIDEO_ID = re.compile(r'[A-Za-z0-9_-]{11}')
GRADE_A = re.compile(r'(.+?) \[.+?\] (\d{4}-\d{2}-\d{2}) (https?://\S+)')


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        yield from csv.DictReader(stream)


def public_label(value):
    return '' if CONTACT_OR_LINK.search(value) else value.strip()


def spreadsheet_text(value):
    text = str(value)
    if text.lstrip().startswith(('=', '+', '-', '@')) and not text.replace('-', '').isdecimal():
        return "'" + text
    return text


def write_csv(path, columns, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(columns)
        for row in rows:
            writer.writerow(spreadsheet_text(row.get(column, '')) for column in columns)


def public_post_url(url):
    parsed = urlsplit(url)
    if parsed.hostname == 'www.instagram.com':
        match = IG_POST.fullmatch(parsed.path)
        if match:
            return f'https://www.instagram.com/{match[1]}/{match[2]}/'
    if parsed.hostname == 'www.youtube.com':
        if parsed.path == '/watch':
            video_id = parse_qs(parsed.query).get('v', [''])[0]
        else:
            video_id = parsed.path.rsplit('/', 1)[-1]
        if VIDEO_ID.fullmatch(video_id):
            return f'https://www.youtube.com/watch?v={video_id}'
    raise ValueError('Unrecognized public post URL')


def add_observation(records, key, values):
    row = records.setdefault(key, {})
    for field in row.keys() & values.keys():
        if row[field] != values[field]:
            raise ValueError(f'Conflicting {field} observations for {key}')
    row.update(values)


def reel_url(url):
    canonical = public_post_url(url)
    if urlsplit(canonical).hostname != 'www.instagram.com':
        raise ValueError('Expected an Instagram post')
    shortcode = canonical.rstrip('/').rsplit('/', 1)[1]
    return f'https://www.instagram.com/reel/{shortcode}/'


def build_reels(source, output):
    records = {}
    handles = defaultdict(set)
    for row in read_csv(source / 'play_counts_all_reels.csv'):
        url = reel_url(row['reel_link'])
        handles[url].add(row['instagram_handle'])
        add_observation(records, url, {
            'reel_url': url,
            'published_date': row['posted_date'],
            'play_count': row['play_count'],
            'play_observed_utc': row['play_count_fetched_utc'],
            'play_source': row['play_count_source_file'].split('/')[0],
            'play_status': row['status'],
            'play_snapshot_likes': row['likes_apify'],
            'play_snapshot_comments': row['comments_apify'],
            'reel_song_credit': public_label(row['song']),
        })
    for row in read_csv(source / 'instagram_reels_views_since_2026-01-01.csv'):
        url = reel_url(row['reel_url'])
        handles[url].add(row['instagram_handle'])
        # The play archive is the primary publication-date source where both exports refer to a reel.
        records.setdefault(url, {'reel_url': url, 'published_date': row['posted_date_ist']})
        add_observation(records, url, {
            'views_export_count': row['views'],
            'views_export_likes': row['likes'],
            'views_export_comments': row['comments'],
            'views_export_duration_seconds': row['duration_s'],
            'views_export_status': row['status'],
        })
    for url, record in records.items():
        if any(not re.fullmatch(r'[A-Za-z0-9._]+', handle) for handle in handles[url]):
            raise ValueError(f'Unexpected Instagram handle for {url}')
        record['instagram_handles'] = '; '.join(sorted(handles[url]))
    columns = [
        'instagram_handles', 'reel_url', 'published_date', 'play_count', 'play_observed_utc',
        'play_source', 'play_status', 'play_snapshot_likes', 'play_snapshot_comments',
        'reel_song_credit', 'views_export_count', 'views_export_likes', 'views_export_comments',
        'views_export_duration_seconds', 'views_export_status',
    ]
    rows = sorted(records.values(), key=lambda r: (r['instagram_handles'].casefold(), r['published_date'], r['reel_url']))
    write_csv(output / 'instagram-reel-metrics.csv', columns, rows)


def build_videos(source, output):
    records = {}
    names = defaultdict(set)
    metrics = ['type', 'published_ist', 'duration_s', 'views', 'likes', 'comments', 'fetched_at_utc']
    for row in read_csv(source / 'youtube_videos_since_2026-01-01.csv'):
        video_id = row['video_id']
        if not VIDEO_ID.fullmatch(video_id):
            raise ValueError('Unrecognized YouTube ID')
        record = {field: row[field] for field in metrics}
        record.update(channel_id=row['channel_id'], channel_name=public_label(row['channel']),
                      video_url=f'https://www.youtube.com/watch?v={video_id}')
        add_observation(records, video_id, record)
        name = public_label(row['creator'])
        if name:
            names[video_id].add(name)
    for video_id, record in records.items():
        record['creator_names'] = '; '.join(sorted(names[video_id]))
    rows = sorted(records.values(), key=lambda r: (r['channel_id'], r['published_ist'], r['video_url']))
    write_csv(output / 'youtube-upload-metrics.csv', ['creator_names', 'channel_name', 'channel_id', 'video_url', *metrics], rows)


def build_graph(source, output):
    edges = set()
    brands = []
    disclosed_creators = set()
    for row in read_csv(source / 'brands_master.csv'):
        brand = public_label(row['brand'])
        if not brand:
            continue
        sector = 'Lifestyle' if brand.casefold() in ('xyxx', 'xyxxcrew') else row['sector']
        references = set()
        for item in filter(None, row['creators_with_disclosed_work_A'].split(' | ')):
            match = GRADE_A.fullmatch(item)
            if not match:
                raise ValueError(f'Unexpected grade A evidence format for {brand}')
            creator = public_label(match[1])
            if creator:
                references.add((brand, creator, match[2], public_post_url(match[3])))
                disclosed_creators.add(creator)
        edges.update(references)
        brands.append(dict(brand=brand, sector=sector, disclosed_post_references=len(references)))
    write_csv(output / 'brands.csv', ['brand', 'sector', 'disclosed_post_references'],
              sorted(brands, key=lambda row: row['brand'].casefold()))
    columns = ['brand', 'creator_name', 'post_date', 'proof_url']
    ordered = sorted(edges, key=lambda t: (t[0].casefold(), t[1].casefold(), t[2], t[3], t[0], t[1]))
    write_csv(output / 'disclosed-brand-posts.csv', columns, (dict(zip(columns, edge)) for edge in ordered))

    profiles = set()
    for row in read_csv(source / 'creators_master.csv'):
        creator = public_label(row['name'])
        handles = {s.strip()[1:] for s in row['ig_handles'].split(';') if re.fullmatch(r'@[\w.]+', s.strip())}
        if creator and (handles or creator in disclosed_creators):
            profiles.add((creator, '; '.join(sorted(handles)), public_label(row['categories'])))
    columns = ['creator_name', 'instagram_handles', 'content_categories']
    ordered = sorted(profiles, key=lambda t: (t[0].casefold(), t[1], t[2], t[0]))
    write_csv(output / 'creator-profiles.csv', columns, (dict(zip(columns, row)) for row in ordered))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workspace', type=Path, required=True, help='Directory containing opraah_data and knowledge_graphs')
    parser.add_argument('--output', type=Path, default=Path(__file__).resolve().parents[1], help='Public repository root')
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    # Validate and stage every CSV before replacing existing output files.
    with TemporaryDirectory(dir=args.output) as temporary:
        staged = Path(temporary)
        source = args.workspace / 'opraah_data/wrapped_2026'
        evidence = staged / 'wrapped/2026/evidence'
        build_reels(source, evidence)
        build_videos(source, evidence)
        build_graph(args.workspace / 'knowledge_graphs/opraah_knowledge_base', staged / 'knowledge-graph')
        for path in sorted(staged.rglob('*.csv')):
            relative = path.relative_to(staged)
            target = args.output / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            path.replace(target)
            print(relative)


if __name__ == '__main__':
    main()
