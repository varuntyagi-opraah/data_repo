"""Rebuild both public workbooks from the Opraah workspace and its reviewed inputs."""
import argparse
import csv
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
EMAIL = re.compile(r"[\w.+-]+@[\w.-]+\.[a-z]{2,}", re.I)
SIGNED = re.compile(r"(?:access_token|api_key|x-amz-signature|x-goog-signature|signature|oh|oe)=", re.I)


def records(sheet):
    rows = iter(sheet.values)
    headers = next(rows)
    return [dict(zip(headers, row)) for row in rows if row and row[0] is not None]


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def index(rows, key):
    result = {}
    for row in rows:
        value = key(row)
        if not value or value in result:
            raise ValueError(f"Ambiguous source key: {value}")
        result[value] = row
    return result


def project(row, fields):
    return {field: row[field] for field in fields}


def value_for_export(value):
    if not isinstance(value, str):
        return value
    if SIGNED.search(value) or '/Users/' in value:
        return None
    value = EMAIL.sub('', value).strip()
    if value.startswith(('https://', 'http://')) and not re.search(r'\s', value):
        url = urlsplit(value)
        keep = [(k, v) for k, v in parse_qsl(url.query) if k == 'v' and url.hostname in ('youtube.com', 'www.youtube.com', 'm.youtube.com')]
        value = urlunsplit((url.scheme, url.netloc, url.path, urlencode(keep), ''))
    return value or None


def table(book, title, data):
    rows = list(data)
    headers = list(rows[0])
    sheet = book.create_sheet(title)
    sheet.append(headers)
    for row_number, row in enumerate(rows, 2):
        values = [value_for_export(row.get(h)) for h in headers]
        sheet.append(values)
        for col, value in enumerate(values, 1):
            if isinstance(value, str) and value.startswith('='):
                sheet.cell(row_number, col).data_type = 's'
    sheet.freeze_panes = 'B2'
    sheet.auto_filter.ref = sheet.dimensions
    sheet.sheet_view.showGridLines = False
    sheet.row_dimensions[1].height = 27
    for col, heading in enumerate(headers, 1):
        cell = sheet.cell(1, col)
        cell.font = Font(name='Calibri', bold=True, color='FFFFFF')
        cell.fill = PatternFill('solid', fgColor='25344A')
        sample = (len(str(sheet.cell(i, col).value or '')) for i in range(2, min(32, sheet.max_row) + 1))
        sheet.column_dimensions[get_column_letter(col)].width = min(54, max(14, len(heading) + 3, max(sample, default=0) + 2))
    return sheet


def new_book():
    book = Workbook()
    book.remove(book.active)
    return book


def main_roster(source, songs_file, out):
    original = load_workbook(source, read_only=True, data_only=True)
    songs = index(read_csv(songs_file), lambda r: (r['vendor_code'].strip(), r['platform']))
    matched = set()
    book = new_book()
    for platform, source_tab in [('Instagram', 'Instagram'), ('YouTube', 'YouTube (2)')]:
        data = []
        for row in records(original[source_tab]):
            key = (str(row['Vendor code']).strip(), platform)
            song = songs[key]
            if key in matched:
                raise ValueError(f"Repeated roster assignment: {key}")
            matched.add(key)
            name = str(row['Creator name'])
            public = {'Creator': row.get('ig_handle') if EMAIL.search(name) else name,
                      'Wrapped soundtrack': song['song'], 'Soundtrack artist': song['artist'],
                      'Selection basis': song['selection'], 'Requested song': song['requested_song'],
                      'Requested artist': song['requested_artist'],
                      'Requested reel count': int(song['requested_reel_count']) if song['requested_reel_count'].isdigit() else None,
                      'Song evidence status': song['song_evidence_status']}
            for field, value in row.items():
                if field in ('Instagram','YouTube','IG followers','YT subscribers','Wrapped niche','web_highlights','web_highlight_sources') or field.startswith(('ig_', 'yt_', 'best_brand_', 'best_month_', 'total_views_', 'disclosed_brand', 'fav_brand')):
                    if field not in ('ig_followers_source','ig_highlights','disclosed_brand_posts_detail','ig_disclosed_brand_posts_detail'):
                        public[field] = value
            data.append(public)
        table(book, platform, data)
    if matched != songs.keys():
        raise ValueError('Soundtracks and platform roster keys differ')
    original.close()
    book.save(out)


