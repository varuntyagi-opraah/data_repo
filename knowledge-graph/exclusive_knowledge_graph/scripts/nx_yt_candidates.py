"""Zero-LLM step: YouTube channel candidates for Non-Exclusive creators whose roster row has no YouTube URL.
Sources (in order): the creator's own Instagram bio / website / bio links (scraper DB), then channels that the
research agents marked Verified or Likely. Writes {row: [[source, url]]} for yt_discover.py.
Run: DATASET=nonexclusive python3 -B nx_yt_candidates.py OUT.json"""
import glob, json, os, re, sqlite3, sys
import config as CF
import nx
import yt_fetch as Y

assert CF.NX, "set DATASET=nonexclusive"
YT = re.compile(r"https?://(?:www\.|m\.)?youtube\.com/(?:@[\w.\-]+|channel/UC[\w-]{22})", re.I)
DB = os.path.expanduser("~/Downloads/opraah_data/insta_scraper/data/opraah.db")
RES = os.path.expanduser("~/Downloads/creator_research/nonexclusive/results")

roster = Y.roster()
rows, _ = nx.mapping(roster)
label = {nx.label(v[0][0]): i for i, v in rows.items() if v}
db = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
out = {}
for i, r in enumerate(roster, 1):
    if r.get("YouTube", "").strip() or os.path.exists(os.path.join(Y.DATA, "channels", f"row-{i:03d}.json")):
        continue
    h = nx.ig_handle(r["Instagram"])
    found = []
    if h:
        s = db.execute("select biography, website, bio_links_json from profile_snapshot where lower(username)=? "
                       "order by observed_at desc limit 1", (h,)).fetchone()
        for u in YT.findall(" ".join(x or "" for x in (s or []))):
            found.append(["the creator's own Instagram bio/link", u])
    out[i] = found
for path in glob.glob(os.path.join(RES, "*.json")):
    d = json.load(open(path))
    i = label.get(d.get("id"))
    if i not in out or out[i]:
        continue
    for a in d.get("accounts") or []:
        if a.get("confidence") in ("Verified", "Likely"):
            for u in YT.findall(a.get("url", "") + " " + a.get("detail", "")):
                out[i].append([f"web research ({a['confidence']}, {a.get('checked', '')})", u])
out = {k: v[:1] for k, v in out.items() if v}
json.dump(out, open(sys.argv[1], "w"), indent=1)
print("rows without roster YouTube:", sum(1 for r in roster if not r.get("YouTube", "").strip()), "| candidates:", len(out),
      "| from bio:", sum(1 for v in out.values() if "bio" in v[0][0]))
