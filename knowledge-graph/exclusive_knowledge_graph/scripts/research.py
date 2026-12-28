"""Load and screen per-creator research results (~/Downloads/creator_research).
  python3 -B research.py superexclusive [--urls]     # validate; --urls also spot-checks 'Likely' links
"""
import glob, html, json, os, re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

BASE = os.path.expanduser("~/Downloads/creator_research")
KEYS = [("achievements", "Achievements and awards"), ("background", "Background"), ("family", "Family and relationships (public only)"),
        ("vehicles", "Vehicles and lifestyle"), ("brand_press", "Brand deals reported in the press"), ("controversies", "Controversies and incidents"),
        ("news", "Other news and appearances"), ("accounts", "Other official accounts")]
MINOR_OK = {"achievements", "brand_press", "accounts", "background"}
MONTHS = "jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec"
BLOCK = [("full birth date", rf"(?i)\b(?:born|birth ?(?:date|day)|d\.?o\.?b)\b[^.;]{{0,40}}?(?:\d{{1,2}}(?:st|nd|rd|th)?\s+(?:{MONTHS})\w*|(?:{MONTHS})\w*\s+\d{{1,2}}\b|\d{{1,2}}[/-]\d{{1,2}}[/-]\d{{2,4}})"),
         ("net worth", r"(?i)net.?worth|(?:monthly|annual) (?:income|earning)"),
         ("phone", r"(?<![\w/=.\-])(?:\+91[\s\-]?)?[6-9]\d{4}[\s\-]?\d{5}(?!\d)"),
         ("street address", r"(?i)\b(?:flat|house|plot) (?:no\.?|number) ?\d|\bpin ?code\b|\bsector \d+,"),
         ("private email", r"[\w.+-]+@(?:gmail|yahoo|hotmail|outlook)\.\w+"), ("vehicle registration", r"\b[A-Z]{2}[ -]?\d{2}[ -]?[A-Z]{1,2}[ -]?\d{4}\b")]

# removed on review (1 Dec): private relatives, an unsupported rumour, and family links involving a reported minor
EXCLUDE = [(None, "family", r"Piyush"), ("abhyudaya-mohan", "family", r"mother"), ("gautami-kawale", "family", r"borrowed from her mother"),
           ("avantika-bhatt", "controversies", r"(?i)rumour")]
# hosts that refused the re-check; their rows are shown as Unverified
UNOPENED = ("redbull.com", "dnaindia.com/viral/report-sourav-joshi-s-to-be-wife")


# review flags raised by people, not keyword rules: creator number -> rows (date, platform, issue, matched text, url)
EXTRA_FLAGS = {"221": [(d, "YouTube @aditech", "CHILD-SAFETY REVIEW: title describes a romantic proposal involving a girl described as 10-12 years old",
                        t, "https://www.youtube.com/watch?v=" + v) for d, t, v in (
    ("2024-03-07", "10 Years Old Cute Girl Proposed Me On Live", "ck9chfKJDQM"), ("2023-10-25", "Finally I Proposed 10 Years Old Cute Girl Youtuber", "_ZKiovsI4Uo"),
    ("2023-10-05", "Proposed 12 Years Old Cute Girl Youtuber", "MfjAqj5R16s"), ("2023-08-30", "10 Years Old Cute Girl Youtuber Proposed Me", "QFrSwhAH2iw"))]}


def path(kind, cid):
    return os.path.join(BASE, kind, "results", cid + ".json")


def handle_of(kind, cid):
    b = os.path.join(BASE, kind, "briefs", cid + ".json")
    if not os.path.exists(b):
        return ""
    m = re.search(r"'handle': '([^']+)'", str(json.load(open(b, encoding="utf-8")).get("instagram", "")))
    return m.group(1).lower() if m else ""


