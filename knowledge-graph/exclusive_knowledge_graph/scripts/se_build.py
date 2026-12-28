"""Build the Super Exclusive dossiers and knowledge graph. Run: python3 -B se_build.py"""
import collections, csv, json, os, re, shutil, statistics, zipfile

import se_data as S          # sets DATASET=superexclusive
import build_enriched as BE
import final_data as FD
import yt_classify as YC
import se_notes as N
import se_profiles as PR
import research as RS
import kb_common as KB

RESEARCH = {}
for _p in S.PEOPLE:  # results of the per-creator research replace the earlier brief notes
    _d, _ = RS.load("superexclusive", _p[0])
    if _d:
        RESEARCH[_p[0]] = _d
        PR.P[_p[0]] = {k: (None if _d["minor"] and k not in RS.MINOR_OK else _d[k]) for k, _t in RS.KEYS}

TODAY = "2026-12-01"
ROOT = S.ROOT
OUT, KG = os.path.join(ROOT, "creators"), os.path.join(ROOT, "knowledge_graph")
UNK = "UNKNOWN BRAND"
SLUG_OF = {h: p[0] for p in S.PEOPLE for h in p[2]}


def clean(s, n=None):
    s = re.sub(r"\s+", " ", str(s if s is not None else "")).replace("|", "/").strip()
    return s if not n or len(s) <= n else s[:n - 1] + "…"


def table(head, rows):
    return ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + \
           ["| " + " | ".join(clean(c) or "-" for c in r) + " |" for r in rows]


def fmt(n):
    return "UNKNOWN" if n is None else f"{int(n):,}"


def brands_in(*texts):
    for t in texts:
        found = [b for b, rx in N.BRANDS if t and re.search(rx, t, re.I)]
        if found:
            found = list(dict.fromkeys(found))
            for extra in ("Amazon", "Flipkart", "PlayStation"):  # shop links / platforms next to the advertised brand
                if len(found) > 1 and extra in found:
                    found.remove(extra)
            return found[:3]
    return []


def ig_item(r):
    sc = r["shortcode"]
    if sc in N.IG_PROOF:
        r["final"], r["proof"] = "A", N.IG_PROOF[sc]
    brands = []
    if sc in N.IG_BRAND:
        if N.IG_BRAND[sc] is None and r["final"] == "B":
            r["final"] = "C"
        elif N.IG_BRAND[sc]:
            brands = [b.strip() for b in N.IG_BRAND[sc].split(";")]
    if r["final"] in "AB" and not brands and sc not in N.IG_BRAND:
        brands = brands_in(r["caption"], r["topic"])
    r["brands"] = brands or ([UNK] if r["final"] in "AB" else [])
    if r["final"] == "A":
        r["basis"] = "proof in caption: " + r["proof"]
    elif r["final"] == "B":
        r["basis"] = ("looks promotional; no disclosure in the caption held" if r["caption"] else
                      "looks promotional; caption text not collected, so disclosure is UNKNOWN")
    else:
        r["basis"] = "no brand identified on review" if r["audit"] in "AB" else "no sponsorship signal"
    r["url"] = f"https://www.instagram.com/p/{sc}/" if sc else ""
    return r


def yt_item(x):
    proof = " ".join(q[1] for q in x["proof"] if q[0] != "YouTube paid-promotion flag")
    x["brands"] = brands_in(x["title"] + " " + proof, x["description"][:900]) or [UNK]
    x["basis"] = "; ".join(dict.fromkeys(q[0] for q in x["proof"][:3]))
    x["url"] = f"https://www.youtube.com/watch?v={x['id']}"
    return x


def ig_stats(g):
    rows = g["rows"]
    followers = g["snapshot"]["followers"]
    both = [r for r in rows if r["likes"] is not None and r["comments"] is not None]
    eng = [r["likes"] + r["comments"] for r in both]
    dates = sorted(r["date"] for r in rows)
    span = (S.datetime.date.fromisoformat(dates[-1]) - S.datetime.date.fromisoformat(dates[0])).days or 1
    return {"followers": followers, "posts_audited": len(rows), "with_likes_and_comments": len(both),
            "median_likes": int(statistics.median(r["likes"] for r in both)) if both else None,
            "median_comments": int(statistics.median(r["comments"] for r in both)) if both else None,
            "er_median_pct": round(statistics.median(eng) / followers * 100, 2) if eng else None,
            "er_mean_pct": round(statistics.mean(eng) / followers * 100, 2) if eng else None,
            "posts_per_week": round(len(rows) / span * 7, 2), "from": dates[0], "to": dates[-1],
            "reels_pct": round(sum("reel" in r["type"].lower() for r in rows) / len(rows) * 100),
            **{k: sum(r["final"] == k for r in rows) for k in "ABC"}}


