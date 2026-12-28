"""2026 OP Wrapped: append per-creator summary columns to the user's sheet and write one final CSV per tab.

  python3 -B wrapped_final.py

Inputs (all already collected, nothing is fetched here):
  - the sheet (opraah_data/2026 OP Wrapped.xlsx), every original column kept
  - Instagram reels with views (wrapped_ig_apify.py) + raw Apify items (song, tags, co-authors) + current profiles (wrapped_profiles.py)
  - YouTube uploads since 1 Jan 2026 (wrapped_yt.py) + channel start date and subscribers (youtube_channels_meta.json)
  - disclosed brand deals: knowledge-base rows typed A (Exclusive roster) + reels with Instagram's paid-partnership label or an
    #ad-type hashtag + YouTube 2026 uploads the A/B/C rules type A (yt_classify). Undisclosed mentions are NOT counted.
  - web highlights: sourced achievements from creator_research (Exclusive web research), Verified or Likely only
Output: opraah_data/wrapped_2026/2026_OP_Wrapped_FINAL_<tab>.csv
"""
import csv, glob, json, os, re
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone

import wrapped_yt as W
import yt_classify as YC

DOWN = os.path.expanduser("~/Downloads")
OUT = os.path.join(DOWN, "opraah_data", "wrapped_2026")
IST = timezone(timedelta(hours=5, minutes=30))
TODAY = date(2026, 12, 11)
DISC = {"#ad", "#ads", "#advertisement", "#sponsored", "#collab", "#collaboration", "#paidpartnership", "#paidcollab", "#partnership"}
SHORT = re.compile(r"(?:^|\.)(?:bit\.ly|amzn\.to|amzn\.in|linktr\.ee|wa\.me|t\.me|tinyurl\.com|cutt\.ly|rb\.gy|shorturl\.at|goo\.gl|"
                   r"youtu\.be|youtube\.com|instagram\.com|bio\.link|beacons\.ai|linkin\.bio|taplink\.cc|discord\.gg|discord\.com|"
                   r"whatsapp\.com|telegram\.me|play\.google\.com|apps\.apple\.com|forms\.gle|docs\.google\.com|g\.co|fb\.watch)$", re.I)


NOT_A_BRAND = re.compile(r"(?i)unknown|not named|no single|^none$|^n/?a$|^-$")
TRACKERS = re.compile(r"(?i)(?:^|\.)(?:adjust|onelink|app\.link|branch|hosturl|clnk|linkmo|appsflyer|af|smart\.link|bnc|urlgeni|wl|lnk|go|click|track|ref|"
                      r"rzp|razorpay|cosmofeed|topmate|graphy|exlyapp|instamojo|imojo|pages|gumroad|kit|substack|patreon|spotify|apple|google)\.")


def _known():
    names = [r["brand"] for r in csvrows(os.path.join(DOWN, "opraah_knowledge_base", "brands_master.csv"))]
    aliases = []
    for ln in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "brand_aliases.txt"), encoding="utf-8"):
        if ln.strip() and not ln.startswith("#") and "|" in ln:
            c, rx = ln.rstrip("\n").split("|", 1)
            aliases.append((c, re.compile(rx, re.I)))
    keys = {re.sub(r"[^a-z0-9]", "", b.lower()): b for b in names if len(re.sub(r"[^a-z0-9]", "", b.lower())) >= 4}
    return keys, aliases


def canon(name, K):
    """Same brand under one name: '@cerave.india' and 'CeraVe' -> 'CeraVe'. Unknowns -> ''."""
    keys, aliases = K
    raw = (name or "").strip()
    if not raw or NOT_A_BRAND.search(raw):
        return ""
    s = raw.lstrip("@")
    for c, rx in aliases:
        if rx.match(s):
            return c
    k = re.sub(r"[^a-z0-9]", "", s.lower())
    if k in keys:
        return keys[k]
    base = re.sub(r"(?:official|india|ind|in|global|world|store|shop|app|hq)+$", "", k)
    if base in keys:
        return keys[base]
    best = max((kk for kk in keys if len(kk) >= 5 and k.startswith(kk)), key=len, default="")
    if best:
        return keys[best]
    return raw if raw.startswith("@") else raw


