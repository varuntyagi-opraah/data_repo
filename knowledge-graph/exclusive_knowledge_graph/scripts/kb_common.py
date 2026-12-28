"""Shared pitch-knowledge-base logic: brand sectors, languages, safety matrix, pitch card.
Used by build_final.py (Exclusive / Non-Exclusive) and se_build.py (Super Exclusive)."""
import collections, datetime, os, re, statistics

import build_enriched as BE

HERE = os.path.dirname(os.path.abspath(__file__))
REF = datetime.date(2026, 12, 1)       # "today" for recency windows
WINDOW = 180                            # days of recent brand work that count as a conflict

# ---------------------------------------------------------------- supplied text (kept in full)
def source_appendix(text, title, notes=()):
    """An earlier source file exactly as supplied, headings demoted so it nests under an appendix."""
    t = text
    fm = None
    return _appendix(t, title, notes)


def supplied_appendix(path, handle, notes=()):
    """The Meta-chatbot audit exactly as supplied, headings demoted so it nests under an appendix."""
    return _appendix(open(path, encoding="utf-8").read(), f"Supplied Meta audit for @{handle}", notes)


def _appendix(t, title, notes):
    fm = re.match(r"\A---\n(.*?)\n---\n", t, flags=re.S)
    t = t[fm.end():] if fm else t
    out = (["#### Metadata block as supplied", "", "```yaml", fm.group(1), "```", ""] if fm else [])
    for line in t.split("\n"):
        m = re.match(r"(#{1,4}) (.*)", line)
        out.append(("#" * (len(m.group(1)) + 3) + " " + m.group(2)) if m else line)
    return ["", f"## Appendix. {title} (full text, unchanged)", "",
            "> Kept exactly as supplied so nothing is lost. Where it disagrees with the sections above, the sections above are newer "
            "(exact follower counts, official YouTube data, caption checks). Corrections: " + (" ".join(notes) or "none noted.") , ""] + out + [""]


# ---------------------------------------------------------------- brand sectors
SECT = []
for _l in open(os.path.join(HERE, "brand_sectors.txt"), encoding="utf-8"):
    if _l.strip() and not _l.startswith("#"):
        c, s, rx = _l.rstrip("\n").split("|", 2)
        SECT.append((c, s, re.compile(rx, re.I)))
NOT_A_BRAND = re.compile(r"unknown|unnamed|generic|^-$|^\W*$|\bproduct\b$", re.I)


def classify_brand(name):
    """-> (canonical brand, sector) or (None, None) when the text is not a brand name."""
    name = (name or "").strip()
    if NOT_A_BRAND.search(name):
        return None, None
    for c, s, rx in SECT:
        if rx.search(name):
            own = re.sub(r"\s+", " ", name)
            if c == "*":
                return own, s
            low = name.lower()   # keep the group's name only when the text really is that brand or a variant of it
            toks = [t for t in re.findall(r"[a-z0-9]+", c.lower()) if len(t) >= 4]
            return (c if c.lower() in low or any(t in low for t in toks) else own), s
    return re.sub(r"\s+", " ", name), "Unclassified"


def rollup(rows):
    """rows: (date, platform, brand, type A/B, basis, url) -> per canonical brand + unnamed counts."""
    out, unnamed = collections.OrderedDict(), collections.Counter()
    for d, plat, b, t, basis, url in sorted(rows, key=lambda r: r[0] or "", reverse=True):
        canon, sector = classify_brand(b)
        if canon is None:
            unnamed[t] += 1
            continue
        e = out.setdefault(canon, {"brand": canon, "sector": sector, "A": 0, "B": 0, "latest": d, "first": d,
                                   "platforms": set(), "proof_url": "", "any_url": url, "variants": set()})
        e[t] += 1
        e["first"] = d or e["first"]
        e["platforms"].add(plat)
        e["variants"].add(b)
        if t == "A" and not e["proof_url"]:
            e["proof_url"] = url
    res = list(out.values())
    res.sort(key=lambda e: ((e["A"] == 0), -int((e["latest"] or "0000-00-00").replace("-", "") or 0)))
    return res, unnamed