def yt_stats(a):
    ch, last = a["ch"], a["last"]
    st = ch["statistics"]
    val = lambda x, k: int(x["stats"][k]) if k in x["stats"] else None
    med = lambda xs: int(statistics.median(xs)) if xs else None
    views = [v for x in last if (v := val(x, "viewCount")) is not None]
    er = [(val(x, "likeCount") + (val(x, "commentCount") or 0)) / val(x, "viewCount") * 100
          for x in last if val(x, "viewCount") and val(x, "likeCount") is not None]
    dates = sorted(x["date"] for x in last)
    span = (S.datetime.date.fromisoformat(dates[-1]) - S.datetime.date.fromisoformat(dates[0])).days or 1 if dates else 1
    by = lambda f: [val(x, "viewCount") for x in last if (x["format"] == "Short") == f and val(x, "viewCount") is not None]
    return {"handle": "@" + a["handle"], "title": ch["snippet"]["title"], "url": f"https://www.youtube.com/channel/{ch['id']}",
            "channel_id": ch["id"], "created": ch["snippet"]["publishedAt"][:10], "identity": a["status"], "identity_why": a["why"],
            "subscribers": int(st["subscriberCount"]) if "subscriberCount" in st else None, "views": int(st.get("viewCount", 0)),
            "videos": int(st.get("videoCount", 0)), "last_n": len(last), "median_views": med(views),
            "median_views_long": med(by(False)), "median_views_short": med(by(True)),
            "shorts_in_last": sum(x["format"] == "Short" for x in last),
            "er_median_pct": round(statistics.median(er), 2) if er else None,
            "uploads_per_week": round(len(last) / span * 7, 1), "last_upload": dates[-1] if dates else "",
            "uploads_read": len(a["v"]["uploads"]), **{k: sum(x["type"] == k for x in last) for k in "ABC"},
            "older_A": len(a["older"])}


def prepare(P):
    for p in P:
        for g in p["ig"]:
            g["rows"] = [ig_item(r) for r in g["rows"]]
            g["extra"] = [ig_item(r) for r in g["extra"]]
            g["stats"] = ig_stats(g)
        for a in p["yt"]:
            for x in a["last"] + a["older"]:
                if x["type"] in "AB":
                    yt_item(x)
            a["stats"] = yt_stats(a)
        items = []
        for g in p["ig"]:
            items += [(r["date"], "Instagram @" + g["handle"], b, r["final"], r["basis"], r["url"])
                      for r in g["rows"] + g["extra"] if r["final"] in "AB" for b in r["brands"]]
        for a in p["yt"]:
            items += [(x["date"], "YouTube @" + a["handle"], b, x["type"], x["basis"], x["url"])
                      for x in a["last"] + a["older"] if x["type"] in "AB" for b in x["brands"]]
        p["items"] = sorted(items, reverse=True)
        agg = collections.OrderedDict()
        for d, plat, b, t, basis, url in p["items"]:
            if b == UNK:
                continue
            e = agg.setdefault(b, {"A": 0, "B": 0, "latest": d, "first": d, "platforms": set(), "urls": [], "proof_url": ""})
            e[t] += 1
            e["first"] = d
            e["platforms"].add(plat.split()[0])
            e["urls"].append(url)
            if t == "A" and not e["proof_url"]:
                e["proof_url"] = url
        p["brands"] = dict(sorted(agg.items(), key=lambda kv: (-kv[1]["A"], -kv[1]["B"], kv[0])))


def connections(P):
    """Who appears with whom: Instagram co-authors, and tags of other people in this set."""
    for p in P:
        co, inside = collections.defaultdict(list), collections.defaultdict(list)
        own = set(p["ig"][i]["handle"] for i in range(len(p["ig"])))
        for g in p["ig"]:
            for post in g["posts"]:
                url = f"https://www.instagram.com/p/{post['shortcode']}/"
                for h in json.loads(post["coauthors_json"] or "[]"):
                    if h.lower() not in own:
                        co[h.lower()].append(url)
                for h in SLUG_OF:
                    if h not in own and re.search(r"@" + re.escape(h) + r"(?![\w])", post["caption"] or "", re.I):
                        inside[SLUG_OF[h]].append(url)
        for a in p["yt"]:
            for u in a["v"]["uploads"]:
                text = (u["title"] + " " + u["description"]).lower()
                for h, slug in SLUG_OF.items():
                    if slug != p["slug"] and re.search(r"(?:@|instagram\.com/)" + re.escape(h) + r"(?![\w])", text):
                        inside[slug].append("https://www.youtube.com/watch?v=" + u["id"])
        for h, urls in co.items():
            if h in SLUG_OF and SLUG_OF[h] != p["slug"]:
                inside[SLUG_OF[h]] += urls
        p["coauthors"], p["inside"] = dict(co), {k: list(dict.fromkeys(v)) for k, v in inside.items() if k != p["slug"]}


