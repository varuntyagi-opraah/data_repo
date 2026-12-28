"""Loads every source for the final dossiers: earlier MD versions, IG scraper DB, link pages."""
import csv, glob, json, os, re, sqlite3

import build_enriched as BE
import identity as ID
import yt_classify as YC

ROOT = ID.ROOT
OLDER = ["exclusive-creators-ready-193-files", "exclusive-creators-ready-145-files", "exclusive-creators-ready-97-files",
         "exclusive-creators-ready-49-files", "exclusive-creators-ready-22-files", "exclusive_creators 2", "exclusive_creators"]
POST_URL = re.compile(r"https?://(?:www\.)?(?:instagram\.com/(?:[\w.]+/)?(?:reel|p|tv)/|youtube\.com/(?:watch\?v=|shorts/))([\w-]+)")
EMAIL = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")

BUCKETS = [("json", r"json|structured data"), ("triples", r"triple"), ("unknown", r"unknown"), ("qa", r"q\s*&\s*a|chatbot"),
           ("sources", r"source"), ("counts", r"audit \+ counts|reconciliation"), ("safety", r"safety"),
           ("dna", r"content dna"), ("entities", r"entit"), ("collabs", r"creator.?collab|layer b"),
           ("brands", r"brand history|collaboration|paid|layer [ac]|organic mention|brand"),
           ("youtube", r"youtube|\byt\b"), ("facts", r"fact sheet|identity|location"),
           ("ig", r"performance|content audit|last.?\d+|[abc].?post|top \d|instagram|method|count")]


def bucket(heading):
    for name, rx in BUCKETS:
        if re.search(rx, heading, re.I):
            return name
    return "facts"


def split_md(text):
    """-> frontmatter, preamble, [(heading, body)] split on level-2 headings."""
    m = re.match(r"((?:#[^\n]*\n)*)---\n(.*?)\n---\n", text, re.S)
    front, body = (m.group(2), text[m.end():]) if m else ("", text)
    if not m:
        front = "\n".join(l for l in text.split("\n") if False)
    parts = re.split(r"^## +(.+)$", body, flags=re.M)
    return front, parts[0].strip(), [(parts[i].strip(), parts[i + 1].strip("\n")) for i in range(1, len(parts), 2)]


def md_tables(text):
    """Yield dict rows of every markdown table."""
    head = None
    for line in text.split("\n"):
        s = line.strip()
        if not s.startswith("|"):
            head = None
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", s.strip("|"))]
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        if head is None:
            head = [c.lower() for c in cells]
            continue
        yield dict(zip(head, cells))


def prior_ig_rows(text):
    """shortcode -> (date, brand, type, note) from the earlier research audit tables."""
    out = {}
    for r in md_tables(text):
        url = next((v for v in r.values() if "instagram.com/" in v and POST_URL.search(v)), "")
        t = next((v for k, v in r.items() if k.startswith("type") or k.startswith("classification")), "")
        t = re.match(r"\**([ABC])\b", t)
        if not url or not t:
            continue
        get = lambda *ks: next((v for k, v in r.items() if any(k.startswith(x) for x in ks)), "")
        out.setdefault(POST_URL.search(url).group(1), (get("date"), get("brand"), t.group(1),
                       get("note", "content", "evidence"), POST_URL.search(url).group(0)))
    return out


def version_files():
    """[(folder, filename, text, handle, name)] for all earlier versions."""
    out = []
    for d in OLDER:
        for f in sorted(glob.glob(glob.escape(os.path.join(ROOT, d)) + "/*.md")):
            t = open(f, encoding="utf-8").read()
            h, n = BE.dossier_facts(t)
            out.append((d, os.path.basename(f), t, h, n))
    return out


def matching_versions(row, versions):
    h, n = ID.ig_handle(row["Instagram"]), BE.norm_name(row["Creator Name"])
    out = []
    for v in versions:
        slug = BE.norm_name(re.sub(r"^creator-\d+-|\.md$", "", v[1]))
        same_name = n and (v[4].startswith(n) or (v[4] and n.startswith(v[4])) or slug == n)
        same_handle = h and (v[3] == h or slug == BE.norm_name(h))
        # shared handles in the roster: require the name to agree as well
        if (same_handle and (h not in ("ishowayuu",) or same_name)) or (same_name and not v[3]) or (same_name and not h):
            out.append(v)
    return out


class IGDB:
    def __init__(self):
        self.db = sqlite3.connect(f"file:{ID.DB}?mode=ro", uri=True)
        self.db.row_factory = sqlite3.Row

    def q(self, sql, *a):
        return [dict(r) for r in self.db.execute(sql, a)]

    def get(self, handle):
        if not handle:
            return {"snapshot": None, "posts": [], "evidence": [], "status": "NO HANDLE"}
        a = self.q("select account_id,last_status from ig_handle where username=?", handle)
        if not a or a[0]["account_id"] is None:
            return {"snapshot": None, "posts": [], "evidence": [], "status": (a[0]["last_status"] if a else None) or "NOT COLLECTED"}
        aid = a[0]["account_id"]
        posts = self.q("""select p.*, ap.relation, coalesce(p.taken_at,p.approx_date) d,
              (select likes from post_metric m where m.shortcode=p.shortcode and likes is not null order by observed_at desc limit 1) likes,
              (select comments from post_metric m where m.shortcode=p.shortcode and comments is not null order by observed_at desc limit 1) ncomments,
              (select coalesce(views,plays) from post_metric m where m.shortcode=p.shortcode and coalesce(views,plays) is not null order by observed_at desc limit 1) nviews
            from account_post ap join post p on p.shortcode=ap.shortcode where ap.account_id=?
            order by d desc""", aid)
        ev = self.q("""select e.*, coalesce(p.taken_at,p.approx_date) d, b.name brand_name, b.kind brand_kind from brand_evidence e
            join post p on p.shortcode=e.shortcode left join brand b on b.handle=e.brand_handle
            where e.account_id=? and e.review_status!='rejected' order by d desc""", aid)
        return {"snapshot": ID.ig_snapshot(handle), "posts": posts, "evidence": ev, "status": a[0]["last_status"]}


def caption_scan(post):
    """Apply the same A/B/C proof-token rules used for YouTube to one Instagram caption."""
    if post["caption"] is None:
        return None
    return YC.classify({"title": "", "description": post["caption"]}, False, [], set())


def public_blob(row, ig, ytrec, ytvideos, linkpages):
    """All text from public sources we hold for this creator; decides which emails may be shown."""
    parts = []
    h = ID.ig_handle(row["Instagram"])
    if h:
        parts += [f"{r['biography']} {r['website']} {r['bio_links_json']}" for r in
                  ig.q("select * from profile_snapshot where lower(username)=?", h)]
    parts += [(p["caption"] or "") for p in ig.get(h)["posts"]]
    if ytrec and ytrec["channel"]:
        parts.append(ytrec["channel"]["snippet"].get("description", ""))
    if ytvideos:
        parts += [u["description"] for u in ytvideos["uploads"][:200]]
    parts += [json.dumps(p) for p in linkpages]
    return "\n".join(parts).lower()
