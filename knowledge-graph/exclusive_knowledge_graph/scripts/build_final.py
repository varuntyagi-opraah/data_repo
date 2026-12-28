"""Build ../creators_final/: one LLM-structured dossier per roster row (001-222), merging every
source. Nothing outside creators_final/, creators_final.zip is written.

  python3 web_links.py && python3 build_final.py
"""
import csv, statistics, glob, json, os, re, statistics, zipfile
from collections import Counter
from datetime import date

import build_enriched as BE
import config as CF
import nx
import research as RS
import kb_common as KB
import final_data as FD
import identity as ID
import wrapped_kb as WK
import yt_classify as YC

ROOT = ID.ROOT
OUT = os.path.join(ROOT, "creators_final")
TODAY = CF.TODAY
ERA = CF.ERA
clean = BE.clean
STATES = {"haryana", "punjab", "himachal", "himachal pradesh", "uttar pradesh", "rajasthan", "bihar", "assam", "kerala",
          "gujarat", "maharashtra", "karnataka", "tamil nadu", "telangana", "andhra pradesh", "west bengal", "odisha",
          "jharkhand", "chhattisgarh", "madhya pradesh", "uttarakhand", "goa", "manipur", "meghalaya", "mizoram", "nagaland",
          "tripura", "sikkim", "arunachal pradesh", "ladakh", "jammu and kashmir", "jammu-kashmir", "jammu & kashmir", "kashmir", "northeast", "north east"}
CATEGORY_MAP = {  # merge spelling variants into one taxonomy
    "Fashion & Lifestyle": "Fashion+Lifestyle", "Travel & Lifestyle": "Travel+Lifestyle", "Beauty & Lifestyle": "Beauty+Lifestyle",
    "Family & Lifestyle": "Family entertainment+Lifestyle", "Home & Lifestyle": "Home+Lifestyle", "Lifestyle vlogs": "Lifestyle",
    "Vlogs": "Lifestyle", "Technology": "Technology & AI", "Gadgets": "Technology & AI", "Career & Education": "Career+Education",
    "Health & Education": "Health+Education", "Health & Nutrition": "Health", "Psychology & Health": "Psychology+Health",
    "Finance & Business": "Business & Finance", "Business & Marketing": "Business & Finance", "Skincare": "Beauty",
    "Wellness": "Health", "Men's fashion": "Fashion+Men's fashion"}
IG_SAFETY = [("betting / deposit promo", BE.BETTING), ("real-money gaming app", BE.RMG), ("loan app", BE.LOAN),
             ("alcohol keyword", re.compile(r"\b(?:whisky|whiskey|vodka|bacardi|kingfisher|budweiser|royal stag|blenders pride)\b", re.I))]
SOCIAL_LINK = re.compile(r"(?:https?://)?(?:www\.)?(?:instagram\.com|twitter\.com|x\.com|facebook\.com|snapchat\.com|discord\.(?:gg|com/invite)|"
                         r"t\.me|telegram\.me|twitch\.tv|kick\.com|linkedin\.com/in|threads\.net|whatsapp\.com/channel|youtube\.com/(?:@|c/|channel/))"
                         r"[\w@.\-/+]*", re.I)
TODAY_D = date.fromisoformat(TODAY)
DUPS = json.load(open(os.path.join(CF.DOWN, "creator_research", "duplicates.json"))) if os.path.exists(os.path.join(CF.DOWN, "creator_research", "duplicates.json")) else {}


def load(p, default):
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else default


def md(head, rows):
    return BE.table(head, [[clean(str(c)) if c not in (None, "") else "-" for c in r] for r in rows])


def demote(text):
    return re.sub(r"^(#{2,4}) ", lambda m: "#" * min(6, len(m.group(1)) + 2) + " ", text, flags=re.M)


def notes(sections, *names):
    out = []
    for h, b in sections:
        if FD.bucket(h) in names and b.strip():
            out += [f"#### {re.sub(r'^[0-9]+[A-E]?[.)]? +', '', h)}", "", demote(b.strip()), ""]
    return ([f"### Research notes (earlier dossier, {ERA})", ""] + out) if out else []


def split_place(raw):
    p = (raw or "").strip()
    if not p or re.match(r"(?i)(unknown|n/?a|-)$", p):
        return "UNKNOWN", "UNKNOWN"
    p = re.sub(r"(?i)\bnangloi\b", "Delhi", p)
    for rx, fix in ((r"najafgarh", "Delhi"), (r"dahisar", "Mumbai"), (r"chandighar", "Chandigarh"), (r"gurgam", "Gurugram"),
                    (r"u\.?p\.?(?=\s*(?:[,/&|]|$))", "Uttar Pradesh"), (r"ahemdabad", "Ahmedabad"), (r"(?:j|jammu)\s*(?:&|and)\s*(?:k|kashmir)(?=\W|$)", "Jammu-Kashmir"), (r"u\.?p\.?\s+(?=\w)", "Uttar Pradesh, ")):
        p = re.sub(r"(?i)\b" + rx, fix, p)
    # city level only: anything with a number is an address fragment and is dropped
    bits = [b.strip() for b in re.split(r"[,/&|]| and ", p) if b.strip() and not re.search(r"\d", b)]
    states = [b for b in bits if b.lower() in STATES]
    cities = [b for b in bits if b.lower() not in STATES and b.lower() != "india"]
    return (cities[0] if cities else "UNKNOWN"), (states[0] if states else "UNKNOWN")


def unique_posts(posts):
    seen, out = set(), []
    for p in posts:
        if p["shortcode"] not in seen:
            seen.add(p["shortcode"])
            out.append(p)
    return out


class Ctx:
    def __init__(self):
        self.roster = list(csv.DictReader(open(ID.ROSTER, encoding="utf-8-sig")))
        self.nonex = list(csv.DictReader(open(BE.NONEX, encoding="utf-8-sig")))
        self.primary, self.num, self.unmatched = {}, {}, []
        if CF.NX:
            found, self.unmatched = nx.mapping(self.roster)
            self.files = {}
            for row, items in found.items():
                for n, path in items:
                    f = os.path.basename(path)
                    self.files[f] = open(path, encoding="utf-8").read()
                    self.primary.setdefault(row, []).append(f)
                self.num[row] = min(n for n, _ in items)
            self.versions = []
        else:
            self.files, mapping = BE.map_files(self.roster)
            for f, rows in mapping.items():
                for r in rows:
                    self.primary.setdefault(r, []).append(f)
            self.versions = FD.version_files()
        self.handle_rows = {}
        for i, r in enumerate(self.roster, 1):
            if ID.ig_handle(r["Instagram"]):
                self.handle_rows.setdefault(ID.ig_handle(r["Instagram"]), []).append(i)
        self.ig = FD.IGDB()
        self.links = load(os.path.join(ROOT, "web_data", "links.json"), {})
        self.overrides = YC.load_overrides()
        self.cats = {}
        if CF.NX:
            for row, fs in self.primary.items():
                self.cats[row] = nx.categorise(self.files[fs[0]], self.roster[row - 1])
        for line in [] if CF.NX else open(os.path.join(CF.SCRIPTS, "categories.txt"), encoding="utf-8"):
            r, c, tg = line.rstrip("\n").split("|")
            self.cats[int(r)] = {"categories": c, "tags": tg, "basis": "manual review on 2026-11-30 of earlier dossier notes, "
                                 "public bio, hashtags and YouTube titles/topics where available"}
        p = os.path.join(CF.SCRIPTS, "ig_review.csv")
        self.igrev = {r["shortcode"]: r for r in csv.DictReader(open(p, encoding="utf-8"))} if os.path.exists(p) else {}
        self.internal = set()
        for r in self.roster + self.nonex:
            for k in ("Email", "Exec POC Email"):
                for e in FD.EMAIL.findall(r.get(k) or ""):
                    self.internal.add(e.lower())
        both = self.roster + self.nonex
        self.exec_emails = {e.lower() for r in both for e in FD.EMAIL.findall(r.get("Exec POC Email") or "")}
        self.vendors = {v for r in both if len(v := (r.get("Vendor Code") or "").strip()) >= 5}
        self.phones = {d_[-10:] for r in both if len(d_ := re.sub(r"\D", "", r.get("Phone") or "")) >= 10}


