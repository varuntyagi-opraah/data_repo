"""Checks the 2026 OP Wrapped workbook against the sheet and the raw data. Run with the python that has openpyxl:
   /Library/Frameworks/Python.framework/Versions/3.11/bin/python3 -B wrapped_verify.py"""
import csv, collections, glob, os, re, sys
from openpyxl import load_workbook
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wrapped_yt as W
OUT = os.path.expanduser('~/Downloads/opraah_data/wrapped_2026/')
ok = True


def chk(label, cond, extra=''):
    global ok
    print(('PASS' if cond else 'FAIL'), '-', label, extra)
    ok &= bool(cond)


w1 = load_workbook(os.path.expanduser('~/Downloads/2026_OP_Wrapped_FINAL.xlsx'))
w2 = load_workbook(os.path.expanduser('~/Downloads/opraah_data/2026_OP_Wrapped_FINAL.xlsx'))
chk('both workbook copies have the same sheets', w1.sheetnames == w2.sheetnames, w1.sheetnames)
same = all([[c.value for c in r] for r in w1[n].iter_rows()] == [[c.value for c in r] for r in w2[n].iter_rows()] for n in w1.sheetnames)
chk('both workbook copies have identical cells', same)
sheet = W.read_xlsx(W.SHEET)
T = {}
for tab in ('Instagram', 'YouTube'):
    ws = w1[tab]
    head = [c.value for c in ws[1]]
    rows = [[c.value for c in r] for r in ws.iter_rows(min_row=2)]
    T[tab] = (head, rows)
    csvr = list(csv.DictReader(open(OUT + f'2026_OP_Wrapped_FINAL_{tab}.csv', encoding='utf-8-sig')))
    chk(f'{tab}: rows {len(rows)} == sheet {len(sheet[tab])} == csv {len(csvr)}', len(rows) == len(sheet[tab]) == len(csvr))
    chk(f'{tab}: header == csv header', head == list(csvr[0].keys()))
    orig = list(sheet[tab][0].keys())
    chk(f'{tab}: original sheet columns first and in order', head[:len(orig)] == orig)
    bad = sum(1 for r, s in zip(rows, sheet[tab]) for k in ('Creator name', 'Vendor code', 'Instagram', 'YouTube', 'POC', 'Vertical')
              if k in orig and (r[head.index(k)] or None) != (s.get(k) or None))
    chk(f'{tab}: name / vendor code / links / POC / vertical identical to the sheet', bad == 0, f'(mismatches {bad})')
    chk(f'{tab}: no cell over 32,767 characters', not any(isinstance(v, str) and len(v) > 32767 for r in rows for v in r))
    chk(f'{tab}: no nan/None text, no text starting with "="', not [1 for r in rows for v in r if isinstance(v, str) and (v.strip().lower() in ('nan', 'none', 'null') or v.startswith('='))])
    chk(f'{tab}: no duplicate column names', len(set(head)) == len(head))
guide = [[c.value for c in r] for r in w1['Column guide'].iter_rows(min_row=2)]
described = {g[0] for g in guide if g and g[0]}
for tab in T:
    miss = [h for h in T[tab][0] if h not in described]
    chk(f'{tab}: every column is described in the Column guide', not miss, miss[:5])
# Instagram tab vs an independent sum of play counts
pc = list(csv.DictReader(open(OUT + 'play_counts_all_reels.csv', encoding='utf-8-sig')))
views, cnt, tot, best = collections.defaultdict(int), collections.Counter(), collections.Counter(), {}
for r in pc:
    for vc in r['vendor_code'].split(' / '):
        vc = vc.strip()
        tot[vc] += 1
        if r['status'] == 'ok':
            views[vc] += int(r['play_count'])
            cnt[vc] += 1
            if vc not in best or int(r['play_count']) > best[vc]:
                best[vc] = int(r['play_count'])
head, rows = T['Instagram']
H = head.index
bad = [r[H('Vendor code')] for r in rows if (r[H('ig_views_2026')] or 0) != views.get(r[H('Vendor code')], 0)]
chk('Instagram: ig_views_2026 equals an independent sum for every creator', not bad, bad[:3])
bad = [r[H('Vendor code')] for r in rows if (r[H('ig_reels_2026_with_views')] or 0) != cnt.get(r[H('Vendor code')], 0)]
chk('Instagram: reel counts equal the independent count', not bad, bad[:3])
bad = [r[H('Vendor code')] for r in rows if (r[H('ig_reels_in_list_A')] or 0) != tot.get(r[H('Vendor code')], 0)
       or (r[H('ig_reels_without_play_count')] or 0) != tot.get(r[H('Vendor code')], 0) - cnt.get(r[H('Vendor code')], 0)]
chk('Instagram: reels in list A and reels without a count are consistent', not bad, bad[:3])
bad = [r[H('Vendor code')] for r in rows if r[H('Vendor code')] in best and r[H('ig_top_reel_views')] != best[r[H('Vendor code')]]]
chk('Instagram: top reel views are the maximum for every creator', not bad, bad[:3])
print('   Instagram: total views', sum((r[H('ig_views_2026')] or 0) for r in rows), '| creators with views', sum(1 for r in rows if r[H('ig_views_2026')]),
      '| reels with a count', sum((r[H('ig_reels_2026_with_views')] or 0) for r in rows), '| reels without', sum((r[H('ig_reels_without_play_count')] or 0) for r in rows))
print('   Instagram: top-reel songs filled', sum(1 for r in rows if r[H('ig_top_reel_song')] and not str(r[H('ig_top_reel_song')]).startswith('not')), 'of', sum(1 for r in rows if r[H('ig_top_reel')]))
# YouTube tab: YouTube numbers vs the YouTube summary (a channel shared by two creators counts each video once)
ytv = {}
for r in csv.DictReader(open(OUT + 'youtube_summary_since_2026-01-01.csv', encoding='utf-8-sig')):
    if r['sheet_tab'] == 'YouTube' and r['channel_id']:
        ytv[r['vendor_code']] = ytv.get(r['vendor_code'], 0) + int(r['all_views_total'] or 0)
head, rows = T['YouTube']
H = head.index
bad = [r[H('Vendor code')] for r in rows if (r[H('yt_views_2026')] or 0) != ytv.get(r[H('Vendor code')], 0)]
chk('YouTube: yt_views_2026 equals the YouTube summary for every creator', not bad, bad[:3])
st = collections.Counter(r[H('ig_data_status')] for r in rows)
print('   YouTube tab, Instagram block status:', dict(st))
# YouTube-tab Instagram numbers vs the raw Meta files
import json
ig_bad = []
for r in rows:
    h = (re.search(r'instagram\.com/([A-Za-z0-9._]+)', r[H('Instagram')] or '') or [0, ''])[1].lower().rstrip('.')
    p = OUT + f'meta_views_ytig/{h}.json'
    if h and os.path.exists(p):
        d = json.load(open(p))
        if not d['error']:
            s = sum(i['view_count'] for i in d['items'] if i.get('view_count') is not None)
            if (r[H('ig_views_2026')] or 0) != s:
                ig_bad.append(h)
chk('YouTube tab: ig_views_2026 equals the raw Meta file sum for every YouTuber read so far', not ig_bad, ig_bad[:3])
print('ALL CHECKS PASSED' if ok else 'SOME CHECKS FAILED')
