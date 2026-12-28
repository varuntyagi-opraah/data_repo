"""Search creators_master.csv for a brief. Examples:
  python3 find.py --category Beauty --city Delhi --language Hindi --exclude-sector Skincare --min-followers 200000
  python3 find.py --category "Technology & AI" --no-review --set Exclusive
  python3 find.py --brand Meesho            (who has worked with a brand, A and B separately)
"""
import argparse, csv, os, re
ap = argparse.ArgumentParser()
for a in ("category", "city", "language", "tag", "team", "set", "name", "exclude-sector", "brand"):
    ap.add_argument("--" + a)
ap.add_argument("--min-followers", type=int, default=0)
ap.add_argument("--no-review", action="store_true", help="drop creators whose safety status says REVIEW")
ap.add_argument("--no-notes", action="store_true", help="also drop creators with content notes (alcohol, political, profanity, sexualised, claim wording)")
ap.add_argument("--allow-unassessed", action="store_true", help="keep creators whose safety status is CANNOT ASSESS")
ap.add_argument("--limit", type=int, default=25)
a = ap.parse_args()
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "creators_master.csv"), encoding="utf-8-sig")))
has = lambda v, q: not q or re.search(re.escape(q), v or "", re.I)
out = []
for r in rows:
    if not (has(r["categories"], a.category) and has(r["city"], a.city) and has(r["languages"], a.language) and has(r["tags"], a.tag)
            and has(r["team"], a.team) and has(r["set"], a.set) and has(r["name"], a.name)):
        continue
    if int(r["ig_followers"] or 0) + int(r["yt_subscribers"] or 0) < a.min_followers:
        continue
    if a.exclude_sector and has(r["recent_sectors_A"] + ";" + r["recent_sectors_B"], a.exclude_sector):
        continue
    if a.no_review and r["safety_status"].startswith("REVIEW"):
        continue
    if a.no_notes and r["safety_status"].startswith("CONTENT"):
        continue
    if "CANNOT" in r["safety_status"] and not a.allow_unassessed and (a.no_review or a.exclude_sector):
        continue
    if a.brand and not (has(r["brands_disclosed_A"], a.brand) or has(r["brands_likely_B_only"], a.brand)):
        continue
    out.append(r)
out.sort(key=lambda r: -(int(r["ig_followers"] or 0) + int(r["yt_subscribers"] or 0)))
print(f"{len(out)} match(es); showing {min(len(out), a.limit)}")
for r in out[:a.limit]:
    print(f"- {r['name']} [{r['set']}/{r['team']}] {r['city']} | {r['categories']} | {r['languages']} | IG {int(r['ig_followers'] or 0):,} YT {int(r['yt_subscribers'] or 0):,}")
    print(f"    A: {r['brands_disclosed_A'][:150] or '-'} | B only: {r['brands_likely_B_only'][:100] or '-'}")
    print(f"    safety: {r['safety_status'][:80]} | {r['safety_flags'][:90]} | file: {r['file']}")
