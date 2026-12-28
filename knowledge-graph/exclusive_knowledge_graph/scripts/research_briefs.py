"""Write one research brief per creator from data we already hold (public data only)."""
import json, os, re, sys
OUT = os.path.expanduser("~/Downloads/creator_research")
RX = {"award": r"\baward|winner|\bwon\b|nominat|trophy|play ?button|felicitat|forbes", "family": r"wedding|shaadi|shadi|engage|anniversary|married|new house|new home",
      "vehicle": r"(?:new|bought|delivery).{0,25}\b(?:car|bike|bmw|audi|mercedes|thar|defender|porsche|jeep)\b", "incident": r"apolog|controvers|clarif|police|\bfir\b|accident|stolen|scam|hacked"}

def mine(docs):
    out = {}
    for k, rx in RX.items():
        h = sorted((d for d in docs if re.search(rx, d[1], re.I)), reverse=True)[:12]
        out[k] = [{"date": a, "text": re.sub(r"\s+", " ", b)[:140], "url": c} for a, b, c in h]
    return {k: v for k, v in out.items() if v}

if sys.argv[1] == "superexclusive":
    import se_data as S, se_profiles as PR, se_notes as N
    for p in S.load():
        docs = [(u["published"][:10], u["title"], "https://www.youtube.com/watch?v=" + u["id"]) for a in p["yt"] for u in a["v"]["uploads"]]
        docs += [((x["d"] or "")[:10], x["caption"] or "", f"https://www.instagram.com/p/{x['shortcode']}/") for g in p["ig"] for x in g["posts"]]
        minor = p["slug"] == "piyush-joshi"
        b = {"id": p["slug"], "name": p["name"], "reported_minor": minor,
             "instagram": [{"handle": g["handle"], "followers": g["snapshot"]["followers"], "bio": g["snapshot"]["biography"]} for g in p["ig"]],
             "youtube": [{"handle": "@" + a["handle"], "title": a["ch"]["snippet"]["title"], "subscribers": a["ch"]["statistics"].get("subscriberCount")} for a in p["yt"]],
             "already_known": PR.P[p["slug"]], "row_format_of_already_known": "date, detail, confidence, how checked, url",
             "news_already_known": N.NEWS.get(p["slug"], []), "mined_from_own_posts": {} if minor else mine(docs)}
        json.dump(b, open(f"{OUT}/superexclusive/briefs/{p['slug']}.json", "w"), ensure_ascii=False, indent=1)
    print("briefs", len(S.PEOPLE))
else:
    import build_final as B
    import config as CF
    kind = "nonexclusive" if CF.NX else "exclusive"
    os.makedirs(f"{OUT}/{kind}/briefs", exist_ok=True); os.makedirs(f"{OUT}/{kind}/results", exist_ok=True)
    cx = B.Ctx(); n = 0; skip = set() if CF.NX else {94, 115, 152}   # those three were researched in the super exclusive set
    index = []
    rows_ = sorted(cx.primary, key=cx.num.get) if CF.NX else range(1, 223)
    for i in rows_:
        if i in skip or (not CF.NX and i == 210):
            continue
        d = B.gather(cx, i); g = d["ig"]; s = g["snapshot"]; a = d["yt"] if d["ysum"] else None
        docs = [((x["d"] or "")[:10], x["caption"] or "", f"https://www.instagram.com/p/{x['shortcode']}/") for x in g["posts"]]
        if a: docs += [(u["published"][:10], u["title"], "https://www.youtube.com/watch?v=" + u["id"]) for u in a["v"]["uploads"]]
        subs = int(a["ch"]["statistics"].get("subscriberCount", 0)) if a else 0
        fol = (s or {}).get("followers") or int(re.sub(r"\D", "", d["row"]["Instagram Followers"]) or 0)
        cid = d["num"] if CF.NX else f"{i:03d}"
        rr = d["row"]
        b = {"id": cid, "name": d["name"], "team": d["team"], "city_on_roster": d["row"]["Location"] if not re.search(r"\d", d["row"]["Location"]) else "",
             "instagram": {"handle": d["handle"], "followers": fol, "bio": (s or {}).get("biography", "")},
             "youtube": {"url": d["ysum"]["channel_url"], "title": a["ch"]["snippet"]["title"], "subscribers": subs, "description": a["ch"]["snippet"].get("description", "")[:600]} if a else None,
             "mined_from_own_posts": mine(docs)}
        if CF.NX:
            num_ = lambda x: int(re.sub(r"\D", "", x or "") or 0)
            b["roster"] = {"type": rr.get("Type", ""), "instagram_url": rr["Instagram"].strip() or "NONE ON ROSTER", "instagram_followers": num_(rr["Instagram Followers"]),
                           "youtube_url": rr["YouTube"].strip() or "NONE ON ROSTER", "youtube_subscribers": num_(rr["YouTube Subscribers"])}
            fol = max(fol, b["roster"]["instagram_followers"]); subs = max(subs, b["roster"]["youtube_subscribers"])
            b["possible_duplicate_roster_rows"] = json.load(open(f"{OUT}/duplicates.json")).get(cid, [])
        json.dump(b, open(f"{OUT}/{kind}/briefs/{cid}.json", "w"), ensure_ascii=False, indent=1)
        index.append((fol + subs, cid, d["name"])); n += 1
    json.dump(sorted(index, reverse=True), open(f"{OUT}/{kind}/order.json", "w"))
    print("briefs", n, "| top", [x[2] for x in sorted(index, reverse=True)[:8]])
