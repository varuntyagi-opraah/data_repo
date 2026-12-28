"""Merge the 2026 web highlights into web_highlights_2026_claude.json / .csv.
Sources: out3/b*_claude.json (agents reading free-search results) + YouTube API all-time check (yt_alltime.json)."""
import csv, glob, json, os, re
from datetime import datetime
W = os.path.expanduser("~/Downloads/opraah_data/wrapped_2026"); X = W + "/web2026"
items, names = {}, {}
for f in sorted(glob.glob(X + "/out3/b*_claude.json")):
    for c in json.load(open(f)):
        names[c["vendor_code"]] = c["name"]
        for i in c["items"]:
            if not str(i.get("date", "")).startswith("2026") or not i.get("url"): continue      # hard rule: 2026 only, sourced only
            items.setdefault(c["vendor_code"], []).append({**i, "source": "web search"})
# YouTube: most-viewed video of the whole channel was uploaded in 2026 (channel itself older than 2026)
meta = json.load(open(W + "/youtube_channels_meta.json")); alltime = json.load(open(X + "/yt_alltime.json"))
for r in csv.DictReader(open(W + "/youtube_summary_since_2026-01-01.csv", encoding="utf-8-sig")):
    cid = r["channel_id"]; a = alltime.get(cid)
    if not cid or not a or not a.get("top_is_2026") or a["top5"][0][0] < 100000: continue
    if (meta.get(cid, {}).get("publishedAt") or "9") >= "2026-01-01": continue
    views, vid, title, date = a["top5"][0]
    t = re.sub(r"\s*#\S+", "", title).replace(" | ", " - ").strip()[:90]
    names[r["vendor_code"]] = r["creator"]
    items.setdefault(r["vendor_code"], []).append({"date": date, "category": "most-viewed video of all time", "confidence": "Verified", "source": "YouTube API",
        "detail": f"Most-viewed video in the whole channel's history was uploaded in {datetime.strptime(date, '%Y-%m-%d').strftime('%B %Y')}: \"{t}\" ({views:,} views).",
        "url": f"https://www.youtube.com/watch?v={vid}"})
for v in items.values(): v.sort(key=lambda i: i["date"], reverse=True); del v[5:]
json.dump({"generated": datetime.now().isoformat(timespec="seconds"), "creators": {k: {"name": names.get(k, ""), "items": v} for k, v in items.items()}},
          open(X + "/web_highlights_2026_claude.json", "w"), ensure_ascii=False, indent=1)
with open(X + "/web_highlights_2026_claude.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["vendor_code", "name", "web_highlights", "web_highlight_sources"])
    for k, v in items.items():
        w.writerow([k, names.get(k, ""), " | ".join(f"{i['date']}: {i['detail']} ({i['confidence']})" for i in v), " | ".join(i["url"] for i in v)])
print(len(items), "creators with highlights;", sum(len(v) for v in items.values()), "items")