def exposure(roll):
    """Sectors with brand work (A or B) in the last WINDOW days -> {sector: {'A': [brands], 'B': [brands], 'latest': date}}"""
    cut = (REF - datetime.timedelta(days=WINDOW)).isoformat()
    out = {}
    for e in roll:
        if (e["latest"] or "") >= cut:
            s = out.setdefault(e["sector"], {"A": [], "B": [], "latest": ""})
            s["A" if e["A"] else "B"].append(e["brand"])
            s["latest"] = max(s["latest"], e["latest"] or "")
    return out


# ---------------------------------------------------------------- languages
HI = set("hai hain hu hoon ho tha thi the ka ki ke ko se me mein par pe aur ya kya kaise kyun kyu nahi nahin mat bhi toh to ab abhi jab tab yeh ye woh wo ek do "
         "teen mera meri mere tera teri tere aap tum hum humare apna apni apne bhai bhaiya didi yaar dost log sab kuch bahut bohot accha achha kar karo kijiye chalo aaj kal "
         "sath saath liye liya gaya gayi jao aao dekho dekh suno wala wali waale lekin magar kaafi zyada thoda sirf bas pehle phir fir ghar paisa paise ho gaya gayi".split())
EN = set("the and is are was were this that with for you your have has not but all can will just from they their what when how get out our new love my me it of to in on "
         "at as be by do so we here more best".split())
SCRIPTS = [("Hindi/Marathi/Nepali (Devanagari)", "ऀ-ॿ"), ("Bengali", "ঀ-৿"), ("Gurmukhi (Punjabi)", "਀-੿"),
           ("Gujarati", "઀-૿"), ("Odia", "଀-୿"), ("Tamil", "஀-௿"), ("Telugu", "ఀ-౿"),
           ("Kannada", "ಀ-೿"), ("Malayalam", "ഀ-ൿ"), ("Urdu/Arabic script", "؀-ۿ")]
YT_CODE = {"hi": "Hindi", "en": "English", "mr": "Marathi", "ta": "Tamil", "te": "Telugu", "bn": "Bengali", "pa": "Punjabi", "gu": "Gujarati",
           "kn": "Kannada", "ml": "Malayalam", "ne": "Nepali", "ur": "Urdu", "ne-NP": "Nepali", "hi-IN": "Hindi", "en-IN": "English", "en-US": "English"}


def languages(texts, yt_codes=()):
    """-> (text like 'Hinglish 60% / English 40%', confidence, sample size)"""
    c = collections.Counter()
    for t in texts:
        t = re.sub(r"https?://\S+|[@#]\w+", " ", t or "")
        label = None
        for name, rng in SCRIPTS:
            if len(re.findall(f"[{rng}]", t)) >= 3:
                label = name
                break
        if not label:
            w = [x.lower() for x in re.findall(r"[A-Za-z']+", t)]
            if len(w) >= 3:
                hi, en = sum(x in HI for x in w), sum(x in EN for x in w)
                label = "Hinglish" if hi >= 2 and hi >= 0.15 * len(w) else "English" if en >= 2 else None
        if label:
            c[label] += 1
    n = sum(c.values())
    parts = [f"{k} {round(v / n * 100)}%" for k, v in c.most_common(3) if v / n >= 0.1] if n else []
    yt = collections.Counter(YT_CODE.get(x, x) for x in yt_codes if x)
    if yt:
        parts.append("YouTube audio: " + ", ".join(k for k, _ in yt.most_common(2)))
    if not parts:
        return "UNKNOWN", "Unknown", n
    return " / ".join(parts), ("Likely" if n >= 8 else "Unverified"), n


