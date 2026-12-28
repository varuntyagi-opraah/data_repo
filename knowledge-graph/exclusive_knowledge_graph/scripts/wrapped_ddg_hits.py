"""Free web search (open-source `ddgs` metasearch library: Bing/Yahoo/DuckDuckGo, no key, no login) for every creator.
Saves raw hits per creator to web2026/hits/<vendor>.json; resumes; never invents anything. Run with web2026/venv/bin/python."""
import glob, json, os, re, sys, time
from ddgs import DDGS
W = os.path.expanduser("~/Downloads/opraah_data/wrapped_2026/web2026")
os.makedirs(W + "/hits", exist_ok=True)
rows = []
for f in sorted(glob.glob(W + "/in/batch*.json")):
    rows += json.load(open(f))
if "rev" in sys.argv: rows.reverse()
def h(u):
    m = re.search(r"(?:instagram\.com|youtube\.com)/@?([A-Za-z0-9._-]+)", u or "")
    return m.group(1) if m and m.group(1).lower() not in ("channel", "c", "user", "watch") else ""
D = DDGS()
def s(kind, q, **kw):
    for a in range(3):
        try:
            return getattr(D, kind)(q, max_results=8, **kw)
        except Exception as e:
            if "No results" in str(e): return []
            time.sleep(8 * (a + 1))
    return []
for r in rows:
    out = W + f"/hits/{r['vendor_code']}.json"
    if os.path.exists(out): continue
    n = r["name"]; ig = h(r["instagram"]); yt = h(r["youtube"])
    who = f'"{n}"' + (f" {yt or ig}" if (yt or ig) else "")
    qs = [("text", f"{who} 2026"), ("text", f"{who} play button OR award OR milestone OR crossed subscribers 2026"),
          ("text", f"{who} wedding OR engagement OR married OR baby OR new car OR new house 2026"),
          ("text", f"{who} launch OR film OR show OR collaboration OR brand 2026"), ("news", f'"{n}" {yt or ig}')]
    hits = []
    for kind, q in qs:
        res = s(kind, q, **({"timelimit": "y"} if kind == "news" else {}))
        hits.append({"kind": kind, "query": q, "results": [{k: x.get(k) for k in ("title", "href", "body", "date", "url", "source") if x.get(k)} for x in res]})
        time.sleep(2)
    json.dump({"vendor_code": r["vendor_code"], "name": n, "instagram": r["instagram"], "youtube": r["youtube"], "hits": hits}, open(out, "w"), ensure_ascii=False)
    print(r["vendor_code"], n, sum(len(x["results"]) for x in hits), "results", flush=True)
print("DDG HITS DONE")