def dossier(p, names):
    slug, name = p["slug"], p["name"]
    cats, tags, what = N.PROFILE[slug]
    team = N.TEAM_NOTE.get(slug)
    place = N.PLACE.get(slug)
    minor = slug == "piyush-joshi"
    news = N.NEWS.get(slug, [])
    bios = [(g["handle"], g["snapshot"]) for g in p["ig"]]
    mgmt = [h for h, s in bios if re.search(r"(?i)opraah", s["biography"] or "")]
    emails = {}
    if not minor:
        for h, s in bios:
            for e in FD.EMAIL.findall(s["biography"] or ""):
                emails.setdefault(e.lower(), f"Instagram bio of @{h}")
        for a in p["yt"]:
            for e in FD.EMAIL.findall(a["ch"]["snippet"].get("description", "")):
                emails.setdefault(re.sub(r"^(?:sponsorships?|business|e?mail)[-:]", "", e.lower().rstrip(".")), f"YouTube description of @{a['handle']}")
    a_brands = [b for b, e in p["brands"].items() if e["A"]]
    b_brands = [b for b, e in p["brands"].items() if not e["A"]]
    ig_total = sum(g["stats"]["followers"] for g in p["ig"])
    yt_total = sum(a["stats"]["subscribers"] or 0 for a in p["yt"])
    risk = [(r[0], "@" + a["handle"], r[2], r[3], "https://www.youtube.com/watch?v=" + r[1]) for a in p["yt"] for r in a["risk"]]

    summary = [what, "Managed by Opraah (stated in Instagram bio)." if mgmt else
               (f"On the Opraah Exclusive roster, {team[0]} team." if team else "Management is not stated in the Instagram bio.")]
    summary.append("Instagram: " + "; ".join(f"@{g['handle']} {fmt(g['stats']['followers'])} followers, median engagement "
                   f"{g['stats']['er_median_pct']}%" for g in p["ig"]) + ".")
    if p["yt"]:
        summary.append("YouTube: " + "; ".join(f"{a['stats']['title']} {fmt(a['stats']['subscribers'])} subscribers" for a in p["yt"]) + ".")
    elif slug in ("gautami-kawale", "abhyudaya-mohan"):
        summary.append("YouTube: no solo channel verified; co-creates the Slayy Point channels (see slayy-point.md).")
    else:
        summary.append("YouTube: no channel verified.")
    if a_brands:
        summary.append("Brands with disclosure or proof: " + ", ".join(a_brands[:12]) + ".")

    prof = PR.P[slug]
    researched = slug in RESEARCH
    if researched and RESEARCH[slug]["summary"]:
        summary.append(RESEARCH[slug]["summary"])
    won = [r for r in (prof["achievements"] or []) if r[2] != "Unverified"]
    if won and not researched:
        summary.append("Recognition: " + "; ".join(r[1] for r in sorted(won, reverse=True)[:3]) + ".")
    cont = prof["controversies"] or []
    hot = [r for r in cont if r[0] >= "2026-06" and r[2] != "Unverified" and not re.search(r"(?i)no controversy|target of|victim|no news", r[1])]
    if hot and not researched:
        summary.append(f"RECENT CONTROVERSY ({hot[0][0]}): {hot[0][1]}.")
    front = {"id": "se-" + slug, "name": name, "set": "Super Exclusive", "categories": cats, "tags": tags,
             "instagram": [{"handle": g["handle"], "followers": g["stats"]["followers"]} for g in p["ig"]],
             "instagram_followers_total": ig_total,
             "youtube": [{"handle": a["handle"], "subscribers": a["stats"]["subscribers"]} for a in p["yt"]],
             "youtube_subscribers_total": yt_total or None, "place": place[0] if place else "UNKNOWN",
             "brands_disclosed": a_brands, "brands_likely": b_brands, "reported_minor": minor, "last_updated": TODAY}
    L = ["---"] + [f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in front.items()] + ["---", "", f"# {name}", "",
         "Confidence: **Verified** = the creator's own profile, channel or post, or official YouTube data. **Likely** = roster, "
         "audit judgement or a news report. A = disclosed / proof token. B = looks promotional, no disclosure found "
         "(never call it paid). C = no sponsorship signal.", ""]
    if minor:
        L += ["> **Reported minor** (per the supplied audit). Confirm guardian consent and use age-appropriate categories. "
              "No age, birth date, location, family or personal contact details are recorded here.", ""]
    roll, unnamed = KB.rollup(p["items"])
    lang, lang_conf, _n = KB.languages([x["caption"] for g in p["ig"] for x in g["posts"][:60]] + [x["title"] for a in p["yt"] for x in a["last"]],
                                       [x.get("language") for a in p["yt"] for x in a["last"]])
    items = [((x["d"] or "")[:10], "Instagram", x["caption"], f"https://www.instagram.com/p/{x['shortcode']}/") for g in p["ig"] for x in g["posts"]]
    items += [(u["published"][:10], "YouTube", u["title"] + " " + u["description"], "https://www.youtube.com/watch?v=" + u["id"]) for a in p["yt"] for u in a["v"]["uploads"]]
    reported = [f"{r[0]}: {r[1]} ({r[2]}; {r[4]})" for r in (cont or [])]
    pc = N.PLACE.get(slug)
    card = {"name": name, "set": "Super Exclusive", "team": (team[0] if team else "Super Exclusive"), "categories": cats, "tags": tags, "cat_conf": "Likely",
            "city": pc[0] if pc and not minor else "UNKNOWN", "state": "UNKNOWN", "place_conf": pc[1] if pc and not minor else "Unknown",
            "languages": lang, "lang_conf": lang_conf,
            "ig": [(g["handle"], g["stats"]["followers"], f"median engagement {g['stats']['er_median_pct']}% ({g['stats']['with_likes_and_comments']} posts)") for g in p["ig"]],
            "yt": [(a["stats"]["title"], a["stats"]["subscribers"] or 0, fmt(a["stats"]["median_views"])) for a in p["yt"]],
            "manager": "Opraah (stated in Instagram bio)" if mgmt else "", "contact": ("Public: " + ", ".join(emails) + ". " if emails else "") + "Through Opraah management",
            "roll": roll, "unnamed": unnamed, "exposure": KB.exposure(roll), "safety": KB.safety(items, sum(g["stats"]["B"] for g in p["ig"]) + sum(a["stats"]["B"] for a in p["yt"]), (), reported),
            "unknown": ["rates", "audience"] + ([] if place else ["city"]) + ([] if p["yt"] else ["YouTube channel"]),
            "checked": "Instagram and YouTube 2026-12-01; research 2026-12-01", "minor": minor}
    p["card"] = {**card, "roll": [{**e, "platforms": sorted(e["platforms"]), "variants": sorted(e["variants"])} for e in roll], "unnamed": dict(unnamed)}
    L += KB.pitch_card(card)
    L += ["## 1. Summary", "", " ".join(summary), "", "## 2. Key numbers", ""]
    rows = [("Instagram", "@" + g["handle"], fmt(g["stats"]["followers"]), f"median likes {fmt(g['stats']['median_likes'])}",
             f"{g['stats']['er_median_pct']}% of followers", f"{g['stats']['posts_per_week']} posts/week", g["snapshot"]["observed_at"][:10]) for g in p["ig"]]
    rows += [("YouTube", a["stats"]["handle"], fmt(a["stats"]["subscribers"]), f"median views {fmt(a['stats']['median_views'])}",
              f"{a['stats']['er_median_pct']}% of views", f"{a['stats']['uploads_per_week']} uploads/week", a["fetched"]) for a in p["yt"]]
    L += table(["platform", "account", "followers / subscribers", "typical reach", "median engagement", "frequency", "checked"], rows)
    L += ["", "Engagement = likes + comments. Instagram uses the latest audited posts; YouTube the latest 30 uploads of each channel. "
          "YouTube rounds public subscriber counts. Audiences overlap, so totals are not unique people.", "", "## 3. Facts", ""]
    facts = [("name", name, "Verified" if p["yt"] or mgmt else "Likely", "live profile / channel"),
             ("managed by", "Opraah (Instagram bio)" if mgmt else "not stated in Instagram bio", "Verified" if mgmt else "Unknown", "Instagram bio"),
             ("Opraah roster", f"Exclusive roster row {team[1]}, {team[0]} team" if team else "not in the 16 Nov roster files",
              "Likely", "roster 2026-11-16"),
             ("city / region", place[0] if place else "UNKNOWN", place[1] if place else "Unknown",
              f"{place[2]}: {place[3]}" if place else "not stated publicly by the creator"),
             ("public business contact", ", ".join(f"{e} ({w})" for e, w in emails.items()) or
              ("withheld (reported minor); go through management" if minor else "none found in bio or channel description"),
              "Verified" if emails else "Unknown", "public profile text"),
             ("age / date of birth", "not recorded", "Unknown", "recorded only if publicly stated by the creator"),
             ("audience age, gender, location", "UNKNOWN", "Unknown", "needs platform insights from the creator")]
    L += table(["field", "value", "confidence", "source"], facts)
    L += ["", "**Instagram bios (as written):**"] + [f"- @{h}: {clean(s['biography'])}" + (f" (link: {s['website']})" if s["website"] else "") for h, s in bios]
    L += ["", "## 4. Content", "", f"- **Categories (Likely):** {', '.join(cats)}", f"- **Tags (Likely):** {', '.join(tags)}"]
    tagc = collections.Counter(h.lower().lstrip("#") for g in p["ig"] for x in g["posts"] for h in json.loads(x["hashtags_json"] or "[]"))
    if tagc:
        L.append("- **Common Instagram hashtags:** " + ", ".join(f"#{h} ({n})" for h, n in tagc.most_common(12)))
    for a in p["yt"]:
        top = sorted((x for x in a["last"] if "viewCount" in x["stats"]), key=lambda x: -int(x["stats"]["viewCount"]))[:5]
        L += ["", f"**Top 5 of the latest {len(a['last'])} on {a['stats']['title']}:**", ""]
        L += table(["date", "format", "views", "title", "link"], [(x["date"], x["format"], fmt(x["stats"]["viewCount"]), clean(x["title"], 90),
                   "https://www.youtube.com/watch?v=" + x["id"]) for x in top])
    def block(title, rows, empty):
        if rows is None:
            return ["", title, "", "Not recorded (reported minor)."]
        return ["", title, ""] + (table(["date", "detail", "confidence", "how checked", "source"], rows) if rows else [empty])
    none = "Nothing found in a brief search and the creator's own posts. This is not proof there is none."
    L += block("## 5. Achievements and awards", prof["achievements"], none)
    L += block("## 5. Background", prof["background"], none)
    L += block("## 5. Family and relationships (public only)", prof["family"], none)
    L += block("## 5. Vehicles and lifestyle", prof["vehicles"], none)
    L += block("## 5. Controversies and incidents", prof["controversies"], "No controversy found in a brief search. This is not proof there is none.")
    for k_, title_ in (("brand_press", "Brand deals reported in the press"), ("news", "Other news and appearances"), ("accounts", "Other official accounts")):
        if prof.get(k_):
            L += block("## 5. " + title_, prof[k_], none)
    if slug in RESEARCH:
        L += ["", "## 5. Searched but not found", ""] + [f"- Not found: {x}" for x in RESEARCH[slug]["not_found"]]
    L += ["", "## 5. Brand history", ""]
    if p["brands"]:
        L += table(["brand", "disclosed (A)", "likely (B)", "first seen", "latest", "platforms", "example"],
                   [(b, e["A"], e["B"], e["first"], e["latest"], ", ".join(sorted(e["platforms"])), e["proof_url"] or e["urls"][0])
                    for b, e in p["brands"].items()])
    else:
        L.append("No named brand found in the content checked.")
    unk = collections.Counter(x[3] for x in p["items"] if x[2] == UNK)
    L += ["", f"Items with a sponsorship signal but no brand name identified: A={unk['A']}, B={unk['B']}. Brand names come from "
          "captions, titles and descriptions; a brand listed under B only is not a confirmed deal.", ""]
    L += ["## 6. Collaborations", ""]
    if p["inside"]:
        L += ["**With others in this set** (co-post or tag):", ""] + table(
            ["person", "posts / videos", "example"], [(names[k], len(v), v[0]) for k, v in sorted(p["inside"].items(), key=lambda kv: -len(kv[1]))])
    else:
        L.append("No co-post or tag of another person in this set was found.")
    other = {h: v for h, v in p["coauthors"].items() if h not in SLUG_OF}
    if other:
        L += ["", "**Other Instagram co-authors** (may be brands or media pages):", ""] + table(
            ["account", "posts", "example"], [("@" + h, len(v), v[0]) for h, v in sorted(other.items(), key=lambda kv: -len(kv[1]))])
    L += ["", "## 7. News and public mentions", ""]
    L += table(["date", "what was reported", "how checked", "source"], news) if news else ["None recorded. The search was brief, so this is not proof there is none."]
    L += ["", "## 8. Brand safety", "",
          "Text-only checks of titles, descriptions and captions plus a brief news search. Videos were not watched. This is NOT a safety clearance.", ""]
    L += table(["date", "channel", "keyword issue", "matched text", "link"], risk) if risk else \
        ["No betting, real-money gaming or loan-app keyword match in the YouTube uploads read." if p["yt"] else "No YouTube content to check."]
    gaps = sum(g["stats"]["B"] for g in p["ig"]) + sum(a["stats"]["B"] for a in p["yt"])
    L += ["", f"- Promotional-looking items without a disclosure found (latest content): {gaps}. Check with the manager before calling them paid or organic."]
    if cont:
        L.append("- Read the Controversies and incidents section before pitching.")
    L += ["", "## 9. Instagram posts", ""]
    for g in p["ig"]:
        s = g["stats"]
        L += [f"### @{g['handle']} - {s['posts_audited']} posts, {s['from']} to {s['to']}", "",
              f"- Followers {fmt(s['followers'])} (following {fmt(g['snapshot']['following'])}); verified badge: "
              f"{'yes' if g['snapshot']['is_verified'] else 'no'}.",
              f"- Median likes {fmt(s['median_likes'])}, median comments {fmt(s['median_comments'])}, based on {s['with_likes_and_comments']} posts with both.",
              f"- Engagement per follower: median {s['er_median_pct']}%, mean {s['er_mean_pct']}% (mean is pulled up by viral posts; quote the median).",
              f"- {s['posts_per_week']} posts per week; {s['reels_pct']}% Reels. A={s['A']}, B={s['B']}, C={s['C']}.", ""]
        L += table(["date", "type", "likes", "comments", "class", "brand", "basis", "what it shows", "link"],
                   [(r["date"], r["type"], fmt(r["likes"]), fmt(r["comments"]), r["final"], ", ".join(r["brands"]), r["basis"],
                     clean(r["topic"] or r["caption"], 130), r["url"]) for r in g["rows"]])
        if g["extra"]:
            L += ["", "Further promotional posts from the same period, outside the supplied audit:", ""]
            L += table(["date", "class", "brand", "basis", "caption", "link"],
                       [(r["date"], r["final"], ", ".join(r["brands"]), r["basis"], clean(r["caption"], 130), r["url"]) for r in g["extra"]])
        L.append("")
    L += ["## 10. YouTube", ""]
    if not p["yt"]:
        L += ["No channel is attributed. Do not read this as zero YouTube activity.", ""]
    for a in p["yt"]:
        s = a["stats"]
        L += [f"### {s['title']} ({s['handle']})", "",
              f"- {s['url']} - created {s['created']}; {fmt(s['subscribers'])} subscribers, {fmt(s['views'])} views, {fmt(s['videos'])} videos (official API, {a['fetched']}).",
              f"- Ownership: {s['identity']} - {s['identity_why']}.",
              f"- Latest {s['last_n']}: median views {fmt(s['median_views'])} (long {fmt(s['median_views_long'])}, Shorts {fmt(s['median_views_short'])}); "
              f"{s['shorts_in_last']} Shorts; median engagement {s['er_median_pct']}% of views; last upload {s['last_upload']}.",
              f"- Sponsorship, latest {s['last_n']}: A={s['A']}, B={s['B']}, C={s['C']}. Older proof matches among the latest {s['uploads_read']} uploads: {s['older_A']}.", ""]
        L += table(["date", "format", "views", "likes", "comments", "class", "brand", "title", "link"],
                   [(x["date"], x["format"], fmt(x["stats"].get("viewCount")), fmt(x["stats"].get("likeCount")), fmt(x["stats"].get("commentCount")),
                     x["type"], ", ".join(x.get("brands", [])), clean(x["title"], 90), "https://www.youtube.com/watch?v=" + x["id"]) for x in a["last"]])
        if a["older"]:
            L += ["", "Older videos with proof:", ""] + table(["date", "brand", "proof", "title", "link"],
                  [(x["date"], ", ".join(x["brands"]), x["basis"], clean(x["title"], 80), x["url"]) for x in a["older"]])
        L.append("")
    brief = lambda key: "; ".join(f"{r[1]} ({r[0]}, {r[2]})" for r in (prof[key] or [])) or ("Not recorded (reported minor)." if prof[key] is None else "Nothing found.")
    qa = [("Who is this creator?", " ".join(summary[:2])),
          ("What awards or achievements do they have?", brief("achievements")),
          ("Any controversy?", brief("controversies")),
          ("What is publicly known about family?", brief("family")),
          ("How big is the audience?", " ".join(summary[2:4])),
          ("Which brands have they worked with?", ("Disclosed or with proof: " + ", ".join(a_brands) + ". " if a_brands else "No named brand with proof. ")
           + ("Seen only in promotional-looking content: " + ", ".join(b_brands) + "." if b_brands else "")),
          ("Where are they based?", f"{place[0]} ({place[1]}, {place[2]})." if place else "Not stated publicly."),
          ("How do I contact them?", "Through Opraah management." + (" Public business email: " + ", ".join(emails) + "." if emails else "")),
          ("Is the creator brand safe?", "Not cleared. " + (f"{len(risk)} keyword match(es). " if risk else "No keyword match in YouTube text checked. ")
           + (f"{len(cont)} controversy or incident entries; read that section." if cont else "")),
          ("What is the audience demographic?", "Unknown. Ask the creator for platform insights.")]
    L += ["## 11. Questions and answers", ""] + [f"**Q: {q}**\nA: {clean(a)}\n" for q, a in qa]
    T = [(rel, r[1], r[2]) for key, rel in (("achievements", "achievement"), ("background", "background"), ("family", "family"),
         ("vehicles", "vehicle"), ("controversies", "controversy or incident")) for r in (prof[key] or [])] + \
        [("has category", c, "Likely") for c in cats] + \
        [("has Instagram account", f"@{g['handle']} ({g['stats']['followers']} followers)", "Verified") for g in p["ig"]] + \
        [("has YouTube channel", f"{a['stats']['title']} ({a['stats']['subscribers']} subscribers)", "Verified" if a["status"].startswith("VERIFIED") else "Likely") for a in p["yt"]] + \
        [("disclosed promotion for", b, "Verified") for b in a_brands] + [("likely promotion for", b, "Likely") for b in b_brands] + \
        [("appears with", names[k], "Verified") for k in p["inside"]]
    L += ["## 12. Triples", ""] + table(["subject", "predicate", "object", "confidence"], [(name, *t) for t in T])
    J = {**front, "managed_by_opraah": bool(mgmt), "instagram_stats": {g["handle"]: g["stats"] for g in p["ig"]},
         "youtube_stats": [a["stats"] for a in p["yt"]],
         **{k: [dict(zip(("date", "detail", "confidence", "checked", "url"), r)) for r in (prof[k] or [])] for k in prof}, "news": [dict(zip(("date", "report", "checked", "url"), n)) for n in news]}
    L += ["", "## 13. JSON", "", "```json", json.dumps(J, ensure_ascii=False, indent=1), "```", ""]
    gapsl = ["Audience demographics.", "Rates and campaign results.", "Spoken sponsorships and the app's paid-partnership label (videos not watched)."]
    nocap = sum(r["final"] == "B" and not r["caption"] for g in p["ig"] for r in g["rows"])
    if nocap:
        gapsl.append(f"Caption text for {nocap} promotional-looking Instagram posts.")
    if not place:
        gapsl.append("City.")
    if not p["yt"]:
        gapsl.append("A verified solo YouTube channel.")
    if any(a["stats"]["uploads_read"] < a["stats"]["videos"] - 5 for a in p["yt"]):
        gapsl.append("YouTube sponsorships older than the latest 300 uploads of a channel.")
    L += ["## 14. Not known", ""] + [f"- {x}" for x in gapsl]
    L += ["", "## 15. Sources", "", "- Supplied audit (1 Dec 2026): topics, likes, comments of the audited Instagram posts.",
          "- Instagram public pages, collected 1 Dec 2026: followers, bios, captions, co-authors.", "- YouTube Data API v3, 1 Dec 2026."]
    L += [f"- {u}" for u in dict.fromkeys(r[4] for v in prof.values() for r in (v or []))]
    L += [f"- https://www.instagram.com/{g['handle']}/" for g in p["ig"]] + [f"- {a['stats']['url']}" for a in p["yt"]] + [f"- {n[3]}" for n in news]
    corr = ["YouTube subscriber, view and date figures in it are tracker estimates; the official figures above replace them.",
            "Follower counts in it are rounded; exact counts are above.", "Its A/B/C labels counted promotional-looking posts as A; here A needs a proof token in the creator's own text."]
    if slug == "mythpat":
        corr.append("The 'Myth' channel (@myth_yt, 4.4M) it lists belongs to a different creator and is excluded above.")
    if slug == "tage-tunia":
        corr.append("It says no YouTube channel exists; the roster lists @tunia18, now included.")
    for g in p["ig"]:
        L += KB.supplied_appendix(os.path.join(S.SRC, g["handle"] + ".md"), g["handle"], corr)
    p.update(front=front, summary=" ".join(summary), emails=emails, mgmt=bool(mgmt))
    n_ = iter(range(1, 99))
    L = [re.sub(r"^## \d+\.", lambda m: f"## {next(n_)}.", x) if x.startswith("## ") else x for x in L]
    return "\n".join(L) + "\n"