def csvrows(p):
    with open(p, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def n(v):
    try:
        return int(float(v))
    except (TypeError, ValueError):
        return 0


def fmt(v):
    v = int(v)
    for div, s in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if v >= div:
            return f"{v / div:.1f}".rstrip("0").rstrip(".") + s
    return str(v)


def month(d):
    return d[:7] if d else ""


def handle_of(url):
    m = re.search(r"instagram\.com/([A-Za-z0-9._]+)", url or "")
    return m.group(1).lower().rstrip(".") if m else ""


def serial_date(v):
    try:
        x = float(v)
    except (TypeError, ValueError):
        return v
    return (date(1899, 12, 30) + timedelta(days=int(x))).isoformat() if 20000 < x < 80000 else v


# ---------------- load everything once
def load():
    S = {}
    S["sheet"] = W.read_xlsx(W.SHEET)
    S["known"] = _known()
    S["profiles"] = json.load(open(os.path.join(OUT, "instagram_profiles.json")))
    S["chmeta"] = json.load(open(os.path.join(OUT, "youtube_channels_meta.json")))
    # Instagram reels (views + fields) and raw Apify items (song, co-authors, tags)
    raw = {}
    for p in glob.glob(os.path.join(OUT, "apify_reel_scraper", "*.json")):
        for it in json.load(open(p, encoding="utf-8"))["items"]:
            if isinstance(it, dict) and it.get("shortCode"):
                raw[it["shortCode"]] = it
    S["raw"] = raw
    reels = defaultdict(list)
    for r in csvrows(os.path.join(OUT, "instagram_reels_views_since_2026-01-01.csv")):
        if r["status"] == "ok":
            for vc in r["vendor_code"].split(" / "):
                reels[vc.strip()].append(r)
    S["reels"] = reels
    # YouTube channels per (tab, vendor) and uploads per channel
    S["ytsum"] = defaultdict(list)
    for r in csvrows(os.path.join(OUT, "youtube_summary_since_2026-01-01.csv")):
        if r.get("channel_id"):
            S["ytsum"][(r["sheet_tab"], r["vendor_code"])].append(r)
    S["ytv"] = defaultdict(list)
    seen_v = set()                          # a channel shared by two creators lists every video once per creator: count each video once
    for r in csvrows(os.path.join(OUT, "youtube_videos_since_2026-01-01.csv")):
        key = (r["channel_id"], r["video_id"])
        if key in seen_v:
            continue
        seen_v.add(key)
        S["ytv"][r["channel_id"]].append(r)
    S["ytraw"] = {}
    for p in glob.glob(os.path.join(OUT, "youtube", "channels", "*.json")):
        d = json.load(open(p, encoding="utf-8"))
        S["ytraw"][d["channel_id"]] = {v["id"]: v for v in d["videos"]}
    # Exclusive roster row per vendor code -> knowledge-base brand rows and web research
    roster = csvrows(os.path.join(DOWN, "opraah_data", "exclusive-roster-2026-11-16.csv"))
    S["exrow"] = {}
    for i, r in enumerate(roster, 1):
        S["exrow"].setdefault(r["Vendor Code"].strip(), i)
    recs = json.load(open(os.path.join(DOWN, "exclusive_knowledge_graph", "web_data", "records.json"), encoding="utf-8"))
    S["kbrands"] = {r["i"]: [b for b in (r.get("brands") or []) if b[3] == "A" and b[0] >= "2026-01-01"] for r in recs}
    S["research"] = {}
    for p in glob.glob(os.path.join(DOWN, "creator_research", "exclusive", "results", "*.json")):
        try:
            d = json.load(open(p, encoding="utf-8"))
            S["research"][int(os.path.basename(p)[:3])] = d
        except (ValueError, json.JSONDecodeError):
            pass
    # Reviewed Codex + Claude 2026 highlights, with duplicate events removed.
    _highlights = os.path.join(DOWN, "insta_scraper", "outputs", "web_highlights_2026",
                               "final_consolidated", "final_highlights_2026_consolidated.json")
    with open(_highlights, encoding="utf-8") as f:
        S["wrapped_web2026"] = json.load(f)
    return S


# ---------------- brand deals (disclosed only)
def code_of(url):
    m = re.search(r"instagram\.com/(?:reel|p|tv)/([A-Za-z0-9_-]+)", url or "")
    return m.group(1) if m else None


def vid_of(url):
    m = re.search(r"(?:v=|youtu\.be/|shorts/)([\w-]{11})", url or "")
    return m.group(1) if m else None


def ig_brand(it, own, K):
    """Brand on a disclosed reel: the first co-author / tagged / @mentioned account that is a known brand;
    otherwise the first such account that is not the creator (shown as @handle)."""
    own = {h.lower() for h in own}
    cands = [(u.get("username") or "").lower() for key in ("coauthorProducers", "taggedUsers") for u in it.get(key) or []]
    cands += [m.lower() for m in it.get("mentions") or []]
    cands = [c for c in dict.fromkeys(cands) if c and c not in own]
    for c in cands:
        name = canon("@" + c, K)
        if name and not name.startswith("@"):
            return name
    return "@" + cands[0] if cands else ""


def yt_brand(v, own_tokens):
    text = v["snippet"]["title"] + "\n" + v["snippet"].get("description", "")
    m = re.search(r"(?:sponsored by|in (?:paid )?partnership with|thanks to|powered by)\s+@?([A-Z][\w&.+\-]*(?:\s+[A-Z][\w&.+\-]*){0,2})", text)
    if m:
        return m.group(1).strip(" .")
    for u in YC.URL.findall(v["snippet"].get("description", "")):
        h = YC.host(u)
        if not h or SHORT.search(h) or YC.SOCIAL.search(h) or TRACKERS.search(h):
            continue
        parts = h.split(".")
        label = parts[0] if h.endswith(("onelink.me",)) else (parts[-3] if len(parts) >= 3 and parts[-2] in ("co", "com", "net", "org") else parts[-2] if len(parts) >= 2 else h)
        if len(label) < 3 or any(t in label for t in own_tokens):
            continue                       # the creator's own site / course is not a brand deal
        return label.capitalize()
    return ""


def deals_for(S, vc, own_handles, ig_reels, yt_channels, own_tokens):
    views_ig = {r["shortcode"]: n(r["views"]) for r in ig_reels}
    views_yt = {r["video_id"]: n(r["views"]) for ch in yt_channels for r in S["ytv"][ch]}
    out, seen = [], set()
    # 1. knowledge base A rows (Exclusive roster)
    row = S["exrow"].get(vc)
    for d, plat, brand, _, basis, url in S["kbrands"].get(row, []):
        key = code_of(url) or vid_of(url) or url
        v = views_ig.get(key) if plat == "Instagram" else views_yt.get(key)
        out.append({"date": d, "platform": plat, "brand": brand, "url": url, "views": v, "basis": "knowledge base: " + basis[:60]})
        seen.add(key)
    # 2. Instagram reels with the paid-partnership label or an #ad-type hashtag
    for r in ig_reels:
        c = r["shortcode"]
        tags = {t.lower() for t in r["hashtags"].split()}
        if c in seen or not (r["paid_partnership_label"] == "Yes" or DISC & tags):
            continue
        b = ig_brand(S["raw"].get(c, {}), own_handles, S["known"])
        out.append({"date": r["posted_date_ist"], "platform": "Instagram", "brand": b or "brand not named", "url": r["reel_url"],
                    "views": n(r["views"]), "basis": "paid-partnership label" if r["paid_partnership_label"] == "Yes" else "hashtag " + " ".join(sorted(DISC & tags))})
        seen.add(c)
    # 3. YouTube 2026 uploads typed A by the A/B/C rules
    for ch in yt_channels:
        raw = S["ytraw"].get(ch, {})
        ups = [{"title": v["snippet"]["title"], "description": v["snippet"].get("description", "")} for v in raw.values()]
        standing = YC.standing_lines(ups)
        for r in S["ytv"][ch]:
            v = raw.get(r["video_id"])
            if not v or r["video_id"] in seen:
                continue
            res = YC.classify({"title": v["snippet"]["title"], "description": v["snippet"].get("description", "")}, False, [], standing)
            if res["type"] != "A" or res["standing_only"]:
                continue
            out.append({"date": r["published_ist"][:10], "platform": "YouTube", "brand": yt_brand(v, own_tokens) or "brand not named",
                        "url": r["url"], "views": n(r["views"]), "basis": res["proof"][0][0]})
            seen.add(r["video_id"])
    for d in out:
        d["brand"] = canon(d["brand"], S["known"]) or "brand not named"
    return sorted(out, key=lambda d: d["date"])


# ---------------- per creator
def summarise(S, tab, row):
    vc = (row.get("Vendor code") or "").strip()
    h = handle_of(row.get("Instagram"))
    reels = S["reels"].get(vc, []) if tab == "Instagram" else []
    if reels and not h:
        h = reels[0]["instagram_handle"].lower()
    prof = S["profiles"].get(h, {}) if h else {}
    chans = [] if tab == "Instagram" else [r["channel_id"] for r in S["ytsum"].get((tab, vc), [])]   # Instagram tab: Instagram only
    o = {}
    # Instagram
    o["ig_handle"] = "@" + h if h else ""
    o["ig_followers_now"] = prof.get("followersCount", "") if prof else (n(row.get("IG followers")) or "")
    o["ig_followers_source"] = "Instagram profile 11 Dec 2026 (Apify)" if prof else ("sheet" if row.get("IG followers") else "")
    o["ig_total_posts"] = prof.get("postsCount", "") if prof else ""
    o["ig_verified"] = ("Yes" if prof.get("verified") else "No") if prof else ""
    o["ig_years_on_platform"] = "not public (join date needs an Instagram login / paid Apify)" if h else ""
    ig_month = Counter()
    for r in reels:
        ig_month[month(r["posted_date_ist"])] += n(r["views"])
    o["ig_reels_2026_with_views"] = len(reels) if tab == "Instagram" else ""
    o["ig_views_2026"] = sum(n(r["views"]) for r in reels) if reels else ""
    if ig_month:
        m, v = ig_month.most_common(1)[0]
        o["ig_best_month"], o["ig_best_month_views"] = m, v
    top = max(reels, key=lambda r: n(r["views"])) if reels else None
    if top:
        mi = (S["raw"].get(top["shortcode"]) or {}).get("musicInfo") or {}
        song = "original audio" if mi.get("uses_original_audio") else " - ".join(x for x in (mi.get("song_name"), mi.get("artist_name")) if x)
        o.update(ig_top_reel=top["reel_url"], ig_top_reel_views=n(top["views"]), ig_top_reel_date=top["posted_date_ist"],
                 ig_top_reel_song=song or "not given")
    # YouTube
    yt_month, ytvids = Counter(), []
    for ch in chans:
        meta = S["chmeta"].get(ch, {})
        ytvids += S["ytv"][ch]
    for r in ytvids:
        yt_month[month(r["published_ist"])] += n(r["views"])
    metas = [S["chmeta"].get(ch, {}) for ch in chans]
    o["yt_channel"] = "; ".join(m.get("title", "") for m in metas)
    o["yt_subscribers_now"] = sum(n(m.get("subscribers")) for m in metas) if metas else ""
    starts = [m.get("publishedAt", "")[:10] for m in metas if m.get("publishedAt")]
    o["yt_channel_started"] = min(starts) if starts else ""
    if starts:
        d0 = date.fromisoformat(min(starts))
        o["yt_years_on_platform"] = round((TODAY - d0).days / 365.25, 1)
    o["yt_uploads_2026"] = len(ytvids) if chans else ""
    o["yt_shorts_2026"] = sum(r["type"] == "Short" for r in ytvids) if chans else ""
    o["yt_views_2026"] = sum(n(r["views"]) for r in ytvids) if chans else ""
    if yt_month:
        m, v = yt_month.most_common(1)[0]
        o["yt_best_month"], o["yt_best_month_views"] = m, v
    if ytvids:
        t = max(ytvids, key=lambda r: n(r["views"]))
        o.update(yt_top_video=t["url"], yt_top_video_title=t["title"], yt_top_video_type=t["type"], yt_top_video_views=n(t["views"]),
                 yt_top_video_date=t["published_ist"][:10], yt_top_video_song="not available (YouTube API gives no music data)")
    # combined
    allm = ig_month + yt_month
    o["total_views_2026"] = (n(o.get("ig_views_2026")) + n(o.get("yt_views_2026"))) if (reels or chans) else ""
    if allm:
        m, v = allm.most_common(1)[0]
        o["best_month_2026"], o["best_month_2026_views"] = m, v
    # brands (disclosed only)
    own = {h} | {re.sub(r"[^a-z0-9._]", "", (row.get("Creator name") or "").lower())}
    tokens = {t for t in re.split(r"[^a-z0-9]+", " ".join([h, row.get("Creator name") or "", o.get("yt_channel", "")]).lower()) if len(t) >= 4}
    deals = deals_for(S, vc, own, reels, chans, tokens)
    deals = [d for d in deals if d["platform"] == tab]          # each tab counts only its own platform
    named = [d for d in deals if d["brand"] != "brand not named"]
    o["disclosed_brand_posts_2026"] = len(deals)
    cnt = Counter(d["brand"] for d in named)
    vsum = Counter()
    for d in named:
        vsum[d["brand"]] += d["views"] or 0
    o["disclosed_brands_2026"] = "; ".join(f"{b} ({c})" for b, c in sorted(cnt.items(), key=lambda x: (-x[1], -vsum[x[0]], x[0])))
    if cnt:
        fav = max(cnt, key=lambda b: (cnt[b], vsum[b]))
        tie = [b for b in cnt if cnt[b] == cnt[fav]]
        o["fav_brand"] = fav
        o["fav_brand_posts"] = cnt[fav]
        o["fav_brand_views"] = vsum[fav] or ""
        o["fav_brand_rule"] = "most disclosed posts" + (f"; tie with {len(tie) - 1} other brand(s) broken by views" if len(tie) > 1 else "")
    per_m = defaultdict(list)
    for d in named:
        per_m[month(d["date"])].append(d)
    bm = []
    for m in sorted(per_m):
        ds = per_m[m]
        best = max(ds, key=lambda d: d["views"] or -1)
        others = len({d["brand"] for d in ds}) - 1
        bm.append(f"{m}: {best['brand']} ({fmt(best['views']) + ' views' if best['views'] else 'views n/a'}"
                  f"{', beat ' + str(others) + ' other brand(s)' if others else ''}) {best['url']}")
    o["best_brand_by_month"] = " | ".join(bm)
    for i, mn in enumerate(MONTHS, 1):                       # one column per month, Jan-Dec 2026
        ds = per_m.get(f"2026-{i:02d}", [])
        if not ds:
            o[f"best_brand_{mn}_2026"] = "no disclosed brand post"
            continue
        best = max(ds, key=lambda d: d["views"] or -1)
        others = len({d["brand"] for d in ds}) - 1
        o[f"best_brand_{mn}_2026"] = (f"{best['brand']} ({fmt(best['views']) + ' views' if best['views'] else 'views n/a'}"
                                       f"{'; ' + str(len({d['brand'] for d in ds})) + ' brands that month' if others else ''})")
    o["disclosed_brand_posts_detail"] = " | ".join(f"{d['date']} {d['platform']} {d['brand']} {fmt(d['views']) + ' views' if d['views'] else 'views n/a'} [{d['basis']}] {d['url']}" for d in deals)
    # highlights: derived
    hl = []
    subs = n(o.get("yt_subscribers_now"))
    for lim, label in ((100_000_000, "100M+ subscribers (Red Diamond level)"), (50_000_000, "50M+ subscribers (Ruby level)"),
                       (10_000_000, "10M+ subscribers (Diamond Play Button level)"), (1_000_000, "1M+ subscribers (Gold Play Button level)"),
                       (100_000, "100K+ subscribers (Silver Play Button level)")):
        if subs >= lim:
            hl.append(f"YouTube {label}: {fmt(subs)} now")
            break
    fol = n(o.get("ig_followers_now")) if tab == "Instagram" else 0
    if fol >= 100_000:
        hl.append(f"{fmt(fol)} Instagram followers")
    if o.get("total_views_2026"):
        hl.append(f"{fmt(o['total_views_2026'])} views in 2026")
    viral = sum(n(r["views"]) >= 10_000_000 for r in reels) + sum(n(r["views"]) >= 10_000_000 for r in ytvids)
    if viral:
        hl.append(f"{viral} post(s) over 10M views in 2026")
    tops = [(n(o.get("ig_top_reel_views")), "reel", o.get("ig_top_reel")), (n(o.get("yt_top_video_views")), "YouTube " + str(o.get("yt_top_video_type", "video")).lower(), o.get("yt_top_video"))]
    tv = max(tops, key=lambda x: x[0])
    if tv[0]:
        hl.append(f"Biggest 2026 {tv[1]}: {fmt(tv[0])} views")
    if o.get("best_month_2026"):
        hl.append(f"Best month {datetime.strptime(o['best_month_2026'], '%Y-%m').strftime('%b %Y')} ({fmt(o['best_month_2026_views'])} views)")
    if o.get("yt_years_on_platform"):
        hl.append(f"{o['yt_years_on_platform']} years on YouTube")
    if named:
        hl.append(f"{len(named)} disclosed brand post(s) with {len(cnt)} brand(s)")
    o["highlights"] = "; ".join(hl)
    # Dated 2026 web highlights, verified against creator, official, or news sources.
    web = [a for a in S["wrapped_web2026"].get(vc, [])
           if a.get("date", "").startswith("2026-") and a.get("confidence") in ("Verified", "Likely")]
    web = sorted(web, key=lambda a: a.get("date") or "", reverse=True)[:5]
    o["web_highlights"] = " | ".join(f"{a.get('date') or '-'}: {a['detail']} ({a['confidence']})" for a in web)
    o["web_highlight_sources"] = " | ".join(a.get("url", "") for a in web)
    return o


MONTHS = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
COLS = ["ig_handle", "ig_followers_now", "ig_followers_source", "ig_total_posts", "ig_verified", "ig_years_on_platform",
        "ig_reels_2026_with_views", "ig_views_2026", "ig_best_month", "ig_best_month_views", "ig_top_reel", "ig_top_reel_views",
        "ig_top_reel_date", "ig_top_reel_song",
        "yt_channel", "yt_subscribers_now", "yt_channel_started", "yt_years_on_platform", "yt_uploads_2026", "yt_shorts_2026",
        "yt_views_2026", "yt_best_month", "yt_best_month_views", "yt_top_video", "yt_top_video_title", "yt_top_video_type",
        "yt_top_video_views", "yt_top_video_date", "yt_top_video_song",
        "total_views_2026", "best_month_2026", "best_month_2026_views",
        "disclosed_brand_posts_2026", "disclosed_brands_2026", "fav_brand", "fav_brand_posts", "fav_brand_views", "fav_brand_rule",
        *[f"best_brand_{m}_2026" for m in MONTHS], "best_brand_by_month", "highlights", "web_highlights", "web_highlight_sources", "disclosed_brand_posts_detail"]

SHEET_NOTE = "From the 2026 OP Wrapped sheet, unchanged"
GUIDE = [
    # (column, files, meaning, source)
    ("Creator name", "both", "Creator's name as written in the sheet.", SHEET_NOTE),
    ("Vendor code", "both", "Opraah's internal creator code; used to join this file with other data.", SHEET_NOTE),
    ("Vertical", "both", "Opraah team / vertical the creator belongs to.", SHEET_NOTE),
    ("POC", "both", "Opraah person of contact for the creator (internal).", SHEET_NOTE),
    ("Roster joined", "both", "Date the creator joined the roster (day/month/year).", SHEET_NOTE),
    ("Instagram", "both", "Instagram profile link from the sheet.", SHEET_NOTE),
    ("IG followers", "both", "Instagram followers as recorded in the sheet (older number; see ig_followers_now for today's).", SHEET_NOTE),
    ("YouTube", "YouTube", "YouTube channel link from the sheet.", SHEET_NOTE),
    ("YT subscribers", "YouTube", "YouTube subscribers as recorded in the sheet (older number; see yt_subscribers_now for today's).", SHEET_NOTE),
    ("2026 campaigns", "both", "Left as in the sheet (blank in the supplied file).", SHEET_NOTE),
    ("Unique brands", "both", "Left as in the sheet (blank in the supplied file).", SHEET_NOTE),
    ("Key highlight", "both", "Left as in the sheet (blank in the supplied file); see the highlights columns.", SHEET_NOTE),
    ("Portrait link", "both", "Left as in the sheet.", SHEET_NOTE),
    ("QA notes", "both", "Quality notes from the sheet.", SHEET_NOTE),
    ("Wrapped niche", "both", "Niche used for the Wrapped design.", SHEET_NOTE),
    ("Wrapped personality", "both", "Personality label used for the Wrapped design.", SHEET_NOTE),
    ("Niche basis", "both", "How the niche was chosen (roster category or a proxy to confirm).", SHEET_NOTE),
    ("Earliest agreement date", "both", "Earliest creator agreement found (shown as YYYY-MM-DD; the sheet had an Excel date number).", SHEET_NOTE),
    ("Agreement year", "both", "Year of that agreement.", SHEET_NOTE),
    ("Agreement match status", "both", "How sure the sheet is that the agreement belongs to this creator.", SHEET_NOTE),
    ("Agreement source / name", "both", "Where the agreement was found.", SHEET_NOTE),
    ("ig_handle", "Instagram", "Instagram username used for all Instagram numbers.", "Sheet link, or the team's reel list when the sheet has no link"),
    ("ig_followers_now", "Instagram", "Instagram followers today.", "Instagram profile via Apify, 11 Dec 2026 (sheet number if no profile)"),
    ("ig_followers_source", "Instagram", "Where ig_followers_now came from.", "-"),
    ("ig_total_posts", "Instagram", "Total posts on the account (all years, all types).", "Instagram profile via Apify, 11 Dec 2026"),
    ("ig_verified", "Instagram", "Blue tick: Yes / No.", "Instagram profile via Apify"),
    ("ig_years_on_platform", "Instagram", "Not available: Instagram shows the join date only to logged-in users / paid Apify.", "-"),
    ("ig_reels_2026_with_views", "Instagram", "Number of the creator's 2026 reels (team's final reel list, main reels only) that returned a view count.", "Apify reel scraper, 11 Dec 2026"),
    ("ig_views_2026", "Instagram", "Sum of views (Instagram plays) of those reels, as of 11 Dec 2026. Collab reels count for each creator.", "Apify reel scraper"),
    ("ig_best_month", "Instagram", "Month (YYYY-MM) whose reels got the most views in total.", "Calculated from reel views by posting month (IST)"),
    ("ig_best_month_views", "Instagram", "Total views of reels posted in that best month.", "Calculated"),
    ("ig_top_reel", "Instagram", "Link to the creator's most-viewed 2026 reel.", "Apify reel scraper"),
    ("ig_top_reel_views", "Instagram", "Views of that reel.", "Apify reel scraper"),
    ("ig_top_reel_date", "Instagram", "Date that reel was posted (IST).", "Team's reel list"),
    ("ig_top_reel_song", "Instagram", "Song used in that reel ('song - artist'), or 'original audio'.", "Instagram music info via Apify"),
    ("yt_channel", "YouTube", "YouTube channel name(s) used for all YouTube numbers.", "Sheet link, official YouTube API"),
    ("yt_subscribers_now", "YouTube", "YouTube subscribers today (YouTube rounds big numbers).", "Official YouTube API, 11 Dec 2026"),
    ("yt_channel_started", "YouTube", "Date the channel was created (YYYY-MM-DD).", "Official YouTube API"),
    ("yt_years_on_platform", "YouTube", "Years since the channel was created, to 11 Dec 2026.", "Calculated"),
    ("yt_uploads_2026", "YouTube", "Uploads since 1 Jan 2026 (Shorts + videos + past live streams).", "Official YouTube API"),
    ("yt_shorts_2026", "YouTube", "How many of those uploads are Shorts (in the channel's own Shorts list).", "Official YouTube API"),
    ("yt_views_2026", "YouTube", "Sum of views of all 2026 uploads, as of 11 Dec 2026.", "Official YouTube API"),
    ("yt_best_month", "YouTube", "Month (YYYY-MM) whose uploads got the most views in total.", "Calculated from upload views by publish month (IST)"),
    ("yt_best_month_views", "YouTube", "Total views of uploads published in that best month.", "Calculated"),
    ("yt_top_video", "YouTube", "Link to the most-viewed 2026 upload.", "Official YouTube API"),
    ("yt_top_video_title", "YouTube", "Title of that upload.", "Official YouTube API"),
    ("yt_top_video_type", "YouTube", "Short, Video or Live.", "Official YouTube API"),
    ("yt_top_video_views", "YouTube", "Views of that upload.", "Official YouTube API"),
    ("yt_top_video_date", "YouTube", "Date it was published (IST).", "Official YouTube API"),
    ("yt_top_video_song", "YouTube", "Not available: the YouTube API gives no music information.", "-"),
    ("total_views_2026", "both", "Total 2026 views on this file's platform (Instagram file: reels; YouTube file: all uploads).", "Same as ig_views_2026 / yt_views_2026"),
    ("best_month_2026", "both", "Best month of 2026 by views on this file's platform.", "Calculated"),
    ("best_month_2026_views", "both", "Views in that best month.", "Calculated"),
    ("disclosed_brand_posts_2026", "both", "Number of 2026 posts that are DISCLOSED brand deals: Instagram paid-partnership label, #ad / #sponsored / #collab-type hashtag, sponsor statement, discount code or disclosed affiliate link. Posts that only tag or mention a brand are NOT counted.", "Apify reel data, official YouTube API, Opraah knowledge base (type A)"),
    ("disclosed_brands_2026", "both", "Each brand with its number of disclosed posts, most first. The same brand under different names is merged (e.g. @cerave.india = CeraVe). '@handle' = brand account not yet in the knowledge base.", "Calculated"),
    ("fav_brand", "both", "Brand with the most disclosed posts in 2026; if two brands tie, the one whose posts got more views.", "Calculated"),
    ("fav_brand_posts", "both", "Number of disclosed posts for the fav brand.", "Calculated"),
    ("fav_brand_views", "both", "Total views of those posts (blank when the posts have no view count, e.g. photo posts).", "Calculated"),
    ("fav_brand_rule", "both", "How the fav brand was chosen (and whether a tie was broken by views).", "-"),
    *[(f"best_brand_{m}_2026", "both", f"Best brand of {m.capitalize()} 2026: the brand whose disclosed post posted that month got the most views, "
       "with those views and how many brands the creator did that month. 'no disclosed brand post' = no disclosed deal that month; "
       "'views n/a' = the post has no view count.", "Calculated") for m in ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]],
    ("best_brand_by_month", "both", "Same as the 12 month columns in one cell, with the link to each winning post.", "Calculated"),
    ("highlights", "both", "Facts worked out from the data: subscriber tier (Silver / Gold / Diamond Play Button level by current subscribers), followers, 2026 views, posts over 10M views, biggest post, best month, years on YouTube, disclosed brand posts. Milestone DATES are not known.", "Calculated"),
    ("web_highlights", "both", "Up to 5 sourced events that happened in 2026, newest first, each with date and confidence. Empty means no event verified in this research pass; research coverage is incomplete.", "Opraah creator web research"),
    ("web_highlight_sources", "both", "Links for web_highlights, in the same order.", "-"),
    ("disclosed_brand_posts_detail", "both", "Every disclosed brand post: date, platform, brand, views, why it counts as disclosed [in brackets], link. Use it to check any brand result.", "-"),
]


