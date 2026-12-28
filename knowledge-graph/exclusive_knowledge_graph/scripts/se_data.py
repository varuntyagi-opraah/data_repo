"""Merge, for the Super Exclusive set: supplied Instagram audit rows, scraped captions and official YouTube data."""
import datetime, glob, json, os, re, sys

os.environ["DATASET"] = "superexclusive"
import build_enriched as BE
import final_data as FD
import identity as ID
import yt_classify as YC
from se_youtube import CHANNELS

ROOT = ID.ROOT
SRC = os.path.join(ROOT, "source")
# slug, name, instagram accounts, youtube group
PEOPLE = [
    ("sourav-joshi", "Sourav Joshi", ["souravjoshivlogs"]), ("techno-gamerz", "Ujjwal Chaurasia (Techno Gamerz)", ["ujjwalgamer", "techno_gamerz"]),
    ("mythpat", "Mithilesh Patankar (Mythpat)", ["mythpat"]), ("gamerfleet", "Anshu Bisht (GamerFleet)", ["gamerfleetog"]),
    ("slayy-point", "Slayy Point", ["slayypoint"]), ("gautami-kawale", "Gautami Kawale", ["gautamikawale"]),
    ("abhyudaya-mohan", "Abhyudaya Mohan", ["abhyudaya_mohan"]), ("sahil-joshi", "Sahil Joshi", ["official_sahiljoshi"]),
    ("piyush-joshi", "Piyush Joshi", ["piyushjoshi_gaming"]), ("avantika-bhatt", "Avantika Bhatt", ["avantikabhhatt"]),
    ("urmila-lawekar", "Urmila Lawekar", ["urmilawekar"]), ("mahi-deswal", "Mahi Deswal", ["mahideswall"]),
    ("suhana-grover", "Suhana Grover", ["beautifulicious_ori"]), ("tage-tunia", "Tage Tunia", ["tuniaa___"]),
]
AL = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"


def code_date(sc):
    n = 0
    for c in sc:
        n = n * 64 + AL.index(c)
    return datetime.datetime.fromtimestamp(((n >> 23) + 1314220021721) / 1000, datetime.timezone.utc).date()


def num(s):
    m = re.fullmatch(r"\s*([\d,]+)\s*", s)
    return int(m.group(1).replace(",", "")) if m else None


def audit_rows(handle):
    text = open(os.path.join(SRC, handle + ".md"), encoding="utf-8").read()
    sec = text.split("## Last 30 Content Audit", 1)[1].split("\n## ", 1)[0]
    lines = [l.strip().strip("|").split("|") for l in sec.split("\n") if l.count("|") >= 6]
    head = [c.strip().lower() for c in lines[0]]
    col = lambda key: next(i for i, h in enumerate(head) if key in h)
    free = list(dict.fromkeys(re.findall(r"instagram\.com/(?:p|reel)/([\w-]+)", text)))
    out = []
    for c in lines[1:]:
        c = [x.strip() for x in c]
        m = re.search(r"20\d\d-\d\d-\d\d", " ".join(c[:2]))
        if not m:
            continue
        d = datetime.date.fromisoformat(m.group(0))
        sc = next((u for gap in (0, 1) for u in free if abs((code_date(u) - d).days) == gap), "")
        if sc:
            free.remove(sc)
        out.append({"date": m.group(0), "type": c[col("type")], "topic": c[col("topic")], "likes": num(c[col("likes")]),
                    "comments": num(c[col("comments")]), "audit": c[col("class")][:1], "shortcode": sc})
    return out, text


def instagram(handle, ig):
    g = ig.get(handle)
    scraped = {}
    for p in g["posts"]:
        scraped.setdefault(p["shortcode"], p)
    rows, text = audit_rows(handle)
    for r in rows:
        p = scraped.get(r["shortcode"])
        scan = FD.caption_scan(p) if p else None
        r["caption"] = p["caption"] if p else None
        r["proof"] = "; ".join(dict.fromkeys(x[0] for x in scan["proof"])) if scan and scan["type"] == "A" else ""
        # A needs a proof token in the creator's own text; a clear-looking promotion without one is only B
        r["final"] = "A" if r["proof"] else "B" if r["audit"] in "AB" or (scan and scan["type"] == "B") else "C"
        r["coauthors"] = json.loads(p["coauthors_json"] or "[]") if p else []
    have = {r["shortcode"] for r in rows}
    newest = max(r["date"] for r in rows)
    extra = []
    for sc, p in scraped.items():
        d = (p["d"] or "")[:10]
        scan = FD.caption_scan(p)
        if sc not in have and d >= min(r["date"] for r in rows) and scan and scan["type"] in "AB":
            extra.append({"date": d, "type": p["format"], "topic": "", "likes": p["likes"], "comments": p["ncomments"],
                          "audit": "-", "shortcode": sc, "caption": p["caption"], "final": scan["type"],
                          "proof": "; ".join(dict.fromkeys(x[0] for x in scan["proof"])) if scan["type"] == "A" else "",
                          "coauthors": json.loads(p["coauthors_json"] or "[]")})
    return {"handle": handle, "snapshot": g["snapshot"], "rows": rows, "extra": sorted(extra, key=lambda r: r["date"], reverse=True),
            "posts": g["posts"], "evidence": g["evidence"], "source_text": text}


def youtube(slug, name, handles, overrides):
    out = []
    for h in CHANNELS.get(slug, []):
        p = os.path.join(BE.DATA, "channels", h + ".json")
        rec = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
        if not rec.get("channel"):
            continue
        row = {"Creator Name": name.split(" (")[0], "Instagram": f"https://www.instagram.com/{handles[0]}/"}
        a = BE.audit(row, {**rec, "method": "forHandle"}, overrides)
        if len(handles) > 1 and a["status"] != "VERIFIED":
            row["Instagram"] = f"https://www.instagram.com/{handles[1]}/"
            a = BE.audit(row, {**rec, "method": "forHandle"}, overrides)
        a["handle"], a["fetched"] = h, rec["fetched_at"][:10]
        out.append(a)
    return out


def load():
    ig = FD.IGDB()
    overrides = {}
    return [{"slug": s, "name": n, "ig": [instagram(h, ig) for h in hs], "yt": youtube(s, n, hs, overrides)}
            for s, n, hs in PEOPLE]
