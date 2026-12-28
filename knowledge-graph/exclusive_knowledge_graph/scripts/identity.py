"""Does the roster YouTube channel belong to the roster creator? Cross-link first, then name."""
import json, os, re, sqlite3, csv

import config as CF
ROOT = CF.ROOT
ROSTER = CF.ROSTER
DB = os.path.expanduser("~/Downloads/opraah_data/insta_scraper/data/opraah.db")
norm = lambda s: re.sub(r"[^a-z0-9]", "", (s or "").lower())
GENERIC = {"singh", "sharma", "kumar", "gaming", "official", "vlogs", "creator", "kaur", "jain", "gupta", "verma",
           "shah", "khan", "patel", "yadav", "tech", "live"}


def ig_handle(url):
    m = re.search(r"instagram\.com/([^/?#\s]+)", url or "", re.I)
    return m.group(1).lower() if m else ""


def ig_snapshot(handle):
    db = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    r = db.execute("select * from profile_snapshot where lower(username)=? and followers is not null "
                   "order by observed_at desc limit 1", (handle,)).fetchone() if handle else None
    return dict(r) if r else None


def verify(row, channel, uploads):
    sn = channel["snippet"]
    cid, title, h = channel["id"], sn.get("title", ""), sn.get("customUrl", "").lstrip("@")
    ig = ig_handle(row["Instagram"])
    if ig:
        pat = re.compile(r"(?:instagram\.com/|@)" + re.escape(ig) + r"(?![\w.]*\w)", re.I)
        if pat.search(sn.get("description", "")):
            return "VERIFIED", f"channel description names the roster Instagram handle @{ig}"
        for u in uploads[:200]:
            if pat.search(u["description"]):
                return "VERIFIED", (f"own video description names the roster Instagram handle @{ig}: "
                                    f"https://www.youtube.com/watch?v={u['id']}")
        snap = ig_snapshot(ig)
        if snap:
            bio = f"{snap['biography']} {snap['website']} {snap['bio_links_json']}".lower()
            if cid.lower() in bio or (h and re.search(r"youtube\.com/(?:@|c/)?" + re.escape(h.lower()), bio)):
                return "VERIFIED", f"Instagram profile of @{ig} links to this channel (observed {snap['observed_at'][:10]})"
    hay = [norm(title), norm(h)]
    full = norm(row["Creator Name"])
    if full and any(full in x for x in hay):
        return "VERIFIED - NAME MATCH", f"channel name/handle contains roster name '{row['Creator Name']}'"
    if ig and any(x and (norm(ig) in x or (len(x) > 5 and x in norm(ig))) for x in hay):
        return "VERIFIED - NAME MATCH", f"channel name/handle matches roster Instagram handle @{ig}"
    toks = [norm(t) for t in re.split(r"\W+", row["Creator Name"]) if len(t) > 3 and norm(t) not in GENERIC]
    for t in toks:
        if any(t in x for x in hay):
            return "LIKELY - PARTIAL NAME", f"only part of the roster name ('{t}') appears in the channel name/handle"
    desc = norm(sn.get("description", ""))
    if full and len(full) > 5 and full in desc:
        return "VERIFIED - NAME MATCH", f"channel description states roster name '{row['Creator Name']}'"
    if ig and h and len(h) >= 5 and ig.startswith(norm(h.replace("real", "", 1))[:5]):
        return "LIKELY - PARTIAL NAME", f"channel handle @{h} partly matches roster Instagram handle @{ig}"
    return "UNVERIFIED", "no Instagram cross-link and no name match; videos are not attributed"
