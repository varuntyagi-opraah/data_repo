"""Classify YouTube uploads A / B / C from the cached API data.

A = proof token present: official paid-promotion flag, #ad-style hashtag, paid/sponsor statement,
    discount/promo/coupon code, or an affiliate link with a disclosure.
B = likely commercial, no disclosure: #collab / #partnership / "in association with", referral or
    affiliate-tracking link, or a buy/download call-to-action with an outside link.
C = none of the above.

review_overrides.csv (video_id,type,brand,note) records human decisions and wins over the rules.
Spoken sponsor segments are NOT checked (the API does not return captions).
"""
import csv, json, os, re, urllib.parse
from collections import Counter

import config as CF

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = CF.ROOT
DATA = os.path.join(ROOT, "youtube_data")

NEGATION = re.compile(r"(?:#?\bnot[ \-]?(?:a )?(?:sponsored|paid)\w*|#?no[ \-]?sponsor\w*|\bnon[ \-]sponsored|"
                      r"\b(?:no|koi|bina|without|zero) (?:\w+ )?paid (?:promotion|partnership|collaboration)\w*|"
                      r"\bisn'?t sponsored|\bnot been sponsored|\bnot at all sponsored|\bunsponsored|"
                      r"\bfully sponsored (?:trip|ticket)s?\b|\bnot affiliated with or sponsored by|\bno (?:coupon|promo|discount) code(?: needed)?|\blicen[cs]e code|\bcode execution|please add #ad[^\n]*)", re.I)
HASHTAG = re.compile(r"(?<![\w&])#(?:ad|ads|advert|advertisement|sponsored|paidpartnership|paidpromotion|paidcollab|"
                     r"paidcollaboration|collaboration|collabration|hosted|brandpartner|\w{3,20}partner|\w{3,20}ad(?<=partnerad))(?![\w])", re.I)
BAD_PARTNER = re.compile(r"#(?:gaming|my|best|life|travel|study|duo|dance|love|crime|business|channel|youtube)partner", re.I)
PHRASE = re.compile(r"(?:\bsponsored by\b|\bis sponsored\b|\bfor sponsoring (?:this|the|today)|"
                    r"\bthanks? (?:you )?(?:to )?[^\n.]{2,40}? for sponsoring|\bpaid (?:partnership|promotion|collaboration)\b|"
                    r"\(ad\)|\bsponsored (?:video|content|post)\b|^\W*sponsor(?:ed)?\s*[:\-]\s*\S|\bin paid (?:association|partnership))", re.I)
CODE = re.compile(r"(?:\b(?:coupon|promo|discount) code\b|\buse (?:my |the |this |our )?(?:(?:coupon|promo|discount) )?code\b|"
                  r"(?-i:\b[Uu]se [\"'“]?[A-Z]{2,}\d[A-Z0-9_]*[\"'”]? (?:promo |coupon )?(?:code|to get|for))|\bcode\s*[:\-]\s*[\"'“]?[A-Z]{2,}\d+)", re.I)
NOT_CODE = re.compile(r"redeem code|source code|friend code|uid|room code|sensi|crosshair|pause for|map code|island code|qr code|error code|zip code", re.I)
AFF_WORD = re.compile(r"\baffiliate\b", re.I)
SOFT = re.compile(r"(?<![\w])#(?:collab|collaboration|partnership|gifted)(?![\w])|\bin (?:association|partnership|collaboration) with\b|"
                  r"\b(?:powered|presented|brought to you) by\s+(?=[#@A-Z])", re.I)
REFERRAL = re.compile(r"\breferral (?:code|link)\b|/affiliate[\w-]*/|[?&]tag=[\w-]+-21\b|[?&](?:aff(?:iliate)?_?(?:id|code)?|ref|referral_code|affiliateid)=", re.I)
CTA = re.compile(r"\b(?:download (?:the |now|here|app)?|install |sign ?up|register (?:now|here|for)|buy (?:now|here|it|from|link)|"
                 r"shop (?:now|here|the)|order (?:now|here)|get (?:it|yours|the app|started)|check ?out|book (?:now|your)|"
                 r"enroll|join (?:the )?(?:course|batch|webinar))\b", re.I)
URL = re.compile(r"(?:https?://|www\.)[^\s)>\]\"']+")
SOCIAL = re.compile(r"(?:^|\.)(?:instagram\.com|instagr\.am|facebook\.com|fb\.com|fb\.me|twitter\.com|x\.com|threads\.(?:net|com)|"
                    r"youtube\.com|youtu\.be|linkedin\.com|snapchat\.com|discord\.(?:gg|com)|t\.me|telegram\.(?:me|dog)|"
                    r"whatsapp\.com|wa\.me|spotify\.com|apple\.com/music|jiosaavn\.com|gaana\.com|soundcloud\.com|patreon\.com|"
                    r"linktr\.ee|topmate\.io|epidemicsound\.com|bensound\.com|twitch\.tv|reddit\.com|pinterest\.com)$", re.I)
SKIP_LINE = re.compile(r"(?:business|enquir|inquir|for sponsorships?\b|sponsorships? (?:mail|email|/)|!sponsor|sponsoring me|"
                       r"become a member|channel member|^\s*\d{1,2}:\d{2}.*sponsor|music (?:by|from|credit))", re.I)