def gather(cx, i):
    row = cx.roster[i - 1]
    d = {"i": i, "row": row, "name": row["Creator Name"].strip(), "team": row["Team"].strip() or "UNKNOWN",
         "handle": ID.ig_handle(row["Instagram"])}
    d["igurl"] = f"https://www.instagram.com/{d['handle']}/" if d["handle"] else ""
    files = cx.primary.get(i, [])
    files = sorted(files, key=lambda f: -len(cx.files[f]))
    d["files"] = files
    d["num"] = nx.label(cx.num[i]) if CF.NX else f"{i:03d}"
    d["rtype"] = (row.get("Type") or "Non-Exclusive") if CF.NX else "Exclusive"
    d["old"] = [(f, *FD.split_md(cx.files[f])) for f in files]
    d["versions"] = FD.matching_versions(row, cx.versions)
    g = cx.ig.get(d["handle"])
    g["posts"] = unique_posts(g["posts"])
    d["ig"] = g
    # YouTube
    d["yt_state"], d["yt"], d["ytl"], d["ysum"] = "NOT APPLICABLE - roster YouTube URL is blank", None, [], None
    cached = lambda *p: os.path.exists(os.path.join(BE.DATA, *p))
    d["yt_found"] = ""
    if row["YouTube"].strip() or cached("channels", f"row-{i:03d}.json"):   # second case: channel found through the creator's own bio link
        rec = BE.jload("channels", f"row-{i:03d}.json") if cached("channels", f"row-{i:03d}.json") else None
        if rec and rec.get("discovered"):
            d["yt_found"] = f"{rec['roster_url']} ({rec['method']})"
        cid = rec["channel"]["id"] if rec and rec["channel"] else ""
        if rec is None or cid and not (cached("videos", f"{cid}.json") and cached("paid_flags", f"{cid}.json")):
            d["yt_state"] = "PENDING - YouTube data not fetched yet (API quota)"
        elif rec["channel"]:
            a = BE.audit(row, rec, cx.overrides)
            ytl, summ = BE.yt_section(row, a)
            d.update(yt=a, ytl=ytl, ysum=summ, yt_state="AUDITED" if summ else "UNVERIFIED / IDENTITY CONFLICT")
        else:
            d["yt_state"] = "UNKNOWN - roster URL does not resolve"
    d["links"] = cx.links.get(str(i), [])
    return d


