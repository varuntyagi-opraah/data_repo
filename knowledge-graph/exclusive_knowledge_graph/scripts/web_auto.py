"""Zero-LLM web collection for Non-Exclusive creators (free, public, no login, no stealth).
  1. Wikidata: identity matched ONLY by the creator's own Instagram username (P2003) or YouTube channel id (P2397).
     Matched items give occupation, awards (P166), official accounts, birth YEAR only, and the Wikipedia summary.
  2. Google News RSS: dated headlines that contain the creator's full name (or handle), saved as Unverified leads.
Writes creator_research/nonexclusive/auto/<ID>.json in the research-result schema; research.py merges it.
  python3 -B web_auto.py [--wikidata] [--news] [--only NX-001,NX-002]"""
import glob, html, json, os, re, sys, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

BASE = os.path.expanduser("~/Downloads/creator_research/nonexclusive")
OUT = os.path.join(BASE, "auto")
UA = {"User-Agent": "opraah-kb-research/1.0 (internal research script)"}
os.makedirs(OUT, exist_ok=True)


def get(url, tries=3):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:
            if k == tries - 1:
                print("  fail", url[:90], e)
                return ""
            time.sleep(3 * (k + 1))


def lit(s):
    return eval(s) if isinstance(s, str) and s.startswith("{") else (s or {})


briefs = {}
for p in glob.glob(os.path.join(BASE, "briefs", "*.json")):
    b = json.load(open(p, encoding="utf-8"))
    ig, yt = lit(b.get("instagram")), lit(b.get("youtube"))
    m = re.search(r"channel/(UC[\w-]{22})", json.dumps(yt))
    briefs[b["id"]] = {"name": b.get("name", "").strip(), "handle": (ig.get("handle") or "").lower(),
                       "ytid": m.group(1) if m else (yt.get("channel_id") or yt.get("id") or ""), "brief": b}
only = next((a.split(",") for i, a in enumerate(sys.argv) if sys.argv[i - 1] == "--only"), None)
if only:
    briefs = {k: v for k, v in briefs.items() if k in only}


def load(cid):
    p = os.path.join(OUT, cid + ".json")
    if os.path.exists(p):
        return json.load(open(p, encoding="utf-8"))
    return {"id": cid, "name": briefs[cid]["name"], "reported_minor": False, "identity_note": "", "summary": "",
            **{k: [] for k in ("achievements", "background", "family", "vehicles", "brand_press", "controversies", "news", "accounts")},
            "not_found": [], "searches_run": 0, "method": "automated (web_auto.py), no LLM"}