def load(kind, cid):
    """-> (data with rows as (date, detail, confidence, checked, url), [dropped reasons]) or (None, [..])"""
    p = path(kind, cid)
    if not os.path.exists(p):   # no Claude/Codex result: fall back to strict local-Qwen output (handle-matched rows only)
        q = os.path.join(BASE, kind, "results_qwen_strict", cid + ".json")
        p = q if os.path.exists(q) else p
    if not os.path.exists(p) and not os.path.exists(os.path.join(BASE, kind, "auto", cid + ".json")):
        return None, []
    try:
        d = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    except ValueError as e:
        return None, [f"bad JSON: {e}"]
    a = os.path.join(BASE, kind, "auto", cid + ".json")      # zero-LLM web collection (web_auto.py), merged on top
    if os.path.exists(a):
        x = json.load(open(a, encoding="utf-8"))
        have = {str(r.get("url")) for k, _ in KEYS for r in d.get(k) or [] if isinstance(r, dict)}
        confirmed = "Wikidata" in x.get("identity_note", "")
        h = handle_of(kind, cid)
        ok = lambda r: "news.google.com" not in str(r.get("url")) or (h and len(h) >= 5 and h in str(r.get("detail", "")).lower())
        # unconfirmed headlines (possible namesakes) stay in the auto file as leads and are NOT shown in dossiers
        for k, _ in KEYS:
            d[k] = (d.get(k) or []) + [r for r in x.get(k) or [] if str(r.get("url")) not in have and ok(r)]
        d["summary"] = d.get("summary") or x.get("summary", "")
        d["identity_note"] = " ".join(t for t in (d.get("identity_note", ""), x.get("identity_note", "")) if t)
    minor, dropped, out = bool(d.get("reported_minor")), [], {}
    for k, _ in KEYS:
        rows = []
        for r in d.get(k) or []:
            if not isinstance(r, dict):
                dropped.append(f"{k}: not a row")
                continue
            detail, url = str(r.get("detail", "")).strip(), str(r.get("url", "")).strip()
            conf = r.get("confidence") if r.get("confidence") in ("Verified", "Likely", "Unverified") else "Unverified"
            bad = [n for n, rx in BLOCK if re.search(rx, detail)]
            bad += ["removed on review" for c_, k_, rx in EXCLUDE if c_ in (None, cid) and k_ == k and re.search(rx, detail)]
            if bad or not detail or not url.startswith("http") or (minor and k not in MINOR_OK):
                dropped.append(f"{k}: {', '.join(bad) or ('minor' if minor else 'no detail/url')}: {detail[:60]}")
                continue
            checked = str(r.get("checked", ""))
            if conf == "Likely" and any(h in url for h in UNOPENED):
                conf, checked = "Unverified", checked + "; link did not open on re-check"
            rows.append((str(r.get("date", "-")), detail, conf, checked, url))
        out[k] = sorted(rows, key=lambda r: r[0], reverse=True)
    summary = str(d.get("summary", ""))
    for c_, _k, rx in EXCLUDE[1:]:
        if c_ == cid:
            summary = " ".join(x for x in re.split(r"(?<=[.])\s+", summary) if not re.search(rx, x))
    if any(re.search(rx, summary) for _, rx in BLOCK):
        dropped.append("summary removed (blocked content)")
        summary = ""
    return {**out, "summary": summary, "minor": minor, "not_found": [str(x) for x in d.get("not_found") or []],
            "identity_note": str(d.get("identity_note", "")), "searches": d.get("searches_run", 0)}, dropped


def markdown(data, table, level="###"):
    L = []
    if data["summary"]:
        L += [data["summary"], ""]
    for k, title in KEYS:
        L += [f"{level} {title}", ""]
        if data["minor"] and k not in MINOR_OK:
            L += ["Not recorded (reported minor).", ""]
        elif data[k]:
            L += table(["date", "detail", "confidence", "how checked", "source"], data[k]) + [""]
        else:
            L += ["Nothing found in the research run. This is not proof there is none.", ""]
    if data["not_found"]:
        L += [f"{level} Searched but not found", ""] + [f"- {x}" for x in data["not_found"]] + [""]
    return L


def check_url(item):
    cid, url, words = item
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research script)"})
        page = html.unescape(urllib.request.urlopen(req, timeout=20).read(2_000_000).decode("utf-8", "replace")).lower()
    except Exception as e:
        return cid, url, f"not fetched ({getattr(e, 'code', type(e).__name__)})"
    return cid, url, "name present" if any(w in page for w in words) else "NAME NOT ON PAGE"


if __name__ == "__main__":
    kind = sys.argv[1]
    checks, total = [], 0
    for p in sorted(glob.glob(os.path.join(BASE, kind, "results", "*.json"))):
        cid = os.path.basename(p)[:-5]
        d, dropped = load(kind, cid)
        if d is None:
            print(cid, "UNREADABLE", dropped)
            continue
        n = {k: len(d[k]) for k, _ in KEYS}
        total += sum(n.values())
        print(cid, " ".join(f"{k[:5]}={v}" for k, v in n.items()), "| searches", d["searches"], "| dropped", len(dropped))
        for x in dropped:
            print("     -", x)
        brief = json.load(open(os.path.join(BASE, kind, "briefs", cid + ".json"), encoding="utf-8"))
        words = [w for w in re.split(r"\W+", (brief["name"] + " " + cid).lower()) if len(w) > 3]
        checks += [(cid, r[4], words) for k, _ in KEYS for r in d[k] if r[2] == "Likely" and not re.search(r"youtube|instagram", r[4])]
    print("rows", total)
    if "--urls" in sys.argv:
        with ThreadPoolExecutor(8) as ex:
            res = list(ex.map(check_url, dict.fromkeys((a, b, tuple(c)) for a, b, c in checks)))
        import collections
        print(collections.Counter(r[2].split(" (")[0] for r in res))
        for r in res:
            if r[2] != "name present":
                print("  ", *r)