def build(cx, d):
    row, g, a, ys, name = d["row"], d["ig"], d["yt"], d["ysum"], d["name"]
    snap = g["snapshot"]
    snapdate = snap["observed_at"][:10] if snap else ""
    prim = d["old"][0] if d["old"] else None
    front0 = prim[1] if prim else ""
    sections = [s for o in d["old"] for s in ([("Identity", "\n".join(l for l in o[2].split("\n") if not l.startswith("# ")))]
                                              if o[2] else []) + o[3]]
    if ys:  # drop the boilerplate "INCOMPLETE" text that the API audit replaces
        sections = [(h, b) for h, b in sections if not h.startswith("YouTube - Full Rule Applied")]
        sections = [(h, "\n".join(l for l in b.split("\n") if not re.match(r"- \([^\n]*(?:YouTube|YOUTUBE)", l))
                     if FD.bucket(h) == "triples" else b) for h, b in sections]
    fv = lambda k: (re.search(rf'^\s*{k}:\s*"?([^"\n]*)', front0, re.M) or [0, ""])[1].strip()

    prior = {}
    for o in d["old"]:
        prior.update(FD.prior_ig_rows(cx.files[o[0]]))
    # ---------- Instagram posts from scraper ----------
    posts = g["posts"][:30]
    scan = []
    for p in posts:
        r = FD.caption_scan(p)
        rev = cx.igrev.get(p["shortcode"])
        t = (rev["type"] if rev and rev["type"] else (r["type"] if r else "NOT CHECKED"))
        brand = rev["brand"] if rev else ""
        old_ = prior.get(p["shortcode"])
        if not brand and t in "AB" and old_ and re.search(r"\w", old_[1]) and not re.search(r"(?i)unknown|no single|none", old_[1]):
            brand = old_[1]
        if not brand and t in "AB":
            hs = [e["brand_name"] or "@" + e["brand_handle"] for e in g["evidence"]
                  if e["shortcode"] == p["shortcode"] and e["brand_kind"] == "brand"]
            brand = hs[0] if hs else "UNKNOWN BRAND"
        proof = "; ".join(dict.fromkeys(f"{x[0]}" for x in r["proof"][:3])) if r and t != "C" else ""
        old = prior.get(p["shortcode"])
        scan.append({"p": p, "t": t, "brand": brand, "proof": proof, "prior": old[2] if old else "",
                     "url": p["permalink"] or f"https://www.instagram.com/p/{p['shortcode']}/"})
    sc = Counter(s["t"] for s in scan)
    m = re.search(r"A\s*=\s*(\d+)\D+B\s*=\s*(\d+)\D+C\s*=\s*(\d+)\D+total\s*=\s*(\d+)", front0)
    research_counts = dict(zip("ABC", map(int, m.groups()[:3])), total=int(m.group(4))) if m else None
    if not research_counts and prior:
        c = Counter(v[2] for v in prior.values())
        research_counts = {"A": c["A"], "B": c["B"], "C": c["C"], "total": sum(c.values()), "note": "counted from table rows"}

    # ---------- disclosed brand evidence ----------
    brands = []  # (date, platform, brand, type, basis, url)
    done = set()
    for s in scan:
        if s["t"] in ("A", "B"):
            done.add(s["p"]["shortcode"])
            brands.append(((s["p"]["d"] or "")[:10], "Instagram", s["brand"], s["t"], f"caption scan: {s['proof'] or 'reviewed'}", s["url"]))
    for code, (dt, br, t, note, url) in prior.items():
        if t in "AB" and code not in done:
            brands.append((dt, "Instagram", br, t, "research audit (earlier dossier): " + clean(note, 160), url))
    if ys:
        for x in a["last"]:
            if x["type"] in "AB":
                brands.append((x["date"], "YouTube", x.get("brand") or "UNKNOWN BRAND", x["type"],
                               "; ".join(dict.fromkeys(p[0] for p in x["proof"][:3])) or x.get("note", ""), BE.watch(x["id"])))
    brands.sort(key=lambda b: b[0], reverse=True)
    paid_brands = list(dict.fromkeys(b[2] for b in brands if b[3] == "A" and b[2] and "UNKNOWN" not in b[2].upper() and b[2] != "-"))
    likely_brands = list(dict.fromkeys(b[2] for b in brands if b[3] == "B" and b[2] and "UNKNOWN" not in b[2].upper()
                                       and b[2] != "-" and b[2] not in paid_brands))

    # ---------- collabs ----------
    collab = {}
    for p in g["posts"][:60]:
        for h in json.loads(p["coauthors_json"] or "[]") + ([p["owner_username"]] if p["owner_username"] else []):
            h = h if isinstance(h, str) else h.get("username", "")
            if h and h.lower() != d["handle"]:
                collab.setdefault(h.lower(), []).append(((p["d"] or "")[:10], p["permalink"] or f"https://www.instagram.com/p/{p['shortcode']}/"))
    ytc = {}
    if ys:
        own = (a["ch"]["snippet"].get("customUrl") or "").lstrip("@").lower()
        for x in a["last"]:
            for h in re.findall(r"(?<![\w.])@([A-Za-z0-9_.\-]{3,30})", x["title"]):
                if h.lower() != own:
                    ytc.setdefault(h.rstrip("."), []).append((x["date"], BE.watch(x["id"])))

    # ---------- safety ----------
    flags = []
    for p in g["posts"]:
        for label, rx in IG_SAFETY:
            m_ = rx.search(p["caption"] or "")
            if m_:
                flags.append(((p["d"] or "")[:10], "Instagram", label, m_.group(0),
                              p["permalink"] or f"https://www.instagram.com/p/{p['shortcode']}/"))
    if ys:
        flags += [(x[0], "YouTube", x[2], x[3], BE.watch(x[1])) for x in a["risk"]]
    if not CF.NX:
        flags += [tuple(x) for x in RS.EXTRA_FLAGS.get(d["num"], [])]
    flags.sort(reverse=True)
    gaps_b = [b for b in brands if b[3] == "B"]
    assessed = bool(posts or prior or (ys and a["last"]))

    # ---------- public links / contact ----------
    bio = clean(snap["biography"]) if snap and snap["biography"] else ""
    ytdesc = clean(a["ch"]["snippet"].get("description", "")) if ys else ""
    links = {}
    if snap:
        for u in re.findall(r"https?://[^\s\"'\\\]\[,]+", f"{snap['website'] or ''} {snap['bio_links_json'] or ''}"):
            links.setdefault(u.rstrip("/"), f"Instagram profile ({snapdate})")
    if ys:
        for u in SOCIAL_LINK.findall(a["ch"]["snippet"].get("description", "")):
            links.setdefault(u.rstrip("./"), "YouTube channel description")
        c = Counter(u.rstrip("./") for x in a["last"] for u in set(SOCIAL_LINK.findall(x["description"])))
        for u, n in c.most_common(15):
            if n >= max(3, len(a["last"]) // 4):
                links.setdefault(u, f"repeated in {n} of the last {len(a['last'])} video descriptions")
    for lp in d["links"]:
        for u in lp.get("links", []):
            links.setdefault(u.rstrip("/"), f"creator's link page {lp['url']}")
    contacts = {}
    if snap:
        for e in FD.EMAIL.findall(snap["biography"] or ""):
            contacts.setdefault(e.lower(), (d["igurl"], snapdate, "Instagram bio"))
    if ys:
        for e in FD.EMAIL.findall(a["ch"]["snippet"].get("description", "")):
            contacts.setdefault(e.lower(), (ys["channel_url"], TODAY, "YouTube channel description"))
        c = Counter(e.lower() for x in a["last"] for e in set(FD.EMAIL.findall(x["description"])))
        for e, n in c.most_common(3):
            if n >= 3:
                contacts.setdefault(e, (ys["channel_url"], TODAY, f"{n} of the last {len(a['last'])} video descriptions"))
    contacts = {e: v for e, v in contacts.items() if e not in cx.exec_emails}
    manager = []
    for src, text in (("Instagram bio", bio), ("YouTube channel description", ytdesc)):
        for m_ in re.finditer(r"manag(?:ed|ement)\s*(?:by)?\s*[:\-–|]?\s*(@[\w.]+)", text, re.I):
            manager.append((m_.group(1).rstrip("."), src))
    old_mgr = re.search(r"[Mm]anaged by (@[\w.]+)", "\n".join(b for _, b in sections))
    if not manager and old_mgr:
        manager.append((old_mgr.group(1).rstrip("."), "earlier research note on the public bio"))

    # ---------- identity / location / category ----------
    raw_place = row["Location"] or fv("location_city")
    city, state = split_place(raw_place)
    cat = cx.cats.get(d["i"], {})
    cats = list(dict.fromkeys(y for x in cat.get("categories", "").split(";") if x.strip()
                              for y in CATEGORY_MAP.get(x.strip(), x.strip()).split("+")))
    tags = [x.strip() for x in cat.get("tags", "").split(";") if x.strip()]
    cat_basis = cat.get("basis", "")
    live_f = snap["followers"] if snap and snap["followers"] is not None else None
    old_live = fv("live_instagram_followers_rounded") or fv("instagram_followers")
    if CF.NX and old_live.upper().startswith("UNKNOWN"):
        old_live = ""
    roster_f = row["Instagram Followers"].strip()
    topics = list(dict.fromkeys(t.rsplit("/", 1)[-1].replace("_", " ") for t in
                                (a["ch"].get("topicDetails", {}).get("topicCategories", []) if ys else [])))
    hashtags = Counter(h.lower().lstrip("#") for p in g["posts"][:60] for h in json.loads(p["hashtags_json"] or "[]"))
    fmts = Counter(p["format"] for p in posts if p["format"])
    dates = sorted(x for x in ((p["d"] or "")[:10] for p in posts) if x)
    nonex = [m_ for m_ in cx.nonex if (d["handle"] and ID.ig_handle(m_["Instagram"]) == d["handle"])
             or BE.norm_name(m_["Creator Name"]) == BE.norm_name(name)]
    yt_url = ys["channel_url"] if ys else ""
    c_yt = {k: ys[k] for k in "ABC"} if ys else None

    # ---------- facts & triples ----------
    F = []  # field, value, confidence, source, date

    def fact(k, v, conf, src, dt):
        F.append((k, v if v not in (None, "") else "UNKNOWN", conf if v not in (None, "", "UNKNOWN") else "Unknown", src, dt))

    R = "roster 2026-11-16 (local file)"
    fact("name", name, "Likely", R, "2026-11-16")
    fact("team", d["team"], "Likely", R, "2026-11-16")
    fact("roster_type", d["rtype"], "Likely", R, "2026-11-16")
    if CF.NX:
        fact("roster_row", d["i"], "Likely", R, "2026-11-16")
    fact("instagram_handle", "@" + d["handle"] if d["handle"] else "", "Verified" if snap else "Likely", d["igurl"] if snap else R, snapdate or "2026-11-16")
    fact("instagram_followers_live_exact", live_f, "Verified", d["igurl"], snapdate)
    if old_live and live_f is None:
        fact("instagram_followers_earlier_check_rounded", old_live, "Likely", d["igurl"] or "earlier dossier", "2026-11-26")
    fact("instagram_followers_roster", roster_f, "Likely", R, "2026-11-16")
    fact("instagram_engagement_rate_roster_pct", row["IG ER (%)"], "Likely", R, "2026-11-16")
    fact("instagram_bio", bio, "Verified", d["igurl"], snapdate)
    fact("youtube_status", d["yt_state"], "Verified" if ys else "Unknown", yt_url or R, TODAY)
    if d["yt_found"]:
        fact("youtube_channel_found_via", d["yt_found"], "Verified" if ys else "Unknown", "creator's own link; the roster has no YouTube URL for this creator", TODAY)
    if ys:
        conf = "Verified" if ys["identity"].startswith("VERIFIED") else "Likely"
        fact("youtube_channel", yt_url, conf, yt_url, TODAY)
        fact("youtube_subscribers_live_rounded_by_youtube", ys["subscribers_live"], conf, yt_url, TODAY)
        fact("youtube_total_views", ys["total_views"], conf, yt_url, TODAY)
        fact("youtube_total_videos", ys["total_videos"], conf, yt_url, TODAY)
    elif row["YouTube"].strip():
        fact("youtube_roster_url_unconfirmed", row["YouTube"].strip(), "Unverified", R, "2026-11-16")
    fact("youtube_subscribers_roster", row["YouTube Subscribers"], "Likely", R, "2026-11-16")
    city_bio = city != "UNKNOWN" and city.lower() in (bio + " " + ytdesc).lower()
    fact("city", city, "Verified" if city_bio else "Likely", d["igurl"] if city_bio else R, snapdate if city_bio and snapdate else "2026-11-16")
    fact("state_or_region", state, "Likely", R, "2026-11-16")
    cat_conf = cat.get("confidence", "Likely")
    fact("categories", ", ".join(cats), cat_conf, cat_basis if cats else "-", TODAY)
    fact("tags", ", ".join(tags), cat_conf, cat_basis if tags else "-", TODAY)
    fact("manager_public", ", ".join(dict.fromkeys(x for x, _ in manager)), "Verified" if manager and "earlier" not in manager[0][1] else "Likely",
         manager[0][1] if manager else "-", TODAY)
    for e, (src, dt, where) in contacts.items():
        fact("public_contact_email", e, "Verified", f"{where}: {src}", dt)
    if not contacts:
        fact("public_contact_email", "", "Unknown", "Instagram bio and YouTube description checked where available", TODAY)
    for k in ("date_of_birth_or_age", "gender_or_pronouns", "relationship_or_family"):
        fact(k, "", "Unknown", "recorded only if publicly stated by the creator", TODAY)
    fact("audience_demographics", "", "Unknown", "not published; needs creator platform insights", TODAY)

    T = [(name, k.replace("_", " "), v, c, s, dt) for k, v, c, s, dt in F if k not in ("instagram_bio", "tags", "categories")]
    T += [(name, "has category", x, cat_conf, cat_basis, TODAY) for x in cats]
    T += [(name, "has tag", x, cat_conf, cat_basis, TODAY) for x in tags]
    T += [(name, "has content pillar (hashtag)", "#" + h, "Likely", d["igurl"], snapdate or TODAY) for h, n in hashtags.most_common(5) if n >= 3]
    T += [(name, "has YouTube topic", t, "Likely", yt_url, TODAY) for t in topics]
    T += [(name, "has disclosed commercial content for", b[2], "Verified" if b[1] == "YouTube" else "Likely", b[5], b[0])
          for b in {x[2]: x for x in brands if x[2] in paid_brands}.values()]
    T += [(name, "has likely undisclosed promotion for", b, "Likely", "see Brand History", TODAY) for b in likely_brands]
    T += [(name, "collaborated with (Instagram co-author)", "@" + h, "Verified", v[0][1], v[0][0]) for h, v in list(collab.items())[:15]]
    T += [(name, "mentioned in video title", "@" + h, "Likely", v[0][1], v[0][0]) for h, v in list(ytc.items())[:10]]
    T += WK.triples(row.get("Vendor Code"), name)          # 2026 OP Wrapped (official YouTube API)
    T += [(name, "has safety keyword flag", f[2], "Unverified", f[4], f[0]) for f in {x[2]: x for x in flags}.values()]
    if ys:
        T += [(name, f"youtube_last_30_{k}", ys[k], "Likely", yt_url, TODAY) for k in "ABC"]
    if research_counts:
        T += [(name, f"instagram_research_audit_{k}", research_counts[k], "Likely", "earlier dossier audit", "2026-11-26") for k in "ABC"]
    if scan:
        T += [(name, f"instagram_caption_scan_{k}", sc[k], "Likely", d["igurl"], snapdate or TODAY) for k in "ABC"]

    unknown = [(k, s) for k, v, c, s, dt in F if v == "UNKNOWN"]

    # ---------- summary ----------
    S = [f"{name} is listed on the Opraah {d['rtype']} roster" + (f" ({d['team']} team)." if d["team"] != "UNKNOWN" else ".")]
    if cats:
        S.append(f"Content categories ({cat_conf}): {', '.join(cats)}.")
    if cat.get("summary"):
        S.append(cat["summary"].rstrip(".") + ".")
    if d["handle"]:
        S.append(f"Instagram @{d['handle']}: " + (f"{live_f} followers on {snapdate}." if live_f is not None
                 else f"roster lists {roster_f or 'no'} followers (16 Nov); no exact live figure held."))
    else:
        S.append("No Instagram handle in the roster.")
    S.append(f"YouTube: {ys['subscribers_live']} subscribers, {ys['total_videos']} videos ({TODAY})." if ys else f"YouTube: {d['yt_state']}.")
    S.append(f"City: {city}." + (f" State/region: {state}." if state != "UNKNOWN" else ""))
    S.append("Disclosed commercial work found for: " + ", ".join(paid_brands[:10]) + "." if paid_brands
             else "No named brand with paid proof was found in the content checked." if assessed else "Content could not be checked.")

    # ---------- document ----------
    y = lambda v: json.dumps(v, ensure_ascii=False)
    front = {"creator_number": d["num"], "roster_row": d["i"], "name": name, "team": d["team"], "roster_type": d["rtype"],
             "instagram_handle": "@" + d["handle"] if d["handle"] else "UNKNOWN", "instagram_url": d["igurl"] or "UNKNOWN",
             "youtube_url": yt_url or "UNKNOWN", "youtube_status": d["yt_state"], "city": city, "state_or_region": state,
             "categories": cats or ["UNKNOWN"], "tags": tags or ["UNKNOWN"], "category_confidence": cat_conf if cats else "Unknown",
             "instagram_followers_roster": roster_f or "UNKNOWN", "instagram_followers_live": live_f if live_f is not None else "UNKNOWN",
             "instagram_followers_live_date": snapdate or "UNKNOWN",
             "youtube_subscribers_roster": row["YouTube Subscribers"] or "UNKNOWN",
             "youtube_subscribers_live": ys["subscribers_live"] if ys else "UNKNOWN",
             "disclosed_brands": paid_brands, "safety_keyword_flags": len(flags), ("also_in_exclusive_file" if CF.NX else "also_in_non_exclusive_file"): bool(nonex),
             "last_updated": TODAY}
    L = ["---"] + [f"{k}: {y(v)}" for k, v in front.items()] + ["---", "", f"# {d['num']} - {name}", "",
         "> **How to read this file.** Sections 1-19 hold current facts. Blocks headed \"Research notes\" are kept from the "
         "earlier dossiers; where they disagree with a generated fact or table, the generated one (newer, with a source) "
         "wins. Confidence: Verified = live profile or own post; Likely = roster or content review; Unverified; Unknown. "
         "A = disclosed / proof token, B = likely promotion with no disclosure (never call it paid), C = no sponsorship signal.", ""]
    if not CF.NX and d["i"] == 210:
        L += ["**Duplicate roster row:** the roster lists this creator twice (rows 131 and 210). "
              "The same data is merged in both; treat creator 131 as the main dossier.", ""]
    if CF.NX and len(cx.handle_rows.get(d["handle"], [])) > 1:
        L += [f"**Roster conflict:** this Instagram handle is on roster rows {cx.handle_rows[d['handle']]}. The team must confirm.", ""]
    if not CF.NX and d["handle"] == "ishowayuu":
        L += ["**Roster conflict:** rows 164 (Sahil) and 216 (Vivek Chaurasiya) carry the same Instagram URL. "
              "Instagram facts may belong to only one of them. The team must confirm.", ""]
    if CF.NX:
        res = RS.load("nonexclusive", d["num"])[0]
    else:  # the three Exclusive creators researched in the Super Exclusive set share that result
        se_slug = {94: "tage-tunia", 115: "suhana-grover", 152: "mahi-deswal"}.get(d["i"])
        res = RS.load("superexclusive", se_slug)[0] if se_slug else RS.load("exclusive", d["num"])[0]
    # ---------- pitch card ----------
    roll, unnamed = KB.rollup(brands)
    lang, lang_conf, lang_n = KB.languages([p["caption"] for p in g["posts"][:60]] + ([x["title"] for x in a["last"]] if ys else []),
                                           [x.get("language") for x in a["last"]] if ys else [])
    eng = [(p["likes"] + p["ncomments"]) / live_f * 100 for p in g["posts"][:30] if live_f and p["likes"] is not None and p["ncomments"] is not None]
    er = f"median engagement {statistics.median(eng):.2f}% ({len(eng)} posts)" if len(eng) >= 5 else (f"engagement {row['IG ER (%)']}% per roster (Likely)" if row["IG ER (%)"].strip() else "engagement UNKNOWN")
    views = [int(x["stats"]["viewCount"]) for x in a["last"] if x["stats"].get("viewCount")] if ys else []
    items = [((p["d"] or "")[:10], "Instagram", p["caption"], p["permalink"] or f"https://www.instagram.com/p/{p['shortcode']}/") for p in g["posts"]]
    if ys:
        items += [(u["published"][:10], "YouTube", u["title"] + " " + u["description"], BE.watch(u["id"])) for u in a["v"]["uploads"]]
    reported = [f"{r[0]}: {r[1]} ({r[2]}; {r[4]})" for r in ((res or {}).get("controversies") or [])]
    place_conf = "Verified" if city_bio else ("Likely" if city != "UNKNOWN" else "Unknown")
    card = {"name": name, "set": CF.SET_LABEL, "team": d["team"], "categories": cats, "tags": tags, "cat_conf": cat_conf if cats else "Unknown",
            "city": city, "state": state, "place_conf": place_conf, "languages": lang, "lang_conf": lang_conf,
            "ig": [(d["handle"], live_f, er)] if d["handle"] else [],
            "yt": [(ys["channel_url"].rsplit("/", 1)[-1], int(ys["subscribers_live"] or 0), f"{int(statistics.median(views)):,}" if views else "UNKNOWN")] if ys else [],
            "manager": ", ".join(dict.fromkeys(x for x, _ in manager)), "contact": ("Public: " + ", ".join(contacts) + ". " if contacts else "") +
            "Through Opraah management" + (" (stated in public bio)" if manager else " (internal POC is in the roster, not in this file)"),
            "roll": roll, "unnamed": unnamed, "exposure": KB.exposure(roll), "safety": KB.safety(items, len(gaps_b), flags, reported),
            "unknown": [k.replace("_", " ") for k, _ in unknown] + (["YouTube channel"] if not ys else []) + ["rates", "audience"],
            "dups": [x for x in DUPS.get(d["num"] if CF.NX else f"EX-{d['i']:03d}", []) if x["strength"] != "weak" or CF.NX],
            "checked": f"Instagram {snapdate or 'not collected'}; YouTube {TODAY if ys else 'n/a'}; research {TODAY}", "minor": False}
    L += KB.pitch_card(card)
    L += ["## 1. Summary", "", " ".join(S), ""]
    if res:
        L += ["## Public Profile Research (web, achievements, family, controversies)", ""] + RS.markdown(res, md)
    L += ["## 2. Fact Sheet", ""]
    L += md(["field", "value", "confidence", "source", "date_checked"], F)
    L += [""] + notes(sections, "facts")

    L += ["## 3. Entities", "", "```yaml", "creator:", f"  id: creator-{d['num'].lower()}", f"  name: {y(name)}",
          f"  team: {y(d['team'])}", "platforms:"]
    if d["handle"]:
        L += ["  - type: instagram", f"    handle: {y(d['handle'])}", f"    url: {y(d['igurl'])}"]
    if ys:
        L += ["  - type: youtube", f"    channel_id: {y(ys['channel_id'])}", f"    url: {y(yt_url)}"]
    L += ["place:", f"  city: {y(city)}", f"  state_or_region: {y(state)}",
          "managers: " + y(list(dict.fromkeys(x for x, _ in manager))),
          "brands_disclosed: " + y(paid_brands), "brands_likely: " + y(likely_brands),
          "collaborators_instagram: " + y(["@" + h for h in collab]),
          "accounts_mentioned_in_video_titles: " + y(["@" + h for h in ytc]), "```", ""] + notes(sections, "entities")

    L += ["## 4. Platforms and Public Links", "", "### Instagram profile", ""]
    if snap:
        L += md(["field", "value"], [("url", d["igurl"]), ("observed", snapdate), ("followers", snap["followers"]),
                ("following", snap["following"]), ("media count", snap["media_count"]), ("full name", snap["full_name"]),
                ("bio", bio or "EMPTY"), ("website", snap["website"]),
                ("verified badge", {1: "yes", 0: "no"}.get(snap["is_verified"], "NOT RETURNED")),
                ("private", {1: "yes", 0: "no"}.get(snap["is_private"], "NOT RETURNED"))])
    else:
        L.append(f"No exact profile snapshot held (collection status: {g['status']})." +
                 (f" Earlier check recorded about {old_live} followers." if old_live else ""))
    L += ["", "### Public links the creator lists", ""]
    L += md(["url", "where found"], list(links.items())[:45]) if links else ["NOT FOUND."]
    L.append("\nLinked accounts other than the roster Instagram / YouTube are listed only; their content is not audited.")
    for lp in d["links"]:
        if "error" not in lp and (lp.get("title") or lp.get("description")):
            L.append(f"\n- Link page {lp['url']}: \"{clean(lp.get('title'), 120)}\" - {clean(lp.get('description'), 250)}")
    L += ["", f"### Cross-file check ({CF.OTHER_LABEL}, 16 Nov)", ""]
    L += BE.crossfile_section(cx.roster, [d["i"]], cx.nonex)[4:]

    L += ["## 5. Categories and Tags", "", f"- **Categories ({cat_conf}):** {', '.join(cats) or 'UNKNOWN'}",
          f"- **Tags ({cat_conf}):** {', '.join(tags) or 'UNKNOWN'}", f"- **Basis:** {cat_basis or 'not enough content to categorise'}",
          f"- **YouTube-assigned topics:** {', '.join(topics) or 'NONE / NOT APPLICABLE'}", ""]

    L += ["## 6. Content DNA", ""]
    if posts:
        L.append(f"- **Instagram formats (latest {len(posts)} collected):** " + (", ".join(f"{k} {v}" for k, v in fmts.items()) or "UNKNOWN"))
        if len(dates) > 1:
            span = (date.fromisoformat(dates[-1]) - date.fromisoformat(dates[0])).days
            L.append(f"- **Instagram cadence:** {dates[0]} to {dates[-1]}" + (f", about {len(dates) / span * 7:.1f} posts per week" if span else ""))
        L.append("- **Top Instagram hashtags:** " + (", ".join(f"#{h} ({n})" for h, n in hashtags.most_common(15)) or "NONE"))
        hooks = [clean((p["caption"] or "").split("\n")[0], 110) for p in posts if p["caption"] and len(p["caption"].split()) >= 4][:8]
        if hooks:
            L += ["- **Recent Instagram caption openings:**"] + [f"  - {h}" for h in hooks]
    if ys and a["last"]:
        fm = Counter(x["format"] for x in a["last"])
        tags_ = Counter(h.lower() for x in a["last"] for h in re.findall(r"#\w+", x["title"] + " " + x["description"]))
        L.append(f"- **YouTube formats (last {len(a['last'])}):** " + ", ".join(f"{k} {v}" for k, v in fm.items()))
        L.append("- **Top YouTube hashtags:** " + (", ".join(f"{h} ({n})" for h, n in tags_.most_common(12)) or "NONE"))
        L += ["- **Recent YouTube titles:**"] + [f"  - {clean(x['title'], 110)}" for x in a["last"][:8]]
        L.append("- Cadence, languages, performance and top videos: see section 8.")
    if not posts and not ys:
        L.append("See research notes below." if notes(sections, "dna") else "UNKNOWN - no content collected.")
    L += [""] + notes(sections, "dna")

    L += ["## 7. Instagram Audit", ""]
    if research_counts:
        L.append(f"- **Research audit ({ERA}, captions / video narratives):** A={research_counts['A']}, B={research_counts['B']}, "
                 f"C={research_counts['C']}, total={research_counts['total']}")
    if scan:
        L += [f"- **Caption scan of scraper posts ({snapdate or 'scraper'}):** A={sc['A']}, B={sc['B']}, C={sc['C']}, "
              f"not checked={sc['NOT CHECKED']}, total={len(scan)}. Rule-based on caption text, with A/B rows hand-reviewed on 30 Nov; the app's "
              "\"Paid partnership\" label and spoken mentions are not visible to it.", "",
              f"### Latest {len(scan)} Instagram posts (scraper)", ""]
        L += md(["DATE", "URL", "FORMAT", "BRAND", "SCAN TYPE", "EARLIER AUDIT", "LIKES", "COMMENTS", "VIEWS", "CAPTION"],
                [((s["p"]["d"] or "")[:10], s["url"], s["p"]["format"], s["brand"] or "-", s["t"], s["prior"] or "-",
                  s["p"]["likes"], s["p"]["ncomments"], s["p"]["nviews"],
                  clean(s["p"]["caption"], 280) if s["p"]["caption"] is not None else "NOT COLLECTED") for s in scan])
    else:
        L.append(f"- No posts in the scraper database (status: {g['status']}).")
    L += [""] + WK.markdown_ig(row.get("Vendor Code")) + notes(sections, "ig", "counts")

    L += ["## 8. YouTube Audit", ""]
    if d["ytl"]:
        body = d["ytl"]
        body = body[next((k for k, l in enumerate(body) if l.startswith("- **Identity check")), 0):]
        if "### YouTube triples" in body:
            body = body[:body.index("### YouTube triples")]
        L += body
    else:
        L += [f"- **Status:** {d['yt_state']}"]
        if row["YouTube"].strip():
            L.append(f"- **Roster URL:** {row['YouTube'].strip()} - nothing is attributed. Team must confirm the correct URL.")
        else:
            L.append("- No channel is attributed. A/B/C counts do not exist; do not read this as zero deals.")
    L += [""] + WK.markdown(row.get("Vendor Code")) + notes(sections, "youtube")

    L += ["## 9. Brand History", "", f"- **Brands with disclosure / proof token (A):** {', '.join(paid_brands) or 'none named'}",
          f"- **Likely promotions, undisclosed (B):** {', '.join(likely_brands) or 'none named'}", ""]
    L += md(["DATE", "PLATFORM", "BRAND", "TYPE", "BASIS", "URL"], brands) if brands else [
        "No A or B item in the content checked." if assessed else "UNKNOWN - no content to check."]
    if ys and a["older"]:
        L.append(f"\nOlder YouTube proof-token matches: {len(a['older'])} (table in section 8).")
    tagged = {}
    for e in g["evidence"]:
        if e["brand_kind"] == "brand":
            url = f"https://www.instagram.com/p/{e['shortcode']}/"
            tagged.setdefault((e["brand_name"] or "@" + e["brand_handle"], e["kind"]), []).append(((e["d"] or "")[:10], url))
    if tagged:
        L += ["", "### Brand accounts tagged or mentioned on Instagram (scraper rules; a tag or mention is NOT proof of payment)", ""]
        L += md(["brand", "kind of evidence", "posts", "latest date", "latest URL"],
                [(b, k, len(v), max(v)[0], max(v)[1]) for (b, k), v in sorted(tagged.items(), key=lambda x: max(x[1]), reverse=True)])
    L += [""] + notes(sections, "brands")

    L += ["## 10. Creator Collaborations", ""]
    rows_c = [("Instagram co-author / collab post", "@" + h, len(v), v[0][0], v[0][1]) for h, v in collab.items()]
    rows_c += [("tagged in YouTube title", "@" + h, len(v), v[0][0], v[0][1]) for h, v in ytc.items()]
    L += md(["kind", "account", "times", "latest date", "latest URL"], rows_c) if rows_c else ["None found in the collected posts."]
    L += ["\nA collaborator account may be a brand or media page, not a creator."] + [""] + notes(sections, "collabs")

    L += ["## 11. Audience", "", "UNKNOWN - age, gender and geography of the audience are not published. "
          "Needs the creator's Instagram insights / YouTube Analytics access.", ""]

    L += ["## 12. Brand Safety", ""]
    if not assessed:
        L.append("**UNKNOWN - CANNOT ASSESS** (no content collected).")
    else:
        L.append("Text-only keyword check of captions, titles and descriptions. Videos were not watched. This is NOT a safety clearance.")
        L += [""] + (md(["DATE", "PLATFORM", "ISSUE", "MATCHED TEXT", "URL"], flags[:40]) if flags else ["No keyword match."])
        L.append(f"\n- Disclosure gaps (B items): {len(gaps_b)}. Impact: confirm with creator / manager whether paid or gifted.")
    L += [""] + notes(sections, "safety")

    L += ["## 13. Triples", ""] + md(["subject", "predicate", "object", "confidence", "source", "date"], T) + [""] + notes(sections, "triples")

    J = {**front, "managers": list(dict.fromkeys(x for x, _ in manager)), "public_contact": list(contacts),
         "instagram": {"research_audit": research_counts, "caption_scan": {k: sc[k] for k in "ABC"} | {"total": len(scan)}},
         "youtube": ys or {"status": d["yt_state"]}, "likely_brands": likely_brands,
         "brand_safety": "CANNOT ASSESS" if not assessed else ("keyword flags - review" if flags else "no keyword match; not a clearance"),
         "unknown_fields": [k for k, _ in unknown]}
    if WK.record_ig(row.get("Vendor Code")):
        J["instagram_2026_wrapped"] = WK.record_ig(row.get("Vendor Code"))
    if WK.record(row.get("Vendor Code")):
        J["youtube_2026_wrapped"] = WK.record(row.get("Vendor Code"))
    L += ["## 14. JSON", "", "```json", json.dumps(J, ensure_ascii=False, indent=1), "```", ""] + notes(sections, "json")

    U = [(k, "UNKNOWN", s) for k, s in unknown]
    if not ys:
        U.append(("youtube audit", d["yt_state"], "roster URL only; similar-name channels are never attributed"))
    if not cats:
        U.append(("categories", "UNKNOWN", "not enough public content"))
    L += ["## 15. UNKNOWN Log", ""] + md(["field", "status", "searched / why"], U) + [""] + notes(sections, "unknown")

    last_ig = dates[-1] if dates else ""
    contact_a = ("Public contact: " + ", ".join(f"{e} ({v[2]})" for e, v in contacts.items()) if contacts else "No public email found") + \
                (f". Public management mention: {', '.join(dict.fromkeys(x for x, _ in manager))}." if manager else ".")
    qa = [("Who is this creator?", " ".join(S[:3])),
          ("Which team handles the creator?", d["team"] + " (roster)."),
          ("Has the creator worked with any brand?", ("Yes, with disclosure or proof token: " + ", ".join(paid_brands) + ". " if paid_brands else
           "No named brand with paid proof in the content checked. ") + ("Likely but unconfirmed: " + ", ".join(likely_brands) + "." if likely_brands else "")),
          ("Where is the creator based?", (f"City: {city}. " if city != "UNKNOWN" else "City unknown. ") + (f"State/region: {state}. " if state != "UNKNOWN" else "") +
           ("Stated in public bio." if city_bio else "Source is the roster (Likely)." if (city, state) != ("UNKNOWN", "UNKNOWN") else "")),
          ("How to contact?", contact_a),
          ("How many followers?", (f"Instagram {live_f} on {snapdate}. " if live_f is not None else f"Instagram roster figure {roster_f or 'UNKNOWN'} (16 Nov). ") +
           (f"YouTube {ys['subscribers_live']} subscribers on {TODAY} (rounded by YouTube)." if ys else "YouTube: " + d["yt_state"] + ".")),
          ("What content does the creator make?", ", ".join(cats + tags) or "UNKNOWN."),
          ("Who has the creator collaborated with?", ", ".join(["@" + h for h in list(collab)[:10]] + ["@" + h for h in list(ytc)[:6]]) or "No collaboration found in collected posts."),
          ("Is the creator brand safe?", "Cannot assess." if not assessed else (f"{len(flags)} keyword match(es), see section 12; review before use." if flags else "No keyword match in text; videos not watched, so not cleared.")),
          ("When did the creator last post?", f"Instagram: {last_ig or 'UNKNOWN'} (collected posts). YouTube: {a['last'][0]['date'] if ys and a['last'] else 'UNKNOWN'}."),
          ("What is the audience demographic?", "UNKNOWN - not published.")]
    L += ["## 16. Chatbot Q&A", ""] + [f"**Q: {q}**\nA: {clean(ans)}\n" for q, ans in qa] + notes(sections, "qa")

    conflicts = [s for s in scan if s["prior"] and s["t"] in "ABC" and s["prior"] != s["t"]]
    L += ["## 17. Audit and Counts", ""]
    rows_n = []
    if research_counts:
        t = research_counts
        rows_n.append(("Instagram research audit", t["A"], t["B"], t["C"], t["total"], "match" if t["A"] + t["B"] + t["C"] == t["total"] else "MISMATCH"))
    if scan:
        tot = sc["A"] + sc["B"] + sc["C"]
        rows_n.append(("Instagram caption scan", sc["A"], sc["B"], sc["C"], len(scan), "match" if tot == len(scan) else f"{sc['NOT CHECKED']} not checked"))
    if ys:
        rows_n.append(("YouTube last 30", ys["A"], ys["B"], ys["C"], ys["audited"], "match" if sum(ys[k] for k in "ABC") == ys["audited"] else "MISMATCH"))
    L += md(["audit", "A", "B", "C", "total", "check"], rows_n) if rows_n else ["No audit possible."]
    L.append(f"\n- Posts where the caption scan and earlier audit disagree: {len(conflicts)}" +
             ("".join(f"\n  - {s['url']}: earlier {s['prior']}, scan {s['t']}" for s in conflicts)))
    short = research_counts and research_counts["total"] < 30
    if short:
        L.append(f"- Earlier Instagram audit covered only {research_counts['total']} posts.")
    L.append("")

    # extra details that exist only in earlier draft versions
    have = {m_ for o in d["old"] for m_ in FD.POST_URL.findall(cx.files[o[0]])}
    extra, seen_lines = [], set(l.strip() for o in d["old"] for l in cx.files[o[0]].split("\n"))
    present = {FD.bucket(h) for h, _ in sections}
    for folder, fname, text, *_ in d["versions"]:
        _, _, secs = FD.split_md(text)
        block = []
        for h, b in secs:
            if FD.bucket(h) in ({"dna", "unknown", "qa", "entities"} - present):
                block += [f"#### {h}", demote(b.strip())]
                present.add(FD.bucket(h))
                have |= set(FD.POST_URL.findall(b))
                seen_lines |= {l.strip() for l in b.split("\n")}
                continue
            lines = []
            for l in b.split("\n"):
                ids = set(FD.POST_URL.findall(l))
                if ids - have and l.strip() not in seen_lines:
                    lines.append(l)
                    have |= ids
                    seen_lines.add(l.strip())
            if lines:
                tbl = [l for l in lines if l.lstrip().startswith("|")]
                if tbl:
                    head = next((x for x in b.split("\n") if x.lstrip().startswith("|")), "")
                    if head and head not in tbl:
                        lines = [head, "|" + "---|" * (head.count("|") - 1)] + lines
                block += [f"#### {h}", "", *lines, ""]
        if block:
            extra += [f"### From draft `{folder}/{fname}`", "", *block, ""]
    L += ["## 18. Details Found Only in Earlier Drafts (lower priority, not re-verified)", ""] + (extra or ["None."]) + [""]

    src = [d["igurl"]] if d["igurl"] else []
    if ys:
        src += [yt_url]
    src += [lp["url"] for lp in d["links"] if "error" not in lp]
    body_urls = re.findall(r"https?://[^\s|)<>\]\"'`]+", "\n".join(L))
    src += [u.rstrip(".,;:") for u in body_urls]
    src = list(dict.fromkeys(src))
    L += ["## 19. Sources", "", "Local files (not public URLs): exclusive and non-exclusive rosters dated 2026-11-16; "
          f"Instagram scraper database; YouTube Data API responses fetched {TODAY}.", ""] + [f"- {u}" for u in src]
    L += [""] + notes(sections, "sources")
    for o in d["old"]:   # every earlier source file in full, exactly as supplied
        L += KB.source_appendix(cx.files[o[0]], f"Original source file {o[0]}",
                                ["YouTube placeholders such as 'INCOMPLETE / UNKNOWN' are replaced by the official YouTube data above.",
                                 "Rounded follower counts are replaced by exact counts above."])
    se_src = {94: "tuniaa___", 115: "beautifulicious_ori", 152: "mahideswall"}.get(d["i"]) if not CF.NX else None
    if se_src:  # the Meta audit supplied on 1 Dec 2026 for a creator who is also on the Exclusive roster
        L += KB.supplied_appendix(os.path.join(CF.DOWN, "superexclusive_knowledge_graph", "source", se_src + ".md"), se_src,
                                  ["Follower counts in it are rounded; exact counts are above.", "Its A/B/C labels count promotional-looking posts as A; here A needs a proof token."])
    text = "\n".join(L).rstrip() + "\n"
    rec = {"card": {**card, "roll": [{**e, "platforms": sorted(e["platforms"]), "variants": sorted(e["variants"])} for e in roll],
                    "unnamed": dict(unnamed), "safety": {k: v for k, v in card["safety"].items()}}, "research": res and {k: res[k] for k, _ in RS.KEYS}, "num": d["num"], "rtype": d["rtype"], "cat_conf": cat_conf, "prior": [(code, *v) for code, v in prior.items()],
           "evidence": [(e["shortcode"], (e["d"] or "")[:10], e["brand_handle"], e["brand_name"] or "", e["brand_kind"] or "unknown",
                         e["kind"], e["evidence_text"]) for e in g["evidence"]],
           "yt_last": [(x["id"], x["date"], x["title"], x["type"], x.get("brand", ""), x["format"], x["stats"].get("viewCount"))
                       for x in a["last"]] if ys else [],
           "yt_older": [(x["id"], x["date"], x["title"], x["proof"][0][0]) for x in a["older"]] if ys else [],
           "name": name, "team": d["team"], "summary": " ".join(S),
           "i": d["i"], "front": front, "brands": brands, "collab": collab, "yt_mentions": ytc, "managers": manager,
           "flags": flags, "hashtags": hashtags.most_common(8), "topics": topics, "snapshot_date": snapdate, "ysum": ys,
           "city_bio": city_bio, "research_counts": research_counts, "handle": d["handle"], "assessed": assessed,
           "scan": [(s["p"]["shortcode"], (s["p"]["d"] or "")[:10], s["url"], s["t"], s["brand"], s["proof"], s["prior"],
                     s["p"]["caption"] or "") for s in scan]}
    return text, front, contacts, links, rec


def redact(cx, text, d, allowed):
    """Remove roster-internal data. An email stays only if a public source we hold shows it."""
    removed = set()

    def email(m_):
        e = m_.group(0).lower().rstrip(".")
        if e in cx.exec_emails or (e in cx.internal and e not in allowed):
            removed.add(e)
            return "[email removed: not found in a public source]"
        return m_.group(0)

    text = FD.EMAIL.sub(email, text)
    loc = d["row"]["Location"].strip()
    if re.search(r"\d", loc):
        text = text.replace(loc, "[address fragment removed]")
    for v in cx.vendors:
        text = text.replace(v, "[vendor code removed]")
    for p in cx.phones:
        text = re.sub(r"(?<!\d)(?:\+?91[\s\-]?)?" + p[:5] + r"[\s\-]?" + p[5:] + r"(?!\d)", "[phone removed]", text)
    text = re.sub(r"(?i)(?<![\w/=.\-])(?:\+91[\s\-]?[6-9]\d{4}[\s\-]?\d{5}|(?:whats ?app|call|contact|mob(?:ile)?|ph(?:one)?)\W{0,6}[6-9]\d{4}[\s\-]?\d{5})(?!\d)",
                  "[phone removed]", text)
    text = re.sub(r"wa\.me/\d{10,13}", "wa.me/[phone removed]", text)
    return text, removed


def main():
    cx = Ctx()
    os.makedirs(OUT, exist_ok=True)
    for f in glob.glob(os.path.join(glob.escape(OUT), "creator-*.md")):
        os.remove(f)
    index, redactions, records = [], [], []
    order = sorted(cx.primary, key=cx.num.get) if CF.NX else range(1, len(cx.roster) + 1)
    for i in order:
        d = gather(cx, i)
        text, front, contacts, links, kg = build(cx, d)
        h = d["handle"]
        up = BE.jload("videos", f"{d['yt']['ch']['id']}.json") if d["ysum"] else None
        rec = {"channel": d["yt"]["ch"]} if d["ysum"] else None
        allowed = set(FD.EMAIL.findall(FD.public_blob(d["row"], cx.ig, rec, up, d["links"])))
        text, removed = redact(cx, text, d, allowed)
        redactions += [(i, d["name"], len(removed))] if removed else []
        slug = re.sub(r"[^a-z0-9]+", "-", d["name"].lower()).strip("-") or "creator"
        fn = f"creator-{d['num'].lower()}-{slug}.md"
        open(os.path.join(OUT, fn), "w", encoding="utf-8").write(text)
        records.append({**kg, "file": fn, "contacts": [e for e in contacts if e not in removed],
                        "wrapped_yt_2026": WK.record(d["row"].get("Vendor Code")),
                        "wrapped_ig_2026": WK.record_ig(d["row"].get("Vendor Code"))})
        index.append([d["num"], fn, d["name"], d["team"], "@" + h if h else "", front["youtube_url"],
                      front["instagram_followers_live"], front["youtube_subscribers_live"], front["city"], front["state_or_region"],
                      "; ".join(front["categories"]), "; ".join(front["tags"]), "; ".join(front["disclosed_brands"]),
                      front["safety_keyword_flags"], front["youtube_status"]])
    head = ["creator_number", "file", "name", "team", "instagram", "youtube", "ig_followers_live", "yt_subscribers_live", "city",
            "state_or_region", "categories", "tags", "disclosed_brands", "safety_keyword_flags", "youtube_status"]
    with open(os.path.join(OUT, "index.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(index)
    about = (f"{len(index)} dossiers, built from the batch files received so far." if CF.NX
             else "222 dossiers, one per roster row (row 210 repeats row 131).")
    L = [f"# Opraah {CF.SET_LABEL} Creators - Index", "", f"{about} Updated {TODAY}. "
         "Open a creator's file for facts, sources and confidence.", ""]
    L += md(["no.", "name", "team", "instagram", "IG followers", "YT subscribers", "city", "categories", "file"],
            [(r[0], r[2], r[3], r[4], r[6], r[7], r[8], r[10], r[1]) for r in index])
    open(os.path.join(OUT, "INDEX.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    os.makedirs(os.path.join(ROOT, "web_data"), exist_ok=True)
    json.dump(records, open(os.path.join(ROOT, "web_data", "records.json"), "w", encoding="utf-8"), ensure_ascii=False)
    z = os.path.join(ROOT, "creators_final.zip")
    names = sorted(os.path.basename(f) for f in glob.glob(os.path.join(glob.escape(OUT), "creator-*.md")))
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for n in names:
            zf.write(os.path.join(OUT, n), n)
    inzip = zipfile.ZipFile(z).namelist()
    want = {nx.label(n)[3:].lower() for n in cx.num.values()} if CF.NX else {f"{n:03d}" for n in range(1, 223)}
    have = {re.match(r"creator-(?:nx-)?((?:s-)?\d+)", n).group(1) for n in inzip}
    missing = want - have
    if CF.NX:
        print("source files not matched to the roster:", [os.path.basename(p) for p in cx.unmatched] or "none")
    print("files", len(names), "| zip", len(inzip), "| missing numbers", sorted(missing))
    print("files with removed internal email", len(redactions))
    c = lambda k, bad: sum(r[head.index(k)] not in bad for r in index)
    print("with live IG followers", c("ig_followers_live", ("UNKNOWN",)), "| with YT subs", c("yt_subscribers_live", ("UNKNOWN",)),
          "| with category", c("categories", ("UNKNOWN",)), "| with city", c("city", ("UNKNOWN",)),
          "| with disclosed brands", c("disclosed_brands", ("",)))


if __name__ == "__main__":
    main()