def graph(P, names):
    nodes, edges = {}, {}

    def node(i, t, label, **k):
        nodes.setdefault(i, {"id": i, "type": t, "label": label, **k})
        return i

    def edge(s, r, t, conf, basis, urls=()):
        e = edges.setdefault((s, r, t), {"source": s, "relation": r, "target": t, "confidence": conf, "basis": basis, "count": 0, "evidence_urls": []})
        e["count"] += len(urls) or 1
        e["evidence_urls"] = list(dict.fromkeys(e["evidence_urls"] + list(urls)))[:5]

    key = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    for p in P:
        c = node("creator:" + p["slug"], "Creator", p["name"], dossier=f"../creators/{p['slug']}.md", summary=p["summary"],
                 instagram_followers_total=p["front"]["instagram_followers_total"],
                 youtube_subscribers_total=p["front"]["youtube_subscribers_total"])
        if p["mgmt"]:
            edge(c, "MANAGED_BY", node("org:opraah", "Manager", "Opraah"), "Verified", "Instagram bio")
        if p["slug"] in N.TEAM_NOTE:
            t = N.TEAM_NOTE[p["slug"]][0]
            edge(c, "ON_TEAM", node("team:" + key(t), "Team", t), "Likely", "roster")
        for x in p["front"]["categories"]:
            edge(c, "IN_CATEGORY", node("category:" + key(x), "Category", x), "Likely", "content review")
        for x in p["front"]["tags"]:
            edge(c, "HAS_TAG", node("tag:" + key(x), "Tag", x), "Likely", "content review")
        if p["slug"] in N.PLACE:
            pl = N.PLACE[p["slug"]]
            for city in re.split(r"[|,]", pl[0]):
                city = city.replace("(origin)", "").replace("New Delhi", "Delhi").strip()
                edge(c, "FROM" if "origin" in pl[0] else "BASED_IN", node("city:" + key(city), "City", city), pl[1], pl[2])
        for g in p["ig"]:
            s = g["stats"]
            a = node("instagram:" + g["handle"], "InstagramAccount", "@" + g["handle"], **{k: s[k] for k in ("followers", "er_median_pct", "posts_per_week", "median_likes")})
            edge(c, "HAS_ACCOUNT", a, "Verified", "live profile", [f"https://www.instagram.com/{g['handle']}/"])
        for y in p["yt"]:
            s = y["stats"]
            a = node("youtube:" + s["channel_id"], "YouTubeChannel", s["title"], **{k: s[k] for k in ("subscribers", "median_views", "er_median_pct", "uploads_per_week")})
            edge(c, "HAS_CHANNEL", a, "Verified" if y["status"].startswith("VERIFIED") else "Likely", y["why"], [s["url"]])
        for b, e in p["brands"].items():
            rel = "PROMOTES" if e["A"] else "LIKELY_PROMOTES"
            edge(c, rel, node("brand:" + key(b), "Brand", b), "Verified" if e["A"] else "Likely",
                 f"A={e['A']} B={e['B']}, latest {e['latest']}", e["urls"])
            edges[(c, rel, "brand:" + key(b))]["count"] = e["A"] + e["B"]
        for k, urls in p["inside"].items():
            edge(c, "APPEARS_WITH", "creator:" + k, "Verified", "co-post or tag", urls)
        for h, urls in p["coauthors"].items():
            if h not in SLUG_OF:
                edge(c, "CO_AUTHORED_WITH", node("account:" + h, "ExternalAccount", "@" + h), "Verified", "Instagram co-author", urls)
        for i, n in enumerate(N.NEWS.get(p["slug"], [])):
            edge(c, "MENTIONED_IN_NEWS", node(f"news:{p['slug']}:{i}", "News", n[1], date=n[0], checked=n[2]), "Likely", "news report", [n[3]])
    for p in P:
        c = "creator:" + p["slug"]
        for key_, t, rel in (("achievements", "Achievement", "ACHIEVED"), ("controversies", "Controversy", "INVOLVED_IN")):
            for i, r in enumerate(PR.P[p["slug"]][key_] or []):
                if re.search(r"(?i)^no (?:substantiated )?(?:news )?controversy", r[1]):
                    continue
                edge(c, rel, node(f"{key_}:{p['slug']}:{i}", t, r[1], date=r[0]), r[2], r[3], [r[4]])
    for a, b, rel, conf, url in (("sourav-joshi", "avantika-bhatt", "MARRIED_TO", "Verified", PR.IG + "DgJ8JiBmYxB/"),
                                 ("mythpat", "urmila-lawekar", "MARRIED_TO", "Verified", PR.YT + "KxTHOXrwLxE"),
                                 ("sahil-joshi", "sourav-joshi", "FAMILY_OF", "Unverified", "https://worthreader.com/sourav-joshi-family-tree/")):
        edge("creator:" + a, rel, "creator:" + b, conf, "own posts" if conf == "Verified" else "biography sites", [url])
    for m in ("gautami-kawale", "abhyudaya-mohan"):
        edge("creator:" + m, "MEMBER_OF", "creator:slayy-point", "Verified", "Instagram bio of the duo and channel description")
    os.makedirs(KG, exist_ok=True)
    nl, el = list(nodes.values()), list(edges.values())
    json.dump({"generated": TODAY, "nodes": nl, "edges": el}, open(os.path.join(KG, "graph.json"), "w"), ensure_ascii=False, indent=1)
    for fn, rows in (("nodes.csv", nl), ("edges.csv", el)):
        head = list(dict.fromkeys(k for r in rows for k in r))
        with open(os.path.join(KG, fn), "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, head)
            w.writeheader()
            w.writerows({k: " ".join(v) if isinstance(v, list) else v for k, v in r.items()} for r in rows)
    by = collections.defaultdict(list)
    for p in P:
        for b, e in p["brands"].items():
            by[b].append((p["name"], e["A"], e["B"], e["latest"], e["proof_url"] or e["urls"][0]))
    B = ["# Brands and the creators linked to them", "", "A = disclosed / proof token. B = looks promotional, no disclosure found.", ""]
    for b, rows in sorted(by.items(), key=lambda kv: (-sum(r[1] > 0 for r in kv[1]), -len(kv[1]), kv[0].lower())):
        B += [f"## {b}", ""] + table(["creator", "A", "B", "latest", "example"], rows) + [""]
    open(os.path.join(KG, "brands.md"), "w").write("\n".join(B))
    return len(nl), len(el), len(by)


def main():
    P = S.load()
    names = {p["slug"]: p["name"] for p in P}
    prepare(P)
    connections(P)
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT)
    for p in P:
        open(os.path.join(OUT, p["slug"] + ".md"), "w", encoding="utf-8").write(dossier(p, names))
    os.makedirs(os.path.join(ROOT, "web_data"), exist_ok=True)
    json.dump([{"num": "SE-" + p["slug"], "name": p["name"], "file": f"creators/{p['slug']}.md", "card": {**p["card"], "safety": p["card"]["safety"]}} for p in P],
              open(os.path.join(ROOT, "web_data", "records.json"), "w", encoding="utf-8"), ensure_ascii=False)
    nn, ne, nb = graph(P, names)
    rows = [(p["name"], ", ".join(p["front"]["categories"]), ", ".join("@" + g["handle"] for g in p["ig"]),
             p["front"]["instagram_followers_total"], p["front"]["youtube_subscribers_total"] or "-",
             " / ".join(f"{g['stats']['er_median_pct']}%" for g in p["ig"]), len(p["front"]["brands_disclosed"]), p["slug"] + ".md") for p in P]
    rows.sort(key=lambda r: -r[3])
    head = ["name", "categories", "instagram", "ig_followers", "yt_subscribers", "ig_median_engagement", "disclosed_brands", "file"]
    with open(os.path.join(OUT, "index.csv"), "w", newline="", encoding="utf-8-sig") as f:
        csv.writer(f).writerows([head] + rows)
    idx = ["# Super Exclusive creators", "", f"14 profiles, {sum(len(p['ig']) for p in P)} Instagram accounts, "
           f"{sum(len(p['yt']) for p in P)} YouTube channels. Updated {TODAY}.", "",
           "For one creator open their file. Across creators use `../knowledge_graph/brands.md` or `graph.json`. "
           "Answer only from these files, state the confidence, and say unknown when something is absent.", ""]
    idx += table(["name", "categories", "Instagram", "IG followers", "YT subscribers", "IG median engagement", "brands with proof", "file"],
                 [(r[0], r[1], r[2], fmt(r[3]), fmt(r[4]) if r[4] != "-" else "-", r[5], r[6], r[7]) for r in rows])
    idx += ["", "Slayy Point is a duo account; Gautami Kawale and Abhyudaya Mohan also have their own files. Do not add the duo's "
            "YouTube subscribers to either person's.", "", "## How this was checked", "",
            "- YouTube numbers are official API data and replace the tracker figures in the supplied files.",
            "- Instagram followers, bios and captions were collected on 1 Dec 2026. Likes and comments come from the supplied audit.",
            "- A needs a proof token in the creator's own text or YouTube's paid-promotion flag. A promotional-looking post without one is B.",
            "- The supplied files assigned a 'Myth' channel (@myth_yt) to Mythpat. Its descriptions link a different creator, so it is excluded.",
            "- Achievements, family and controversy rows carry their own confidence. Only public information is recorded; full birth dates, home addresses, "
            "private contacts and net-worth estimates are left out, and a reported minor has professional details only."]
    open(os.path.join(OUT, "INDEX.md"), "w").write("\n".join(idx) + "\n")
    z = os.path.join(ROOT, "superexclusive_knowledge_base.zip")
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
        for d in (OUT, KG):
            for fn in sorted(os.listdir(d)):
                f.write(os.path.join(d, fn), f"{os.path.basename(d)}/{fn}")
    # checks
    blob = "".join(open(os.path.join(d, fn), encoding="utf-8-sig").read() for d in (OUT, KG) for fn in os.listdir(d))
    key = re.search(r"AIza[\w-]+", open(S.ID.CF.KEYFILE).read()).group(0)
    print("dossiers", len(P), "| graph nodes", nn, "edges", ne, "brands", nb, "| zip", len(zipfile.ZipFile(z).namelist()))
    print("api key present", key in blob, "| minor email present", "workwithpiyush" in blob.split("# Piyush Joshi")[-1].split("## 4.")[0])
    for p in P:
        print(f"{p['slug']:16} ig {[(g['stats']['A'], g['stats']['B'], g['stats']['C'], g['stats']['er_median_pct']) for g in p['ig']]} "
              f"yt {len(p['yt'])} brandsA {len(p['front']['brands_disclosed'])} B {len(p['front']['brands_likely'])} "
              f"unk {sum(x[2] == UNK for x in p['items'])} inside {len(p['inside'])}")
    print("brands:", ", ".join(sorted({b for p in P for b in p["brands"]})))


if __name__ == "__main__":
    main()
