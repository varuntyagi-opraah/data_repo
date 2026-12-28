"""Official YouTube data for Exclusive creators whose own Instagram bio / link page links a channel the roster lacks.
Only @handle or /channel links are used (single-video links are skipped). Latest 300 uploads per channel."""
import json, os, re, sys
import yt_fetch as Y
import config as CF

CAND = json.load(open(sys.argv[1]))
Y.MAX_PAGES, Y.BUDGET, Y.COMMENTS = 6, 9500, False
done = []
for row, items in CAND.items():
    for src, url in items:
        m = re.search(r"youtube\.com/(@[\w.\-]+|channel/(UC[\w-]{22}))", url, re.I)
        if not m or (not CF.NX and int(row) in (152,)):        # row 152 is covered in the Super Exclusive set
            continue
        path = os.path.join(Y.DATA, "channels", f"row-{int(row):03d}.json")
        if os.path.exists(path):
            continue
        r = Y.api("channels", part=Y.PARTS, **({"id": m.group(2)} if m.group(2) else {"forHandle": m.group(1)}))
        ch = (r.get("items") or [None])[0]
        rec = {"row": int(row), "roster_url": url, "fetched_at": Y.now(), "channel": ch, "method": f"discovered from {src}", "error": r.get("_reason", ""),
               "discovered": True}
        Y.save(path, rec)
        if ch:
            Y.videos_one(ch["id"])
            Y.paid_history(ch["id"])
            done.append((row, ch["snippet"]["title"], ch["statistics"].get("subscriberCount")))
        print(row, url, "->", (ch or {}).get("snippet", {}).get("title"), (ch or {}).get("statistics", {}).get("subscriberCount"), rec["error"])
print("units used today", open(Y.usage_path()).read())
