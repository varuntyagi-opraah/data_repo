"""Build ../knowledge_graph/ from ../web_data/records.json (written by build_final.py).

  python3 build_final.py && python3 build_graph.py
"""
import csv, json, os, re, shutil, zipfile
from collections import Counter, defaultdict
from xml.sax.saxutils import escape, quoteattr

import build_enriched as BE
import config as CF
import identity as ID

ROOT = ID.ROOT
OUT = os.path.join(ROOT, "knowledge_graph")
TODAY = CF.TODAY
CITY = {"new delhi": "Delhi", "delhi ncr": "Delhi", "ncr": "Delhi", "bangalore": "Bengaluru", "banglore": "Bengaluru",
        "gurgaon": "Gurugram", "bombay": "Mumbai", "greater noida": "Greater Noida", "greaternoida": "Greater Noida"}
ALIASES = [(c, re.compile(r, re.I)) for c, r in (l.rstrip("\n").split("|", 1) for l in
           open(os.path.join(CF.SCRIPTS, "brand_aliases.txt"), encoding="utf-8") if not l.startswith("#"))]
NOT_BRAND = re.compile(r"unknown|unnamed|unnammed|no single|no retailer|not named|generic|^[-–—]?$|^none|^n/?a$|own[ -](?:brand|product)|multi|^theat(?:er|re)s?$", re.I)


def brand_names(raw):
    """'Lenovo / AMD / NVIDIA (x)' -> canonical names. Unnamed or generic products give nothing."""
    s = re.sub(r"[*`]", "", raw or "").strip()
    if not s or NOT_BRAND.search(s):
        return []
    s = re.sub(r"\s*\([^)]*\)", "", s).strip() or s
    whole = next((c for c, rx in ALIASES if rx.match(s)), None)
    if whole:
        return [whole]
    out = []
    for part in re.split(r"\s+/\s+", s):
        part = part.strip(" @.,;:")
        if len(part) < 2 or NOT_BRAND.search(part):
            continue
        out.append(next((c for c, rx in ALIASES if rx.match(part)), part))
    return out


slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


class Graph:
    def __init__(self):
        self.nodes, self.edges = {}, {}

    def node(self, id_, type_, label, **props):
        n = self.nodes.setdefault(id_, {"id": id_, "type": type_, "label": label})
        for k, v in props.items():
            if v not in (None, "", [], "UNKNOWN") and k not in n:
                n[k] = v
        return id_

    def edge(self, s, rel, t, conf, basis, url="", date_=""):
        e = self.edges.get((s, rel, t))
        if not e:
            e = self.edges[(s, rel, t)] = {"source": s, "relation": rel, "target": t, "confidence": conf, "basis": [],
                                          "count": 0, "first_date": "", "latest_date": "", "evidence_urls": []}
        if conf == "Verified":
            e["confidence"] = "Verified"
        if basis not in e["basis"]:
            e["basis"].append(basis)
        if url and url not in e["evidence_urls"]:
            e["evidence_urls"].append(url)
            e["count"] += 1
        d = date_ if re.match(r"\d{4}-\d\d-\d\d", date_ or "") else ""
        if d:
            d = d[:10]
            e["first_date"] = min(filter(None, [e["first_date"], d]))
            e["latest_date"] = max(e["latest_date"], d)