def extra_roster(source, songs_file, youtube, out):
    original = load_workbook(source, read_only=True, data_only=True)
    songs = index(read_csv(songs_file), lambda r: r['creator_name'].strip().casefold())
    coverage = index(records(original['1_Creator_coverage']),lambda r: r['roster_name'].strip().casefold())
    summary = json.loads((youtube/'summary.json').read_bytes())
    yt = index(summary['creators_with_youtube'],lambda r:r['creator'].casefold())
    no_yt = {r['creator'].casefold() for r in summary['no_youtube_user_confirmed']}
    if set(coverage) != set(songs) or set(yt) & no_yt or set(yt) | no_yt != set(coverage):
        raise ValueError('Supplemental creator names disagree')
    book = new_book()
    creator_rows = []
    for key, row in coverage.items():
        song = songs[key]
        info = yt.get(key)
        creator_rows.append({
            'Creator': row['roster_name'], 'Instagram handle': row['instagram_handle'],
            'Identity status': row['instagram_status'], 'Review status': row['readiness'],
            'Instagram coverage': row['ig_coverage_status'], 'Wrapped soundtrack': song['song'],
            'Artist': song['artist'], 'Selection basis': song['selection'],
            'Credited reels': song['credited_reels'], 'YouTube applicability': 'Observed' if info else 'No channel confirmed by roster owner',
            'YouTube channels': len(info['channels']) if info else None,
            'Returned public videos': info['public_videos_published_in_window_returned'] if info else None,
            'Observed YouTube views': info['sum_observed_views_on_returned_window_videos'] if info else None,
            'Catalogue reconciliation pending': info['catalogue_count_reconciliation_pending'] if info else None,
        })
    table(book, 'Creators and soundtracks', creator_rows)
    fields = {
        '3_Platform_summaries': ('Prior platform summaries', lambda k: 'thumbnail' not in k and k != 'caveat'),
        '2_Content_evidence': ('Prior content evidence', lambda k: k in ('roster_name','platform','window_status','url','published_at','format','views_observed','likes_observed','comments_observed','retrieved_at','audio_status','song_title','song_artist','is_disclosed_paid','brand','confidence')),
        '4_Songs': ('Observed song usage', lambda k: k not in ('song_credit_source_urls','supporting_content_urls')),
        '5_Brand_evidence': ('Brand evidence', lambda k: k in ('roster_name','platform','brand','content_url','published_at','format','views_observed','retrieved_at','relationship_type','confidence')),
    }
    for tab, (title, keep) in fields.items():
        rows = records(original[tab]); selected = [k for k in rows[0] if keep(k)]
        table(book,title,[project(r,selected) for r in rows])
    videos = []
    for ch in summary['channel_results']:
        with (youtube/(ch['handle']+'.json')).open() as stream:
            channel = json.load(stream)
        for video in channel['videos']:
            videos.append({'Creator':ch['creator'],'Channel':ch['handle'], **project(video,('video_id','url','published_at_ist','views_observed','likes_observed','comments_observed','duration_iso8601','shorts_classification','music_title','music_artist','statistics_observed_at_utc'))})
    if len(videos) != sum(r['public_videos_published_in_window_returned'] for r in yt.values()):
        raise ValueError('Video evidence and summary counts disagree')
    table(book,'Verified YouTube videos',videos)
    original.close()
    book.save(out)


def app_metrics(workspace, dest):
    """Match the app's soundtrack references to the catalog by audio-file fingerprint."""
    app = workspace / 'internal-current/internal-fe/internal-fe/apps/op-wrapped-2026'
    profile_data = json.loads((app/'data/sheet-snapshot.json').read_bytes())
    manifest = json.loads((app/'deploy/soundtrack-manifest.json').read_bytes())
    catalog = workspace / 'opraah_data/wrapped_2026/downloads/OP Wrapped 2026 Songs - Compact'
    labels = {}
    for row in read_csv(catalog/'creator_songs_2026.csv'):
        audio = row['audio_file']
        if audio:
            label = (row['song'], row['artist'])
            if audio in labels and labels[audio] != label:
                raise ValueError('Conflicting catalog labels')
            labels[audio] = label
    tracks = {}
    for audio, label in labels.items():
        fingerprint = hashlib.sha256((catalog/audio).read_bytes()).hexdigest()
        if fingerprint in tracks and tracks[fingerprint] != label:
            raise ValueError('Audio fingerprint has multiple titles')
        tracks[fingerprint] = label
    profiles = []
    for creator in profile_data['creators'].values():
        track = manifest['creators'][creator['id']]
        song, artist = tracks[manifest['tracks'][track]['sha256']]
        for account in creator['platforms']:
            name = creator['name']
            engagement = account.get('engagement') or {}
            profiles.append({
                'creator': account['handle'] if EMAIL.search(name) else name,
                'platform': account['platform'], 'handle': account['handle'],
                'app_soundtrack': song, 'app_artist': artist, 'followers': account['followers'],
                'app_views': account['views'], 'best_month': account['bestMonth'],
                'best_month_views': account['bestMonthViews'],
                'disclosed_post_count': account['disclosedPosts'],
                **{'engagement_' + k: engagement.get(k) for k in ('posts','trackedPosts','views','likes','comments')},
            })
    with dest.open('w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(profiles[0]), lineterminator='\n')
        writer.writeheader()
        for row in profiles:
            writer.writerow({k: value_for_export(v) for k,v in row.items()})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('workspace', type=Path)
    parser.add_argument('downloads', type=Path)
    args = parser.parse_args()
    src = args.workspace / 'data_repo/wrapped/2026'
    dest = ROOT / 'wrapped/2026'
    extra = Path('additional-18-creators')
    main_roster(src/'opraah_wrap_2026.xlsx',args.workspace/'wrapped_workspace/creator_songs_2026_with_reel_timing.csv',dest/'opraah_wrap_2026.xlsx')
    extra_roster(src/extra/'18-creators-reviewed.xlsx',args.downloads/'OP_Wrapped_2026_18_Soundtrack_Links.csv',src/extra/'youtube',dest/extra/'18-creators-reviewed.xlsx')
    app_metrics(args.workspace,dest/'app-profile-metrics.csv')