# ---------------------------------------------------------------- brand safety matrix
SAFETY = [
    ("Alcohol", re.compile(r"\b(?:whisk(?:e)?y|vodka|bacardi|tequila|\brum\b|beer|liquor|cocktail|booze|breezer|kingfisher|budweiser|royal stag|blenders pride|jim beam|smirnoff|old monk)\b", re.I)),
    ("Betting / gambling / real-money gaming", re.compile(BE.BETTING.pattern + "|" + BE.RMG.pattern + r"|teen ?patti|\brummy\b|\bsatta\b|lottery|fantasy cricket app", re.I)),
    ("Loan / quick-credit app", BE.LOAN),
    ("Piracy", re.compile(r"torrent|pirated|mod apk|cracked (?:software|apk|game)|movierulz|tamilrockers|filmyzilla|free movie download", re.I)),
    ("Political", re.compile(r"\b(?:bjp|congress party|aam aadmi|kejriwal|rahul gandhi|narendra modi|\bpm modi|yogi adityanath|lok sabha|vidhan sabha|election|vote for|politician|political)\b", re.I)),
    ("Sexualised / adult", re.compile(r"\b(?:18\+|nsfw|onlyfans|adult content|porn\w*|lingerie|bikini|cleavage|item song|hot (?:girl|video)|sexy)\b", re.I)),
    ("Strong profanity", re.compile(r"\b(?:madarchod|behenchod|bhosd\w*|chutiy\w*|gandu|lund|bsdk|mkc|fuck\w*|bitch|asshole|motherfucker)\b", re.I)),
    ("Hate / violence / self-harm", re.compile(r"\b(?:terroris\w*|jihad\w*|kafir|anti.?national|gaddar|lynch\w*|massacre|rape\w*|acid attack|self.?harm|death threat)\b", re.I)),
    ("Child safety", re.compile(r"(?:\b(?:[5-9]|1[0-5]|ten|eleven|twelve|thirteen)[\s-]*(?:years?|yrs?|saal)[\s-]*old\b).{0,60}\b(?:propos\w*|girlfriend|boyfriend|love|kiss|marry|marriage|crush|dating|romance)\b|\b(?:propos\w*|girlfriend|boyfriend|love|kiss|marry|marriage|crush|dating|romance)\b.{0,60}(?:\b(?:[5-9]|1[0-5]|ten|eleven|twelve|thirteen)[\s-]*(?:years?|yrs?|saal)[\s-]*old\b)", re.I)),
    ("Misleading-claim wording", re.compile(r"\b(?:100\s*%\s*(?:result|guarantee|cure|effective)|guaranteed (?:result|growth|cure|fair)|miracle|cures?\b|instant(?:ly)? (?:fair|whiten|result)|"
                                            r"lose \d+\s*kg|permanent(?:ly)? (?:hair|remov|fair)|get rich|double your money|no side effects?)\b", re.I)),
]


HIGH = {"Betting / gambling / real-money gaming", "Loan / quick-credit app", "Piracy", "Hate / violence / self-harm", "Child safety"}
VICTIM = re.compile(r"(?i)victim|was the target|target of|impersonat|scam(?:med)? followers|duo as complainants")


def safety(items, gaps_b, extra=(), research_flags=()):
    """items: (date, platform, text, url). -> dict(status, rows, checked) -- never says 'safe'."""
    rows = []
    for name, rx in SAFETY:
        hits = []
        for d, plat, text, url in items:
            m = rx.search(text or "")
            if m:
                hits.append((d or "", plat, re.sub(r"\s+", " ", m.group(0))[:60], url))
        hits += [(e[0], e[1], e[3], e[4]) for e in extra if name == "Child safety" and "CHILD" in e[2]]
        hits = list({h[3]: h for h in sorted(hits)}.values())
        hits.sort(reverse=True)
        rows.append((name, len(hits), hits[:3]))
    high = [r for r in rows if r[1] and r[0] in HIGH]
    notes = [r for r in rows if r[1] and r[0] not in HIGH]
    rf = list(research_flags)
    own = [x for x in rf if not VICTIM.search(x)]
    if not items and not rf:
        status = "UNKNOWN - CANNOT ASSESS (no content collected)"
    elif high or own:
        status = "REVIEW BEFORE PITCH: " + "; ".join(([f"{r[0]} ({r[1]})" for r in high]) + ([f"{len(own)} reported controversy item(s)"] if own else [])) + \
                 (f". Content notes: {', '.join(r[0] for r in notes)}" if notes else "")
    elif notes:
        status = "CONTENT NOTES (check brand fit): " + ", ".join(f"{r[0]} ({r[1]})" for r in notes)
    else:
        status = "No keyword flag in the text checked (not a clearance: videos not watched)"
    return {"status": status, "rows": rows, "checked": len(items), "disclosure_gaps": gaps_b, "reported": rf, "high": [r[0] for r in high],
            "notes": [r[0] for r in notes]}


# ---------------------------------------------------------------- pitch card
def cell(x):
    return re.sub(r"\s+", " ", str(x if x not in (None, "") else "UNKNOWN")).replace("|", "/").strip()


