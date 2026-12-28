"""Token saver: free search + page reading with NO LLM, then a short digest per creator for Claude to judge.
  ../.venv/bin/python -B digest.py next 100        # next 100 un-researched NX creators by reach
  ../.venv/bin/python -B digest.py ids NX-001,NX-002
Output: creator_research/nonexclusive/digest/<ID>.md (~2-3 KB each). Uses ddgs (DuckDuckGo/Bing etc.) and trafilatura."""
import json, os, re, sys, time
from concurrent.futures import ThreadPoolExecutor
import trafilatura
from ddgs import DDGS

BASE = os.path.expanduser("~/Downloads/creator_research/nonexclusive")
DIG = os.path.join(BASE, "digest")
os.makedirs(DIG, exist_ok=True)
SKIP = re.compile(r"(?i)(instagram\.com|youtube\.com|youtu\.be|facebook\.com|x\.com|twitter\.com|threads\.net|tiktok\.com|linkedin\.com|pinterest\.|"
                  r"spotify\.com|jiosaavn|gaana|amazon\.|flipkart\.|snapchat)")
LOWVAL = re.compile(r"(?i)(networth|net-worth|biography|wiki(bio|fy|star)|starsunfolded|famousbirthdays|celebsagewiki|instafollowers|socialblade|hypeauditor|"
                    r"starngage|feedspot|favikon|influencermarketinghub|heepsy|modash|noxinfluencer|vidiq|playboard)")
CUES = re.compile(r"(?i)(award|won|winner|honou?r|ambassador|campaign|collab|partner|brand|sponsor|launch|controvers|backlash|arrest|police|fir\b|"
                  r"apolog|troll|complain|case|court|ban|scam|betting|married|wedding|show|film|series|reality|bigg boss|record|million|forbes)")


def lit(s):
    return eval(s) if isinstance(s, str) and s.startswith("{") else (s or {})


def brief(cid):
    return json.load(open(os.path.join(BASE, "briefs", cid + ".json"), encoding="utf-8"))


def search(q, n=8):
    for k in range(3):
        try:
            return DDGS().text(q, region="in-en", max_results=n) or []
        except Exception as e:
            time.sleep(4 * (k + 1))
    return []


def page(url, keys):
    try:
        raw = trafilatura.fetch_url(url)
        txt = trafilatura.extract(raw, include_comments=False, include_tables=False) if raw else ""
    except Exception:
        txt = ""
    if not txt:
        return ""
    sents = re.split(r"(?<=[.!?])\s+", txt)
    keep = [s.strip() for s in sents if any(k in s.lower() for k in keys)]
    keep = sorted(keep, key=lambda s: -bool(CUES.search(s)))[:7]
    return " ".join(keep)[:1100]


def digest(cid):
    out = os.path.join(DIG, cid + ".md")
    if os.path.exists(out):
        return cid, "cached"
    b = brief(cid)
    ig, yt, ro = lit(b.get("instagram")), lit(b.get("youtube")), lit(b.get("roster"))
    name = b.get("name", "").strip()
    h = (ig.get("handle") or "").lower()
    words = [w for w in re.split(r"\s+", re.sub(r"[^\w\s]", " ", name)) if len(w) > 1]
    keys = [h] if h else []
    if len(words) >= 2:
        keys.append(" ".join(words).lower())
    keys += [w.lower() for w in words if len(w) >= 5 and len(words) == 1]
    q1 = f'"{name}" {h} instagram' if h else f'"{name}" {yt.get("title", "")} creator'
    q2 = f'"{name}" {h} news' if h else f'"{name}" news'
    hits, seen = [], set()
    for q in (q1, q2):
        for r in search(q):
            u = r.get("href", "")
            if u and u not in seen:
                seen.add(u)
                hits.append(r)
        time.sleep(1.5)
    rel = [r for r in hits if any(k in (r.get("title", "") + " " + r.get("body", "")).lower() for k in keys)]
    pages = [r for r in rel if not SKIP.search(r["href"]) and not LOWVAL.search(r["href"])][:4]
    with ThreadPoolExecutor(4) as ex:
        texts = list(ex.map(lambda r: page(r["href"], keys), pages))
    L = [f"# {cid} {name}",
         f"roster: IG @{h or '-'} followers {ig.get('followers', '-')} | city {b.get('city_on_roster', '-')} | team {b.get('team', '-')} | "
         f"YT {yt.get('url', '-')} subs {yt.get('subscribers', yt.get('subscriber_count', '-'))} | category {ro.get('category', ro.get('Category', '-'))}",
         f"bio: {str(ig.get('bio', ''))[:200]}",
         f"possible duplicates: {b.get('possible_duplicate_roster_rows') or '-'}",
         f"queries: {q1} || {q2} | results {len(hits)}, mentioning creator {len(rel)}", "## search results (title | snippet | url)"]
    social = [r for r in rel if SKIP.search(r["href"])]
    rel = [r for r in rel if not SKIP.search(r["href"])] + social[:2]
    for r in rel[:10]:
        L.append(f"- {r.get('title', '')[:110]} | {r.get('body', '')[:220]} | {r['href']}")
    L.append("## page extracts (only sentences naming the creator)")
    for r, t in zip(pages, texts):
        if t:
            L.append(f"- {r['href']}\n  {t}")
    if not rel:
        L.append("(no result mentions the creator's handle or full name)")
    L += auto_leads(cid)
    open(out, "w", encoding="utf-8").write("\n".join(L) + "\n")
    return cid, f"{len(rel)} results, {sum(1 for t in texts if t)} pages"


def auto_leads(cid):
    """Google News headlines from web_auto.py: unchecked leads, may be namesakes."""
    p = os.path.join(BASE, "auto", cid + ".json")
    if not os.path.exists(p):
        return []
    a = json.load(open(p, encoding="utf-8"))
    rows = [r for k in ("achievements", "brand_press", "controversies", "news") for r in a.get(k) or [] if "news.google.com" in r.get("url", "")]
    if not rows:
        return []
    return ["## news headline leads (automated; MAY BE NAMESAKES - use only if clearly this creator)"] + \
           [f"- {r['date']} | {r['detail'][:160]} | {r['url']}" for r in rows[:8]]


def pick(n):
    order = json.load(open(os.path.join(BASE, "order.json")))
    done = {f[:-5] for f in os.listdir(os.path.join(BASE, "results"))}
    dups = json.load(open(os.path.expanduser("~/Downloads/creator_research/duplicates.json")))
    out = []
    for _, cid, _ in order:
        if cid in done or os.path.exists(os.path.join(DIG, cid + ".md")):
            continue
        d = dups.get(cid) if isinstance(dups, dict) else None
        if d and any(x.get("strength") == "strong" and str(x.get("label", "")).replace("EX-", "").isdigit() for x in (d if isinstance(d, list) else [])):
            continue
        out.append(cid)
        if len(out) >= n:
            break
    return out


if __name__ == "__main__":
    ids = pick(int(sys.argv[2])) if sys.argv[1] == "next" else sys.argv[2].split(",")
    for i, cid in enumerate(ids, 1):
        print(i, *digest(cid), flush=True)