def main():
    R = json.load(open(os.path.join(ROOT, "web_data", "records.json"), encoding="utf-8"))
    roster = list(csv.DictReader(open(ID.ROSTER, encoding="utf-8-sig")))
    internal = {e.lower() for r in roster for k in ("Email", "Exec POC Email") for e in re.findall(r"\S+@\S+\.\w+", r[k])}

    def text(s, n=240):
        s = re.sub(r"[\w.+\-]+@[\w.\-]+\.\w+", lambda m: "[email]" if m.group(0).lower() in internal else m.group(0), s or "")
        s = BE.clean(re.sub(r"wa\.me/\d{10,13}", "wa.me/[phone removed]", s), n)
        return s.replace("\\|", "|")

    G = Graph()
    cid = {}  # roster row -> node id; row 210 is the same person as row 131
    for r in R:
        cid[r["i"]] = "creator:131" if not CF.NX and r["i"] == 210 else f"creator:{r['num'].lower()}"
    by_handle = {r["handle"]: cid[r["i"]] for r in R if r["handle"] and r["handle"] != "ishowayuu"}
    by_yt = {}
    for r in R:
        if r["ysum"]:
            h = r["ysum"]["channel_url"].rstrip("/").rsplit("/", 1)[-1].lstrip("@").lower()
            by_yt[h] = cid[r["i"]]

    brand_label = {}

    def brand(name):
        k = slug(name) or name.lower()
        brand_label.setdefault(k, name)
        return G.node("brand:" + k, "Brand", brand_label[k])

    def account(handle, platform):
        h = handle.lower().lstrip("@")
        known = by_handle.get(h) if platform == "instagram" else by_yt.get(h) or by_handle.get(h)
        return known or G.node(f"account:{platform}:{h}", "ExternalAccount", "@" + h, platform=platform)

    for r in R:
        if not CF.NX and r["i"] == 210:
            continue
        f, c = r["front"], cid[r["i"]]
        G.node(c, "Creator", r["name"], creator_number=f["creator_number"], roster_rows="131,210" if not CF.NX and r["i"] == 131 else str(r["i"]), roster_type=r["rtype"],
               dossier=f"../creators_final/{r['file']}", summary=text(r["summary"], 900), instagram=f["instagram_url"],
               youtube=f["youtube_url"], youtube_status=f["youtube_status"],
               ig_followers_live=f["instagram_followers_live"], ig_followers_live_date=f["instagram_followers_live_date"],
               ig_followers_roster=f["instagram_followers_roster"], yt_subscribers_live=f["youtube_subscribers_live"],
               yt_subscribers_roster=f["youtube_subscribers_roster"], public_contact=r["contacts"],
               yt_older_proof_matches=len(r["yt_older"]), content_assessed=r["assessed"])
        for x in (r.get("wrapped_ig_2026") or {}).get("accounts", []):       # 2026 OP Wrapped (Apify, team reel list)
            w = r["wrapped_ig_2026"]
            nid = G.node(f"ig2026:{x['handle']}", "InstagramReels2026", "@" + x["handle"], url=f"https://www.instagram.com/{x['handle']}/",
                         since=w["since"], fetched=w["fetched"], **{k: v for k, v in x.items() if k != "handle"})
            G.edge(c, "HAS_INSTAGRAM_2026_REEL_VIEWS", nid, "Likely", w["source"], f"https://www.instagram.com/{x['handle']}/", w["fetched"])
        for u in (r.get("wrapped_ig_2026") or {}).get("paid_partnership_reels", []):
            pid = G.node(f"igpaid:{u.rstrip('/').rsplit('/', 1)[-1]}", "Content", u, url=u, paid_partnership_label=True)
            G.edge(c, "POSTED_PAID_PARTNERSHIP_REEL", pid, "Likely", "Instagram paid-partnership label (Apify)", u, (r.get("wrapped_ig_2026") or {}).get("fetched", ""))
        for x in (r.get("wrapped_yt_2026") or {}).get("channels", []):        # 2026 OP Wrapped (official YouTube API)
            w = r["wrapped_yt_2026"]
            nid = G.node(f"yt2026:{x['url'].rsplit('/', 1)[-1]}", "YouTubeChannel2026", x["channel"], url=x["url"],
                         since=w["since"], fetched=w["fetched"], **{k: v for k, v in x.items() if k not in ("channel", "url", "shared_with")})
            G.edge(c, "HAS_YOUTUBE_2026_VIEWS", nid, "Verified", "official YouTube Data API", x["url"], w["fetched"])
        for k_, t_, rel_ in (("achievements", "Achievement", "ACHIEVED"), ("controversies", "Controversy", "INVOLVED_IN"),
                             ("family", "FamilyFact", "FAMILY"), ("brand_press", "PressDeal", "PRESS_REPORTED_DEAL")):
            for n_, row in enumerate((r.get("research") or {}).get(k_) or []):
                nid = G.node(f"{k_}:{r['num'].lower()}:{n_}", t_, text(row[1], 300), date=row[0])
                G.edge(c, rel_, nid, row[2], row[3], row[4], row[0])
        if r["team"] != "UNKNOWN":
            G.edge(c, "ON_TEAM", G.node("team:" + slug(r["team"]), "Team", r["team"]), "Likely", "roster")
        for x in f["categories"]:
            if x != "UNKNOWN":
                G.edge(c, "IN_CATEGORY", G.node("category:" + slug(x), "Category", x), r["cat_conf"], "category rules / review")
        for x in f["tags"]:
            if x != "UNKNOWN":
                G.edge(c, "HAS_TAG", G.node("tag:" + slug(x), "Tag", x), r["cat_conf"], "category rules / review")
        if f["city"] != "UNKNOWN":
            city = CITY.get(f["city"].lower(), f["city"].title() if f["city"].islower() else f["city"])
            G.edge(c, "BASED_IN", G.node("city:" + slug(city), "City", city), "Verified" if r["city_bio"] else "Likely",
                   "public bio" if r["city_bio"] else "roster")
        if f["state_or_region"] != "UNKNOWN":
            G.edge(c, "FROM_STATE_OR_REGION", G.node("state:" + slug(f["state_or_region"]), "StateOrRegion", f["state_or_region"]),
                   "Likely", "roster")
        for h, src in r["managers"]:
            m = G.node("manager:" + h.lower(), "Manager", h.lower())
            G.edge(c, "MANAGED_BY", m, "Likely" if "earlier" in src else "Verified", src)
        for h, n in r["hashtags"]:
            if n >= 3:
                G.edge(c, "USES_HASHTAG", G.node("hashtag:" + h, "Hashtag", "#" + h), "Verified", "own Instagram captions")
        for t in r["topics"]:
            G.edge(c, "YOUTUBE_TOPIC", G.node("topic:" + slug(t), "YouTubeTopic", t), "Likely", "assigned by YouTube")
        for dt, platform, issue, match, url in r["flags"]:
            G.edge(c, "HAS_SAFETY_KEYWORD", G.node("safety:" + slug(issue), "SafetyIssue", issue), "Unverified",
                   "keyword match; open the post before relying on it", url, dt)
        for x in set(f["disclosed_brands"]):
            pass

        def content(kid, url, platform, date_, title, type_=None, **p):
            G.node(kid, "Content", text(title, 160) or url, platform=platform, url=url, date=(date_ or "")[:10], **p)
            if type_ and "audit_type" not in G.nodes[kid]:
                G.nodes[kid]["audit_type"] = type_
            G.edge(c, "POSTED", kid, "Likely" if platform == "instagram" else "Verified", platform, url, date_)
            return kid

        # content: scraper posts, earlier audit rows, YouTube
        for code, dt, url, t, br, proof, prior, cap in r["scan"]:
            content("ig:" + code, url, "instagram", dt, cap, t, caption_scan=t, earlier_audit=prior, proof=proof)
        for code, dt, br, t, note, url in r["prior"]:
            k = content("ig:" + code, url, "instagram", dt, note, t, earlier_audit=t)
        for vid, dt, title, t, br, fmt, nviews in r["yt_last"]:
            content("yt:" + vid, BE.watch(vid), "youtube", dt, title, t, format=fmt, views=nviews)
        for vid, dt, title, proof in r["yt_older"]:
            content("yt:" + vid, BE.watch(vid), "youtube", dt, title, None, older_proof_match=proof)
        # promotions
        for dt, platform, raw, t, basis, url in r["brands"]:
            m = re.search(r"(?:reel|p|tv|shorts)/([\w-]+)|v=([\w-]+)", url)
            kid = ("yt:" if platform == "YouTube" else "ig:") + (m.group(1) or m.group(2)) if m else None
            for name in brand_names(raw):
                b = brand(name)
                rel = "DISCLOSED_PROMOTION" if t == "A" else "LIKELY_PROMOTION"
                why = ("YouTube API proof token" if platform == "YouTube" else
                       "earlier research audit" if basis.startswith("research") else "Instagram caption proof token")
                conf = "Verified" if platform == "YouTube" and t == "A" else "Likely"
                G.edge(c, rel, b, conf, why, url, dt)
                if kid in G.nodes:
                    G.edge(kid, "PROMOTES" if t == "A" else "LIKELY_PROMOTES", b, conf, why, url, dt)
        for code, dt, handle, bname, kind, how, ev in r["evidence"]:
            url = f"https://www.instagram.com/p/{code}/"
            if kind == "brand":
                for name in brand_names(bname or "@" + handle) or []:
                    b = brand(name)
                    G.nodes[b].setdefault("instagram_handle", "@" + handle.lstrip("#"))
                    rel = {"collaboration_disclosed": "DISCLOSED_PROMOTION", "coauthor": "CO_POSTED_WITH_BRAND",
                           "collab_post_owned_by_brand": "CO_POSTED_WITH_BRAND",
                           "product_integration": "LIKELY_PROMOTION"}.get(how, "TAGGED_OR_MENTIONED")
                    G.edge(c, rel, b, "Likely", "scraper rule: " + how, url, dt)
            elif how == "creator_collab" and not handle.startswith("#"):
                a = account(handle, "instagram")
                if a != c:
                    G.edge(c, "COLLABORATED_WITH", a, "Likely", "scraper rule: creator_collab", url, dt)
        for h, uses in r["collab"].items():
            a = account(h, "instagram")
            if a != c:
                for dt, url in uses:
                    G.edge(c, "COLLABORATED_WITH", a, "Verified", "Instagram co-author", url, dt)
        for h, uses in r["yt_mentions"].items():
            a = account(h, "youtube")
            if a != c:
                for dt, url in uses:
                    G.edge(c, "MENTIONED_IN_VIDEO_TITLE", a, "Likely", "YouTube title", url, dt)

    nodes = list(G.nodes.values())
    edges = list(G.edges.values())
    assert all(e["source"] in G.nodes and e["target"] in G.nodes for e in edges), "dangling edge"
    os.makedirs(OUT, exist_ok=True)
    meta = {"generated": TODAY, "node_types": Counter(n["type"] for n in nodes), "relations": Counter(e["relation"] for e in edges)}
    json.dump({"meta": meta, "nodes": nodes, "edges": edges}, open(os.path.join(OUT, "graph.json"), "w", encoding="utf-8"),
              ensure_ascii=False)
    flat = lambda v: "; ".join(map(str, v)) if isinstance(v, list) else v
    for name, rows in (("nodes.csv", nodes), ("edges.csv", edges)):
        cols = list(dict.fromkeys(k for x in rows for k in x))
        with open(os.path.join(OUT, name), "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, cols)
            w.writeheader()
            w.writerows({k: flat(v) for k, v in x.items()} for x in rows)
    xml = lambda v: escape(re.sub(r"[^\t\n\r\x20-퟿-�\U00010000-\U0010ffff]", "", str(flat(v))))
    with open(os.path.join(OUT, "graph.graphml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<graphml xmlns="http://graphml.graphdrawing.org/xmlns">\n')
        keys = {}
        for kind, rows, skip in (("node", nodes, {"id"}), ("edge", edges, {"source", "target"})):
            for k in dict.fromkeys(k for x in rows for k in x if k not in skip):
                keys[(kind, k)] = f"{kind[0]}_{k}"
                f.write(f'<key id="{kind[0]}_{k}" for="{kind}" attr.name="{k}" attr.type="string"/>\n')
        f.write('<graph edgedefault="directed">\n')
        data = lambda kind, x, skip: "".join(f'<data key="{keys[(kind, k)]}">{xml(v)}</data>' for k, v in x.items() if k not in skip)
        for n in nodes:
            f.write(f'<node id={quoteattr(n["id"])}>{data("node", n, {"id"})}</node>\n')
        for e in edges:
            f.write(f'<edge source={quoteattr(e["source"])} target={quoteattr(e["target"])}>{data("edge", e, {"source", "target"})}</edge>\n')
        f.write("</graph>\n</graphml>\n")
    views(G, nodes, edges, meta)
    z = os.path.join(ROOT, "knowledge_graph.zip")
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for folder in ("knowledge_graph", "creators_final"):
            for fn in sorted(os.listdir(os.path.join(ROOT, folder))):
                if not fn.startswith("."):
                    zf.write(os.path.join(ROOT, folder, fn), f"{folder}/{fn}")
    print("nodes", len(nodes), dict(meta["node_types"]))
    print("edges", len(edges), dict(meta["relations"]))
    print("zip entries", len(zipfile.ZipFile(z).namelist()))


def views(G, nodes, edges, meta):
    """Plain Markdown views of the graph so an LLM can answer questions without loading graph.json."""
    N = G.nodes
    table = lambda head, rows: BE.table(head, [[BE.clean(str(c)) or "-" for c in r] for r in rows])

    def write(name, title, intro, body):
        open(os.path.join(OUT, name), "w", encoding="utf-8").write("\n".join([f"# {title}", "", intro, ""] + body) + "\n")

    def who(i):
        n = N[i]
        return f"{n['label']} ({n['creator_number']})" if n["type"] == "Creator" else n["label"]

    into = defaultdict(list)
    for e in edges:
        into[e["target"]].append(e)
    # brands
    body, summary = [], []
    brands = sorted((n for n in nodes if n["type"] == "Brand"), key=lambda n: n["label"].lower())
    for b in brands:
        es = [e for e in into[b["id"]] if N[e["source"]]["type"] == "Creator"]
        if not es:
            continue
        cnt = Counter(e["relation"] for e in es)
        body += [f"## {b['label']}", ""] + table(["creator", "relation", "confidence", "posts", "latest", "evidence"],
                 [(who(e["source"]), e["relation"], e["confidence"], e["count"], e["latest_date"],
                   e["evidence_urls"][-1] if e["evidence_urls"] else "") for e in sorted(es, key=lambda e: e["relation"])]) + [""]
        summary.append((b["label"], len({e["source"] for e in es if e["relation"] == "DISCLOSED_PROMOTION"}),
                        len({e["source"] for e in es if e["relation"] == "LIKELY_PROMOTION"}), len({e["source"] for e in es})))
    summary.sort(key=lambda r: (-r[1], -r[3], r[0].lower()))
    note = ("DISCLOSED_PROMOTION = proof token in the creator's own post. LIKELY_PROMOTION = no disclosure; never call it paid. "
            "CO_POSTED_WITH_BRAND and TAGGED_OR_MENTIONED are not proof of payment. Brand names are normalised "
            "automatically; some entries are products, tools or events.")
    write("brands.md", "Brands -> Creators", note, ["## Overview", ""] + table(
        ["brand", "creators disclosed", "creators likely", "creators any link"], summary) + [""] + body)
    for fname, title, rel in (("categories.md", "Categories -> Creators", "IN_CATEGORY"), ("cities.md", "Cities -> Creators", "BASED_IN"),
                              ("teams.md", "Teams -> Creators", "ON_TEAM")):
        groups = defaultdict(list)
        for e in edges:
            if e["relation"] == rel:
                groups[e["target"]].append(e)
        body = []
        for t, es in sorted(groups.items(), key=lambda x: (-len(x[1]), N[x[0]]["label"])):
            body += [f"## {N[t]['label']} ({len(es)})", ""] + table(
                ["creator", "IG followers (live)", "IG followers (roster)", "YT subscribers (live)", "confidence", "dossier"],
                [(who(e["source"]), *(N[e["source"]].get(k, "-") for k in ("ig_followers_live", "ig_followers_roster", "yt_subscribers_live")),
                  e["confidence"], N[e["source"]]["dossier"]) for e in sorted(es, key=lambda e: e["source"])]) + [""]
        write(fname, title, "Confidence applies to the link. City and team come mainly from the roster.", body)
    rows = [(who(e["source"]), e["relation"], who(e["target"]), e["confidence"], e["count"], e["latest_date"],
             e["evidence_urls"][-1] if e["evidence_urls"] else "") for e in edges
            if e["relation"] in ("COLLABORATED_WITH", "MENTIONED_IN_VIDEO_TITLE")]
    both = [r for r in rows if re.search(r"\((?:NX-(?:S-)?)?\d{3,}\)$", r[2])]
    head = ["creator", "relation", "with", "confidence", "posts", "latest", "evidence"]
    write("collaborations.md", "Collaborations", "An external account may be a brand or media page.",
          [f"## Between {CF.SET_LABEL} creators", ""] + table(head, sorted(both)) + ["", "## With external accounts", ""] +
          table(head, sorted(r for r in rows if r not in both)))
    flags = [(who(e["source"]), N[e["target"]]["label"], e["count"], e["latest_date"], e["evidence_urls"][-1] if e["evidence_urls"] else "")
             for e in edges if e["relation"] == "HAS_SAFETY_KEYWORD"]
    write("safety.md", "Safety Keyword Matches", "Text matches only, not reviewed. Absence from this list is NOT a safety clearance.",
          table(["creator", "issue", "posts", "latest", "example"], sorted(flags, key=lambda r: (r[1], r[0]))))
    write("README.md", f"Opraah {CF.SET_LABEL} Creator Knowledge Graph", f"Generated {TODAY}. Internal use: contains roster-derived team and city data.", [
        "## How an LLM should use this",
        "1. Question about one creator: open `../creators_final/INDEX.md`, then that creator's file.",
        "2. Question across creators: use `brands.md`, `categories.md`, `cities.md`, `teams.md`, `collaborations.md` or `safety.md`.",
        "3. Graph tools: load `graph.json` (nodes + edges), `nodes.csv` / `edges.csv`, or `graph.graphml` (Gephi, Neo4j import).",
        "4. Answer only from these files. State the confidence. If something is absent, say it is unknown.", "",
        "## Node types", "", *table(["type", "count"], meta["node_types"].most_common()), "",
        "## Relations", "", *table(["relation", "count"], meta["relations"].most_common()), "",
        "Every edge has: confidence, basis, count of evidence posts, first and latest date, evidence URLs.", "",
        "## Confidence", "- Verified: the creator's own post or live profile.", "- Likely: roster, content review, rule-based or earlier research audit.",
        "- Unverified: keyword match not yet reviewed.", "",
        "## Limits", *([f"- Covers only the {sum(n['type'] == 'Creator' for n in nodes)} creators whose batch files have been received.",
           "- Categories come from keyword rules and new Instagram captions are not hand-reviewed."] if CF.NX else
          ["- Roster rows 131 and 210 are one creator node. Rows 164 and 216 share an Instagram URL; the team must confirm."]),
        "- Videos were not watched; spoken sponsorships are missed.", "- Audience demographics are unknown.",
        "- A missing edge means not found in the content checked, not that it never happened.",
        "- Earlier research audit rows were carried over and not re-verified."])


if __name__ == "__main__":
    main()