def pitch_card(c):
    """c: dict with name, team, set, categories, tags, city, state, place_conf, languages, lang_conf, ig(list), yt(list), manager,
    contact, roll, unnamed, exposure, safety, unknown(list), checked, minor."""
    t = lambda h, rows: ["| " + " | ".join(h) + " |", "|" + "---|" * len(h)] + ["| " + " | ".join(cell(x) for x in r) + " |" for r in rows]
    L = ["## PITCH CARD (read this first)", ""]
    if c.get("minor"):
        L += ["> **Reported minor.** Confirm age and guardian consent before any pitch; only professional information is recorded.", ""]
    a_brands = [e for e in c["roll"] if e["A"]]
    b_only = [e for e in c["roll"] if not e["A"]]
    L += t(["field", "value"], [
        ("Creator", c["name"]), ("Set / team", f"{c['set']} / {c.get('team') or 'UNKNOWN'}"),
        ("Category (" + c.get("cat_conf", "Likely") + ")", ", ".join(c["categories"]) or "UNKNOWN"), ("Tags", ", ".join(c["tags"]) or "UNKNOWN"),
        ("City / state (" + c.get("place_conf", "Unknown") + ")", f"{c['city']} / {c['state']}"),
        ("Language (" + c["lang_conf"] + ")", c["languages"]),
        ("Instagram", "; ".join(f"@{h} {n:,} followers; {er}" if n else f"@{h} followers UNKNOWN" for h, n, er in c["ig"]) or "none"),
        ("YouTube", "; ".join(f"{n} {s:,} subscribers, median views {v}" for n, s, v in c["yt"]) or "none verified"),
        ("Management", c["manager"] or "not stated in public bio"), ("Contact route", c["contact"]),
        ("Rate card / contract / exclusivity", "UNKNOWN - internal; not in any public source"),
        ("Audience age / gender / geography", "UNKNOWN - needs creator's platform insights"),
        ("Data checked", c["checked"])])
    L += ["", "**Disclosed or proven brand work (A) - safe to cite as past paid / disclosed work, with proof:**", ""]
    L += t(["brand", "sector", "A posts", "latest", "proof link"], [(e["brand"], e["sector"], e["A"], e["latest"], e["proof_url"]) for e in a_brands[:12]]) \
        if a_brands else ["None with a disclosure or proof token in the content checked."]
    L += ["", "**Looks promotional but NO disclosure found (B) - do NOT claim as paid; may be a demo, gift or personal purchase:**", ""]
    L += [", ".join(f"{e['brand']} ({e['latest']})" for e in b_only[:14]) or "None."]
    if c["unnamed"]["A"] or c["unnamed"]["B"]:
        L += ["", f"Also {c['unnamed']['A']} disclosed and {c['unnamed']['B']} promotional-looking items where the brand name could not be identified (see Brand History)."]
    L += ["", f"**Conflict check - sectors with brand work in the last {WINDOW} days** (do not pitch a competitor in these sectors without checking):", ""]
    ex = c["exposure"]
    L += t(["sector", "disclosed (A)", "likely (B)", "latest"], [(s, ", ".join(v["A"]) or "-", ", ".join(v["B"]) or "-", v["latest"])
                                                              for s, v in sorted(ex.items(), key=lambda kv: kv[1]["latest"], reverse=True)]) if ex else \
        ["No brand work with a named brand in this window (or no content checked)."]
    if c.get("dups"):
        L += ["", "**Duplicate check - the roster may list this person more than once or on both rosters (do not pitch the same person twice):**", ""]
        L += t(["strength", "other roster row", "name there", "why"], [(d["strength"], f"{d['label']} ({d['set']})", d["name"], d["why"]) for d in c["dups"]])
    sf = c["safety"]
    L += ["", f"**Brand safety: {sf['status']}**", ""]
    L += t(["check", "matches", "latest examples (date, platform, text, link)"],
           [(n, k if k else "none", " ; ".join(f"{d} {p} '{m}' {u}" for d, p, m, u in ex_) or "-") for n, k, ex_ in sf["rows"]])
    L += ["", f"- Disclosure gaps (B items, latest content): {sf['disclosure_gaps']}. Keyword checks cover {sf['checked']} captions / titles; videos were not watched."]
    for r in sf["reported"][:5]:
        L.append(f"- Reported: {r}")
    L += ["", "**UNKNOWN for this creator:** " + "; ".join(c["unknown"]), ""]
    return L