def save(d):
    json.dump(d, open(os.path.join(OUT, d["id"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def row(date, detail, conf, checked, url):
    return {"date": date, "detail": detail, "confidence": conf, "checked": checked, "url": url}


# ---------- 1. Wikidata ----------
SPARQL = "https://query.wikidata.org/sparql?format=json&query="


def sparql(q):
    t = get(SPARQL + urllib.parse.quote(q))
    return json.loads(t)["results"]["bindings"] if t else []


def wikidata():
    byh = {v["handle"]: k for k, v in briefs.items() if v["handle"]}
    byy = {v["ytid"]: k for k, v in briefs.items() if v["ytid"]}
    hits = {}
    hs = list(byh)
    for i in range(0, len(hs), 150):
        vals = " ".join(f'"{h}"' for h in hs[i:i + 150])
        for b in sparql(f"SELECT ?item ?v WHERE {{ VALUES ?v {{ {vals} }} ?item wdt:P2003 ?v }}"):
            hits.setdefault(byh[b["v"]["value"].lower()], set()).add((b["item"]["value"].rsplit("/", 1)[1], "Instagram username " + b["v"]["value"]))
        time.sleep(1)
    ys = list(byy)
    for i in range(0, len(ys), 150):
        vals = " ".join(f'"{y}"' for y in ys[i:i + 150])
        for b in sparql(f"SELECT ?item ?v WHERE {{ VALUES ?v {{ {vals} }} ?item wdt:P2397 ?v }}"):
            hits.setdefault(byy[b["v"]["value"]], set()).add((b["item"]["value"].rsplit("/", 1)[1], "YouTube channel id " + b["v"]["value"]))
        time.sleep(1)
    print("wikidata matches:", len(hits))
    for cid, items in sorted(hits.items()):
        qids = {q for q, _ in items}
        if len(qids) > 1:
            print("  ambiguous, skipped", cid, qids)
            continue
        qid, how = next(iter(items))
        ent = json.loads(get(f"https://www.wikidata.org/wiki/Special:EntityData/{qid}.json") or "{}").get("entities", {}).get(qid)
        if not ent:
            continue
        d = load(cid)
        for k in ("achievements", "background", "family", "accounts"):
            d[k] = [r for r in d[k] if "wikidata.org" not in r["url"] and "wikipedia.org" not in r["url"]]
        wurl = f"https://www.wikidata.org/wiki/{qid}"
        d["identity_note"] = f"Wikidata {qid} lists this creator's own {how}, so the identity is Verified."
        claims = ent.get("claims", {})
        need = set()
        for p in ("P106", "P166", "P19", "P27", "P26"):
            for c in claims.get(p, []):
                v = c["mainsnak"].get("datavalue", {}).get("value", {})
                if isinstance(v, dict) and v.get("id"):
                    need.add(v["id"])
        labels = {}
        for i in range(0, len(need), 45):
            ids = "|".join(list(need)[i:i + 45])
            j = json.loads(get(f"https://www.wikidata.org/w/api.php?action=wbgetentities&ids={ids}&props=labels&languages=en&format=json") or "{}")
            labels.update({k: v.get("labels", {}).get("en", {}).get("value", k) for k, v in j.get("entities", {}).items()})
            time.sleep(2)
        lab = lambda c: labels.get(c["mainsnak"].get("datavalue", {}).get("value", {}).get("id", ""), "")
        occ = [lab(c) for c in claims.get("P106", []) if lab(c)]
        if occ:
            d["background"].append(row("-", "Occupation per Wikidata: " + ", ".join(occ[:6]) + ".", "Verified", "Wikidata (identity matched by own account id)", wurl))
        born = [c["mainsnak"].get("datavalue", {}).get("value", {}).get("time", "")[1:5] for c in claims.get("P569", [])]
        place = [lab(c) for c in claims.get("P19", []) if lab(c)]
        if born and born[0].isdigit() or place:
            d["background"].append(row("-", "Born" + (f" {born[0]}" if born and born[0].isdigit() else "") + (f" in {place[0]}" if place else "") + " (Wikidata; year and city only).",
                                       "Verified", "Wikidata", wurl))
        for c in claims.get("P166", []):
            if not lab(c):
                continue
            t = c.get("qualifiers", {}).get("P585", [{}])[0].get("datavalue", {}).get("value", {}).get("time", "")
            d["achievements"].append(row(t[1:5] or "-", f"Award received: {lab(c)} (Wikidata).", "Verified", "Wikidata", wurl))
        for c in claims.get("P26", []):
            if lab(c):
                q = c.get("qualifiers", {})
                yr = lambda p: (q.get(p, [{}])[0].get("datavalue", {}).get("value", {}).get("time", "") or "")[1:5]
                st = (f" married {yr('P580')}" if yr("P580") else "") + (f", ended {yr('P582')}" if yr("P582") else "; Wikidata shows no end date, check if current")
                d["family"].append(row("-", f"Spouse per Wikidata: {lab(c)} (public figure with own Wikidata entry;{st}).", "Likely", "Wikidata", wurl))
        for p, fmt in (("P2003", "https://www.instagram.com/{}/"), ("P2397", "https://www.youtube.com/channel/{}"), ("P2002", "https://x.com/{}"),
                       ("P2013", "https://www.facebook.com/{}"), ("P856", "{}")):
            for c in claims.get(p, []):
                v = c["mainsnak"].get("datavalue", {}).get("value")
                if isinstance(v, str):
                    d["accounts"].append(row("-", f"Official account listed on Wikidata: {fmt.format(v)}", "Verified", "Wikidata", fmt.format(v)))
        title = ent.get("sitelinks", {}).get("enwiki", {}).get("title")
        if title:
            s = json.loads(get("https://en.wikipedia.org/api/rest_v1/page/summary/" + urllib.parse.quote(title.replace(" ", "_"))) or "{}")
            if s.get("extract"):
                d["summary"] = s["extract"][:900] + " (Wikipedia summary; identity matched via Wikidata.)"
                d["background"].append(row("-", "Wikipedia article: " + s["extract"][:400], "Likely", "Wikipedia (open encyclopedia; check before quoting)",
                                           s.get("content_urls", {}).get("desktop", {}).get("page", "")))
        save(d)
        time.sleep(3)


# ---------- 2. Google News RSS ----------
CONTRO = re.compile(r"(?i)\b(arrest|fir\b|booked|police|controvers|backlash|troll|slammed|outrage|apolog|complaint|case filed|legal notice|banned|ban on|accused|allegation|row\b|fraud|scam|betting|deepfake)")
BRAND = re.compile(r"(?i)\b(ambassador|campaign|collab|partners? with|partnership|launch(es|ed)? (?:with|by)|ropes in|signs)")
AWARD = re.compile(r"(?i)\b(award|wins|won|honou?red|felicitat|nominat|forbes|30 under 30)")


def news():
    n = 0
    for cid, v in sorted(briefs.items()):
        name, h = v["name"], v["handle"]
        words = [w for w in re.split(r"\s+", re.sub(r"[^\w\s]", " ", name)) if w]
        terms = []
        if len(words) >= 2:
            terms.append(f'"{" ".join(words)}"')
        if h and len(h) >= 5:
            terms.append(f'"{h}"')
        if not terms:
            continue
        q = " OR ".join(terms)
        url = "https://news.google.com/rss/search?" + urllib.parse.urlencode({"q": q, "hl": "en-IN", "gl": "IN", "ceid": "IN:en"})
        t = get(url)
        time.sleep(1.2)
        if not t:
            continue
        try:
            items = ET.fromstring(t).findall("./channel/item")
        except ET.ParseError:
            continue
        d = load(cid)
        for k in ("achievements", "brand_press", "controversies", "news"):
            d[k] = [r for r in d[k] if "news.google.com" not in r["url"]]
        seen, kept = set(), 0
        full = re.compile(r"(?i)\b" + r"\s+".join(map(re.escape, words)) + r"\b") if len(words) >= 2 else None
        for it in items:
            title = html.unescape(it.findtext("title") or "")
            link = it.findtext("link") or ""
            src = it.findtext("source") or ""
            if not ((full and full.search(title)) or (h and len(h) >= 5 and h in title.lower())):
                continue
            key = re.sub(r"\W", "", title.lower())[:60]
            if key in seen:
                continue
            seen.add(key)
            try:
                date = parsedate_to_datetime(it.findtext("pubDate")).strftime("%Y-%m-%d")
            except Exception:
                date = "-"
            k = "controversies" if CONTRO.search(title) else "brand_press" if BRAND.search(title) else "achievements" if AWARD.search(title) else "news"
            d[k].append(row(date, f"Headline ({src or 'news'}): {title}", "Unverified",
                            "automated news search, headline only; namesakes possible, open the link and confirm identity before use", link))
            kept += 1
            if kept >= 8:
                break
        d["searches_run"] = d.get("searches_run", 0) + 1
        if not kept:
            d["not_found"] = sorted(set(d["not_found"] + [f"No news headline with the full name/handle (Google News RSS, {time.strftime('%Y-%m-%d')})."]))
        save(d)
        n += 1
        if n % 100 == 0:
            print("news done", n)
    print("news done", n)


if "--wikidata" in sys.argv:
    wikidata()
if "--news" in sys.argv:
    news()