def load_overrides():
    p = os.path.join(HERE, "review_overrides.csv")
    if not os.path.exists(p):
        return {}
    with open(p, encoding="utf-8") as f:
        return {r["video_id"]: r for r in csv.DictReader(f)}


def standing_lines(uploads):
    """Description lines repeated on >=30% (and >=3) of the newest 100 uploads."""
    sample = uploads[:100]
    c = Counter()
    for u in sample:
        c.update({ln.strip().lower() for ln in u["description"].splitlines() if ln.strip()})
    cut = max(3, int(0.3 * len(sample)))
    return {ln for ln, n in c.items() if n >= cut}


def host(url):
    u = url if url.startswith("http") else "https://" + url
    return urllib.parse.urlparse(u).netloc.lower().removeprefix("www.").rstrip(".,")


def classify(upload, paid_flag, comments, standing):
    """-> dict(type, proof(list of (kind, quoted text, standing?)), links(list of hosts))."""
    lines = [("title", upload["title"])]
    lines += [("description", ln.strip()) for ln in upload["description"].splitlines() if ln.strip()]
    lines += [("creator comment", ln.strip()) for c in comments for ln in c.splitlines() if ln.strip()]
    proof, soft, links = [], [], []
    if paid_flag:
        proof.append(("YouTube paid-promotion flag", "hasPaidProductPlacement=true", False))
    whole = "\n".join(l for _, l in lines)
    has_aff_disclosure = bool(AFF_WORD.search(URL.sub(" ", NEGATION.sub(" ", whole))))
    for i, (where, raw) in enumerate(lines):
        line = NEGATION.sub(" ", raw)
        is_standing = where == "description" and raw.lower() in standing
        quote = f"{where}: {raw[:140]}"
        for m in HASHTAG.finditer(line):
            if not BAD_PARTNER.match(m.group(0)):
                proof.append((f"hashtag {m.group(0)}", quote, is_standing))
        urls = [u for u in URL.findall(raw) if host(u) and not SOCIAL.search(host(u))]
        links += [host(u) for u in urls if not is_standing]
        if SKIP_LINE.search(line):
            continue
        if PHRASE.search(line):
            proof.append(("sponsor / paid statement", quote, is_standing))
        if CODE.search(line) and not NOT_CODE.search(line):
            kind = "referral" if re.search(r"referral", line, re.I) else "discount/promo code"
            (soft if kind == "referral" else proof).append((kind, quote, is_standing))
        if urls and has_aff_disclosure and (AFF_WORD.search(URL.sub(" ", line)) or REFERRAL.search(raw) or re.search(r"[?&]tag=", raw)):
            proof.append(("affiliate link with disclosure", quote, is_standing))
        elif REFERRAL.search(line) and not is_standing:
            soft.append(("referral / tracking link, no disclosure", quote, False))
        if SOFT.search(line) and not is_standing:
            soft.append(("collab / association wording", quote, False))
        near = urls
        if not near and i + 1 < len(lines):
            near = [u for u in URL.findall(lines[i + 1][1]) if host(u) and not SOCIAL.search(host(u))]
        if CTA.search(line) and near and not is_standing:
            soft.append(("call-to-action + outside link", f"{quote} {near[0][:80]}", False))
    t = "A" if proof else "B" if soft else "C"
    seen, ev = set(), []
    for p in (proof if proof else soft):
        if (p[0], p[1]) not in seen:
            seen.add((p[0], p[1]))
            ev.append(p)
    return {"type": t, "proof": ev, "links": list(dict.fromkeys(links)),
            "standing_only": t == "A" and all(p[2] for p in ev)}


def channel_audit(cid, overrides):
    with open(os.path.join(DATA, "videos", f"{cid}.json"), encoding="utf-8") as f:
        v = json.load(f)
    with open(os.path.join(DATA, "paid_flags", f"{cid}.json"), encoding="utf-8") as f:
        flags = set(json.load(f)["flagged"])
    standing = standing_lines(v["uploads"])
    details = {x["id"]: x for x in v["last30"]}
    last, older = [], []
    for n, u in enumerate(v["uploads"]):
        d = details.get(u["id"])
        paid = u["id"] in flags or bool(d and d.get("paidProductPlacementDetails", {}).get("hasPaidProductPlacement"))
        com = v["comments"].get(u["id"], {})
        r = classify(u, paid, com.get("creator_comments", []), standing)
        o = overrides.get(u["id"])
        if o:
            r.update(type=o["type"], brand=o["brand"], note=o["note"], reviewed=True)
        r.update(id=u["id"], date=u["published"][:10], title=u["title"], description=u["description"], paid_flag=paid)
        if n < 30:
            r["format"] = "Short" if u["id"] in v["shorts_ids"] else (
                "Live / stream" if d and "liveStreamingDetails" in d else "Long")
            r["stats"] = d.get("statistics", {}) if d else {}
            r["details_returned"] = bool(d)
            r["comments_status"] = com.get("error", "checked")
            r["language"] = (d or {}).get("snippet", {}).get("defaultAudioLanguage", "")
            r["duration"] = (d or {}).get("contentDetails", {}).get("duration", "")
            last.append(r)
        elif r["type"] == "A" and not r["standing_only"]:
            older.append(r)
    return v, last, older