def write_guide(columns_by_tab):
    p = os.path.join(OUT, "2026_OP_Wrapped_FINAL_column_guide.csv")
    with open(p, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["column", "in file", "what it means", "source"])
        for col, files, meaning, src in GUIDE:
            where = [t for t in ("Instagram", "YouTube") if col in columns_by_tab[t]]
            if where:
                w.writerow([col, " + ".join(where), meaning, src])
    missing = [c for t in columns_by_tab for c in columns_by_tab[t] if c not in {g[0] for g in GUIDE}]
    print("column guide:", p, "| columns without a description:", sorted(set(missing)) or "none")


def main():
    S = load()
    cols_by_tab = {}
    for tab in ("Instagram", "YouTube"):
        rows = S["sheet"][tab]
        orig = list(rows[0].keys())
        out = []
        for r in rows:
            base = {k: r.get(k) for k in orig}
            for k in ("IG followers", "YT subscribers"):
                if isinstance(base.get(k), str) and re.fullmatch(r"\d+(?:\.0)?", base[k]):
                    base[k] = int(float(base[k]))
            base["Earliest agreement date"] = serial_date(base.get("Earliest agreement date"))
            out.append({**base, **summarise(S, tab, r)})
        cols = [c for c in COLS if not c.startswith("yt_" if tab == "Instagram" else "ig_")]
        p = os.path.join(OUT, f"2026_OP_Wrapped_FINAL_{tab}.csv")
        with open(p + ".tmp", "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=orig + cols, extrasaction="ignore")
            w.writeheader()
            w.writerows(out)
        os.replace(p + ".tmp", p)
        cols_by_tab[tab] = orig + cols
        filled = {c: sum(1 for x in out if x.get(c) not in (None, "", 0)) for c in COLS}
        print(f"{tab}: {len(out)} creators -> {p}")
        print("  filled:", {c: v for c, v in filled.items() if c in ("ig_followers_now", "ig_views_2026", "ig_top_reel_song", "yt_views_2026",
                                                                    "yt_years_on_platform", "total_views_2026", "best_month_2026",
                                                                    "disclosed_brand_posts_2026", "fav_brand", "best_brand_by_month",
                                                                    "highlights", "web_highlights")})

    write_guide(cols_by_tab)


if __name__ == "__main__":
    main()
