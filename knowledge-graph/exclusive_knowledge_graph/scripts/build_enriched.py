"""Copy the 222 dossiers into ../enriched_222/ and ADD the API YouTube audit, Instagram snapshot
and cross-file check. Originals are never written. Superseded YouTube text is moved to an archive
section at the end of the copy, not removed.

  python3 yt_review_decisions.py && python3 build_enriched.py
"""
import csv, glob, json, os, re, statistics, zipfile
from collections import Counter
from datetime import date

import config as CF
import identity as ID
import yt_classify as YC

ROOT = ID.ROOT
SRC = os.path.join(ROOT, "exclusive-creators-all-222 (1)")
OUT = os.path.join(ROOT, "enriched_222")
REP = os.path.join(ROOT, "reports")
DATA = os.path.join(ROOT, "youtube_data")
NONEX = CF.OTHER_ROSTER
CHECKED = CF.TODAY
PHONE = re.compile(r"(?<![\w/=.\-])(?:\+?91[\s\-]?)?[6-9]\d{4}[\s\-]?\d{5}(?![\w/\-])")
BETTING = re.compile(r"parimatch|binomo|pocket broker|1xbet|1xaditech|1xcricepic|4rabet|melbet|ba-link\.top|"
                     r"promo ?code[^\n]{0,70}(?:first )?deposit|(?:first )?deposit[^\n]{0,50}promo ?code|"
                     r"use this [A-Z0-9]+\s+for \+100%|rummy ?circle|rummyse\.com|teen patti app|rummy earning", re.I)
RMG = re.compile(r"my11circle|winzo|ludo ?money|ludo series by mpl|#mpl app|dream11 app|download dream11", re.I)
LOAN = re.compile(r"truebalance|true balance", re.I)


def clean(s, n=None):
    s = PHONE.sub("[phone removed]", re.sub(r"\s+", " ", s or "")).replace("|", "\\|").strip()
    return s if not n or len(s) <= n else s[:n - 1] + "…"


def watch(v):
    return f"https://www.youtube.com/watch?v={v}"


def jload(*p):
    with open(os.path.join(DATA, *p), encoding="utf-8") as f:
        return json.load(f)


def norm_name(s):
    return re.sub(r"\W", "", (s or "").lower())


def dossier_facts(text):
    h = ""
    for p in (r'^instagram_handle:\s*"?@?([\w.]+)', r'^\s+instagram:\s*"?@?([\w.]+)'):
        m = re.search(p, text, re.M)
        if m:
            h = m.group(1).lower()
            break
    m = re.search(r'^(?:creator_name|name):\s*"?([^"\n]*)', text, re.M)
    return h, norm_name(m.group(1) if m else "")


def map_files(rows):
    files = {os.path.basename(f): open(f, encoding="utf-8").read() for f in sorted(glob.glob(glob.escape(SRC) + "/*.md"))}
    facts = {f: dossier_facts(t) for f, t in files.items()}
    mapping = {f: [] for f in files}
    for i, r in enumerate(rows, 1):
        h, n = ID.ig_handle(r["Instagram"]), norm_name(r["Creator Name"])
        hit = ([f for f, (fh, fn) in facts.items() if h and fh == h and fn == n]
               or [f for f, (fh, fn) in facts.items() if h and fh == h]
               or [f for f, (fh, fn) in facts.items() if n and (fn.startswith(n) or n.startswith(fn) and fn)])
        if not hit:
            raise SystemExit(f"no dossier for roster row {i} {r['Creator Name']}")
        for f in hit:
            mapping[f].append(i)
    orphan = [f for f, v in mapping.items() if not v]
    if orphan:
        raise SystemExit(f"dossiers with no roster row: {orphan}")
    return files, mapping


def table(head, body):
    return ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(map(str, r)) + " |" for r in body]


def num(d, k):
    return int(d[k]) if k in d else None


def avg(xs):
    xs = [x for x in xs if x is not None]
    return (round(sum(xs) / len(xs)), round(statistics.median(xs)), len(xs)) if xs else None


def audit(row, rec, overrides):
    ch = rec["channel"]
    v, last, older = YC.channel_audit(ch["id"], overrides)
    status, why = ID.verify(row, ch, v["uploads"])
    if v["channel_id"] and ch["snippet"]["title"] and "Data With Anurag" in ch["snippet"].get("description", ""):
        older = [o for o in older if any(p[0] != "discount/promo code" for p in o["proof"])]
    risk = []
    for n, u in enumerate(v["uploads"]):
        t = u["title"] + "\n" + u["description"] + "\n" + "\n".join(v["comments"].get(u["id"], {}).get("creator_comments", []))
        for label, rx in (("betting / binary-trading / deposit promo", BETTING), ("real-money gaming app", RMG), ("loan app", LOAN)):
            m = rx.search(t)
            if m:
                risk.append((u["published"][:10], u["id"], label, clean(m.group(0), 90), n < 30))
    return dict(ch=ch, v=v, last=last, older=older, status=status, why=why, risk=risk, method=rec["method"])


def yt_section(row, a):
    ch, v, last, older = a["ch"], a["v"], a["last"], a["older"]
    sn, st = ch["snippet"], ch["statistics"]
    handle = sn.get("customUrl", "")
    url = f"https://www.youtube.com/{handle}" if handle else f"https://www.youtube.com/channel/{ch['id']}"
    attributed = a["status"] != "UNVERIFIED"
    conf = "Verified" if a["status"].startswith("VERIFIED") else "Likely" if attributed else "Unverified"
    subs = "HIDDEN" if st.get("hiddenSubscriberCount") else st.get("subscriberCount", "UNKNOWN")
    L = [f"## YouTube - Data API Audit (checked {CHECKED})", "",
         f"> This section supersedes every earlier YouTube figure and every \"INCOMPLETE\" YouTube statement in this "
         f"file. The earlier text is kept in the archive section at the end.", "",
         f"- **Identity check:** {a['status']} - {a['why']}", f"- **Roster URL used:** {row['YouTube'].strip()}",
         f"- **Source:** YouTube Data API v3 (channels, playlistItems, videos, commentThreads), fetched {v['fetched_at'][:10]}", ""]
    facts = [("youtube_channel", clean(sn["title"])), ("youtube_handle", handle or "UNKNOWN"), ("youtube_channel_id", ch["id"]),
             ("youtube_subscribers_live (YouTube rounds this to 3 significant figures)", subs),
             ("youtube_subscribers_roster_2026_11_16 (roster, not live)", row["YouTube Subscribers"] or "blank"),
             ("youtube_total_views", st.get("viewCount", "UNKNOWN")), ("youtube_total_videos", st.get("videoCount", "UNKNOWN")),
             ("youtube_channel_created", sn.get("publishedAt", "")[:10]),
             ("channel_country_setting (not proof of residence)", sn.get("country", "NOT SET"))]
    L += table(["field", "value", "confidence", "source", "date_checked"],
               [(k, val, "Likely" if "roster" in k else conf, "roster" if "roster" in k else url,
                 "2026-11-16" if "roster" in k else CHECKED) for k, val in facts])
    desc = clean(sn.get("description"), 700)
    L += ["", f"**Channel description (public, as published):** {desc or 'EMPTY'}", ""]
    topics = [t.rsplit("/", 1)[-1].replace("_", " ") for t in ch.get("topicDetails", {}).get("topicCategories", [])]
    kw = ch.get("brandingSettings", {}).get("channel", {}).get("keywords", "")
    L += [f"- **YouTube-assigned topic categories (Likely, machine-assigned by YouTube):** {', '.join(dict.fromkeys(topics)) or 'NONE'}",
          f"- **Channel keywords (set by channel owner):** {clean(kw, 400) or 'NONE'}", ""]
    if not attributed:
        L += ["### Videos not attributed", "",
              "The channel could not be tied to this creator by an Instagram cross-link or a name match, so no video, "
              "brand deal or safety flag is attributed. **Team action:** confirm this channel belongs to the creator.", ""]
        return L, None
    c = Counter(x["type"] for x in last)
    fm = Counter(x["format"] for x in last)
    n = len(last)
    standing = sum(x["standing_only"] for x in last)
    checked_c = sum(x["comments_status"] == "checked" for x in last)
    L += [f"### Last {n} counts", "",
          f"- **youtube_last_30_A (proof token found):** {c['A']}"
          + (f" (of which {standing} rest only on a description block repeated across videos)" if standing else ""),
          f"- **youtube_last_30_B (likely commercial, no disclosure found - NOT confirmed paid):** {c['B']}",
          f"- **youtube_last_30_C (no sponsorship signal found):** {c['C']}",
          f"- **Total audited:** {n} (A+B+C = {c['A'] + c['B'] + c['C']}); formats: " + ", ".join(f"{k} {x}" for k, x in fm.items()),
          f"- **Coverage:** {n}/{n} titles and full descriptions checked; official paid-promotion flag checked on "
          f"{sum(x['details_returned'] for x in last)}/{n}; creator-written comments among the top 5 checked on "
          f"{checked_c}/{n}" + (" (rest: comments off or unavailable)." if checked_c < n else "."),
          "- **Not checked:** spoken sponsor segments and on-screen text (videos were not watched); the API does not say which comment is pinned.",
          "- **Limit:** B and C are rule-based with hand review of flagged videos. A dedicated brand review with no link or "
          "sponsor wording would show as C.", ""]
    if n:
        newest, oldest = last[0]["date"], last[-1]["date"]
        span = (date.fromisoformat(newest) - date.fromisoformat(oldest)).days
        idle = (date.fromisoformat(CHECKED) - date.fromisoformat(newest)).days
        L += ["### Performance (these videos, lifetime numbers as of check date)", "",
              f"- **Date range:** {oldest} to {newest}" + (f"; about {n / span * 7:.1f} uploads per week" if span else ""),
              f"- **Days since last upload:** {idle}" + (" - INACTIVE for 90+ days" if idle >= 90 else "")]
        for label in ["All"] + sorted(fm):
            grp = [x for x in last if label in ("All", x["format"])]
            vw, lk, cm = (avg([num(x["stats"], k) for x in grp]) for k in ("viewCount", "likeCount", "commentCount"))
            if vw:
                er = [(num(x["stats"], "likeCount") + (num(x["stats"], "commentCount") or 0), num(x["stats"], "viewCount"))
                      for x in grp if "likeCount" in x["stats"] and "viewCount" in x["stats"]]
                tv = sum(b for _, b in er)
                L.append(f"- **{label} ({len(grp)}):** avg views {vw[0]}, median views {vw[1]}"
                         + (f", avg likes {lk[0]}" if lk else "") + (f", avg comments {cm[0]}" if cm else "")
                         + (f", engagement (likes+comments)/views {sum(a_ for a_, _ in er) / tv * 100:.2f}%" if tv else ""))
        langs = Counter(x["language"] for x in last if x["language"])
        L.append("- **Audio language set on videos:** " + (", ".join(f"{k} ({x})" for k, x in langs.most_common()) +
                 f"; not set on {n - sum(langs.values())}" if langs else "UNKNOWN - not set on any of these videos"))
        L += ["", "**Top 3 by views:**", ""]
        L += [f"- {x['date']} - {num(x['stats'], 'viewCount')} views - {watch(x['id'])} - {clean(x['title'], 100)}"
              for x in sorted(last, key=lambda x: -(num(x["stats"], "viewCount") or 0))[:3]]
        L += ["", f"### YouTube Last {n} table", ""]
        body = []
        for x in last:
            brand = x.get("brand") or ("UNKNOWN BRAND" if x["type"] != "C" else "-")
            body.append((x["date"], watch(x["id"]), clean(brand), x["type"], x["format"], clean(x["title"], 90),
                         x["stats"].get("viewCount", "-"), x["stats"].get("likeCount", "-"), x["stats"].get("commentCount", "-")))
        L += table(["DATE", "VIDEO URL", "BRAND", "TYPE", "FORMAT", "TITLE", "VIEWS", "LIKES", "COMMENTS"], body)
        L += ["", "### Proof for A and B rows", ""]
        proof = [(x["date"], watch(x["id"]), x["type"], clean(x.get("brand") or "UNKNOWN BRAND"),
                  clean("; ".join(dict.fromkeys(f"{p[0]} [{p[1]}]" for p in x["proof"][:3])), 320), clean(x.get("note", ""), 160))
                 for x in last if x["type"] != "C"]
        L += table(["DATE", "URL", "TYPE", "BRAND", "PROOF TOKEN (quoted)", "REVIEW NOTE"], proof) if proof else ["No A or B rows."]
    else:
        L += ["**NO CONTENT TO AUDIT** - the channel returned no public uploads.", ""]
    L += ["", "### YouTube Historical Paid (older than the last 30)", "",
          f"- Searched {max(0, len(v['uploads']) - 30)} older uploads: paid-promotion flag and title/description proof tokens."
          + (" History was cut at 5,000 uploads." if v["history_truncated"] else ""),
          f"- **Matches:** {len(older)} (automated match, not hand-reviewed; may include the creator's own products or "
          "affiliate links). Full list: reports/youtube_historical_paid.csv", ""]
    if older:
        L += table(["DATE", "VIDEO URL", "PROOF", "TITLE"],
                   [(x["date"], watch(x["id"]), clean(f"{x['proof'][0][0]} [{x['proof'][0][1]}]", 170), clean(x["title"], 80))
                    for x in older[:25]])
        if len(older) > 25:
            L.append(f"\n_Newest 25 of {len(older)} shown._")
    L += ["", "### YouTube brand safety", ""]
    if a["risk"]:
        L += [f"Keyword matches across all {len(v['uploads'])} uploads. **A team member must open each before relying on it.**", ""]
        L += table(["DATE", "URL", "ISSUE", "MATCHED TEXT", "IN LAST 30"],
                   [(d, watch(i), lab, q, "yes" if r else "no") for d, i, lab, q, r in a["risk"][:25]])
        if len(a["risk"]) > 25:
            L.append(f"\n_Newest 25 of {len(a['risk'])} shown; full list: reports/youtube_safety_flags.csv_")
    else:
        L.append(f"No betting, binary-trading, real-money gaming or loan-app keyword in {len(v['uploads'])} titles/descriptions. "
                 "This is a text check only, NOT a safety clearance.")
    gaps = sum(x["type"] == "B" for x in last)
    L += ["", f"Disclosure gaps to confirm with creator/manager: {gaps} B video(s) in the last {n}.", "",
          "### YouTube triples", ""]
    name = row["Creator Name"].strip()
    T = [("has YouTube channel", url, conf), ("has YouTube channel ID", ch["id"], conf),
         ("has YouTube subscribers (live, rounded by YouTube)", subs, conf), ("has YouTube total views", st.get("viewCount"), conf),
         ("has YouTube total videos", st.get("videoCount"), conf), ("youtube_last_30_A", c["A"], conf),
         ("youtube_last_30_B", c["B"], "Likely"), ("youtube_last_30_C", c["C"], "Likely"),
         ("youtube_historical_paid_matches", len(older), "Likely")]
    T += [("has YouTube topic category", t, "Likely") for t in dict.fromkeys(topics)]
    for b in dict.fromkeys(x["brand"] for x in last if x["type"] == "A" and x.get("brand") and "UNKNOWN" not in x["brand"]):
        T.append(("has disclosed commercial YouTube video for", b, conf))
    L += [f"- ({name}, {p}, {o}) - {cf} - {url} - {CHECKED}" for p, o, cf in T]
    summary = {"identity": a["status"], "channel_url": url, "channel_id": ch["id"], "subscribers_live": subs,
               "total_views": st.get("viewCount"), "total_videos": st.get("videoCount"), "audited": n,
               "A": c["A"], "B": c["B"], "C": c["C"], "historical_paid_matches": len(older),
               "brands_disclosed_last30": list(dict.fromkeys(x["brand"] for x in last if x["type"] == "A" and x.get("brand") and "UNKNOWN" not in x["brand"])),
               "safety_keyword_matches": len(a["risk"]), "checked": CHECKED, "spoken_segments_checked": False}
    return L, summary


def ig_section(rows, idx):
    out = []
    seen = set()
    for i in idx:
        h = ID.ig_handle(rows[i - 1]["Instagram"])
        s = ID.ig_snapshot(h)
        if not s or h in seen:
            continue
        seen.add(h)
        d = s["observed_at"][:10]
        u = f"https://www.instagram.com/{h}/"
        vals = [("instagram_followers_exact", s["followers"]), ("instagram_following", s["following"]),
                ("instagram_media_count", s["media_count"]), ("instagram_full_name", clean(s["full_name"]) or "NOT RETURNED"),
                ("instagram_bio", clean(s["biography"]) or "EMPTY / NOT RETURNED"), ("instagram_website", clean(s["website"]) or "NOT RETURNED"),
                ("instagram_verified_badge", {1: "yes", 0: "no"}.get(s["is_verified"], "NOT RETURNED"))]
        out += [f"## Instagram - Exact Profile Snapshot ({d})", "",
                "Earlier follower figures in this file may be rounded. These are exact values from the local scraper "
                f"database, observed {d} (older than any 2026-11-26 live check).", ""]
        out += table(["field", "value", "confidence", "source", "date_checked"],
                     [(k, "NOT RETURNED" if v is None else v, "Verified", u, d) for k, v in vals]) + [""]
    return out


def crossfile_section(rows, idx, nonex):
    out = [f"## Cross-file Check - {CF.OTHER_LABEL} ({CHECKED})", "",
           f"Replaces the earlier \"file not provided\" note. Source: {CF.OTHER_LABEL} dated 2026-11-16 (local file).", ""]
    found = False
    for i in idx[:1]:
        r = rows[i - 1]
        h, n = ID.ig_handle(r["Instagram"]), norm_name(r["Creator Name"])
        for m in nonex:
            ih = h and ID.ig_handle(m["Instagram"]) == h
            nm = n and norm_name(m["Creator Name"]) == n
            if ih or nm:
                found = True
                out.append(f"- Also in that file as **{clean(m['Creator Name'])}** (type: {m.get('Type') or 'unknown'}) - match on "
                           + (" and ".join(x for x, y in (("Instagram handle", ih), ("name", nm)) if y))
                           + ("" if ih else " only; may be a different person") + ". No second dossier created.")
    if not found:
        out.append("- No match by Instagram handle or exact name.")
    return out + [""]


def yaml_set(front, key, value):
    line = f'{key}: {json.dumps(value, ensure_ascii=False)}'
    pat = re.compile(rf"^{key}:.*$", re.M)
    return pat.sub(lambda _: line, front, 1) if pat.search(front) else front.rstrip("\n") + "\n" + line


def merge(text, ytl, summary, extra):
    archive = []
    m = re.match(r"(?:(?:#[^\n]*\n)*)?---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise ValueError("no frontmatter")
    front, body = m.group(1), text[m.end():]
    if ytl:
        old = re.findall(r"^youtube_\w+:.*$", front, re.M)
        sec = re.search(r"^## YouTube - Full Rule Applied.*?(?=^## |\Z)", body, re.M | re.S)
        if old:
            archive += ["### Earlier frontmatter values", "", "```yaml", *old, "```", ""]
        if sec:
            archive += ["### Earlier YouTube section", "", re.sub(r"^## ", "#### ", sec.group(0).rstrip(), flags=re.M), ""]
            body = body[:sec.start()] + body[sec.end():]
        if summary:
            for k, val in (("youtube_audit", "AUDITED - API titles/descriptions/paid flag; spoken segments not checked"),
                           ("youtube_handle", summary["channel_url"]), ("youtube_subscribers_live", summary["subscribers_live"]),
                           ("youtube_last_30_A", summary["A"]), ("youtube_last_30_B", summary["B"]),
                           ("youtube_last_30_C", summary["C"]), ("youtube_identity", summary["identity"]),
                           ("youtube_checked", CHECKED)):
                front = yaml_set(front, k, val)

            def json_fix(mm):
                blk = re.sub(r'"(youtube_\w+|youtube)"(\s*:)', r'"superseded_\1"\2', mm.group(2))
                new = json.dumps(summary, ensure_ascii=False)
                blk = re.sub(r"^\s*\{", lambda _: '{\n  "youtube_api_audit": ' + new + ",", blk, 1)
                return mm.group(1) + blk + mm.group(3)

            body = re.sub(r"(```json\n)(.*?)(\n```)", json_fix, body, 1, re.S)
        else:
            front = yaml_set(front, "youtube_audit", ytl[0])
            ytl = ytl[1]
        body = re.sub(r"^(- \([^\n]*(?:YouTube|YOUTUBE)[^\n]*)$", rf"\1 [SUPERSEDED {CHECKED} - see YouTube - Data API Audit]",
                      body, flags=re.M)
    add = (ytl or []) + [""] + extra
    pos = re.search(r"^## (?:\d+\. )?(?:Creator Collabs|LAST 30|Brand History|Triples)", body, re.M)
    cut = pos.start() if pos else 0
    body = body[:cut] + "\n".join(add).rstrip() + "\n\n" + body[cut:]
    if archive:
        body = body.rstrip() + f"\n\n## Archive - superseded YouTube text (kept, do not use)\n\n" + "\n".join(archive)
    head = text[:m.start(1) - 4]
    return head + "---\n" + front.rstrip() + "\n---\n" + body.rstrip() + "\n"


def write_csv(name, head, rows):
    with open(os.path.join(REP, name), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(rows)


def main():
    with open(ID.ROSTER, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    with open(NONEX, encoding="utf-8-sig") as f:
        nonex = list(csv.DictReader(f))
    overrides = YC.load_overrides()
    files, mapping = map_files(rows)
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(REP, exist_ok=True)
    ch_rows, last_rows, hist_rows, risk_rows, gaps, cands = [], [], [], [], [], []
    for fname, text in files.items():
        idx = mapping[fname]
        ytrows = [i for i in idx if rows[i - 1]["YouTube"].strip()]
        ytl, summary, state, a = None, None, "NO ROSTER YOUTUBE URL", None
        if ytrows:
            i = ytrows[0]
            row = rows[i - 1]
            rec = jload("channels", f"row-{i:03d}.json")
            if rec["channel"]:
                a = audit(row, rec, overrides)
                ytl, summary = yt_section(row, a)
                state = "AUDITED" if summary else "UNVERIFIED CHANNEL"
                if not summary:
                    ytl = ("UNVERIFIED / IDENTITY CONFLICT - videos not attributed", ytl)
            else:
                state = "ROSTER URL DOES NOT RESOLVE"
                ytl = ("UNKNOWN - roster URL does not resolve",
                       [f"## YouTube - Data API Check ({CHECKED})", "",
                        f"- Roster URL {row['YouTube'].strip()} returned no channel from the YouTube Data API.",
                        "- No channel or video is attributed. **Team action:** get the correct URL from the creator.", ""])
        extra = ig_section(rows, idx) + crossfile_section(rows, idx, nonex)
        with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
            f.write(merge(text, ytl, summary, extra))
        r = rows[idx[0] - 1]
        base = [fname, ";".join(map(str, idx)), r["Creator Name"], r["Team"]]
        if a:
            st = a["ch"]["statistics"]
            ch_rows.append(base + [a["status"], a["why"], a["ch"]["snippet"].get("customUrl", ""), a["ch"]["id"],
                                   r["YouTube Subscribers"], st.get("subscriberCount"), st.get("viewCount"), st.get("videoCount"),
                                   *([summary[k] for k in ("A", "B", "C", "historical_paid_matches", "safety_keyword_matches")]
                                     if summary else [""] * 5)])
        if summary:
            last_rows += [base + [x["date"], watch(x["id"]), x.get("brand", ""), x["type"], x["format"], clean(x["title"]),
                                  x["stats"].get("viewCount"), x["stats"].get("likeCount"), x["stats"].get("commentCount")]
                          for x in a["last"]]
            hist_rows += [base + [x["date"], watch(x["id"]), x["proof"][0][0], clean(x["proof"][0][1]), clean(x["title"])]
                          for x in a["older"]]
            risk_rows += [base + [d, watch(i_), lab, q, "yes" if lr else "no"] for d, i_, lab, q, lr in a["risk"]]
        # gap report
        h = ID.ig_handle(r["Instagram"])
        low = text.lower()
        mm = re.search(r"total=(\d+)", text)
        loc = re.search(r'^location_city:\s*"?([^"\n]*)', text, re.M)
        issues = []
        if state != "AUDITED":
            issues.append("YouTube: " + state)
        if not h:
            issues.append("no Instagram handle in roster")
        elif not ID.ig_snapshot(h):
            issues.append("no exact Instagram snapshot (followers may be rounded or unknown)")
        if mm and int(mm.group(1)) < 30:
            issues.append(f"only {mm.group(1)} Instagram posts audited (check whether the account has more)")
        if loc and re.match(r"(?i)\s*(unknown|not found|)\s*$", loc.group(1)):
            issues.append("city unknown")
        if not r["Categories"].strip() and not r["Creator Category"].strip():
            issues.append("roster has no category")
        leak = [lab for lab, k in (("creator email", "Email"), ("phone", "Phone"), ("vendor code", "Vendor Code"),
                                   ("exec email", "Exec POC Email")) for i in idx
                if rows[i - 1][k].strip() and rows[i - 1][k].strip().lower() in low]
        if leak:
            issues.append("REVIEW: roster " + ", ".join(dict.fromkeys(leak)) + " appears in dossier (may be internal)")
        dup = [o for o, ids in mapping.items() if o != fname and set(ids) & set(idx)]
        if dup:
            issues.append("same roster row also covered by " + ", ".join(dup))
        if len(idx) > 1:
            issues.append("covers roster rows " + ", ".join(map(str, idx)))
        num_ = int(re.search(r"creator-(\d+)", fname).group(1))
        if num_ not in idx:
            issues.append(f"file number {num_} differs from roster row {idx[0]}")
        gaps.append(base + [state, len(issues), "; ".join(issues)])
        if state in ("NO ROSTER YOUTUBE URL", "ROSTER URL DOES NOT RESOLVE") and h:
            s = ID.ig_snapshot(h)
            if s:
                for u in dict.fromkeys(re.findall(r"(?:youtube\.com|youtu\.be)/[^\s\"',\\\]]+",
                                                  f"{s['biography']} {s['website']} {s['bio_links_json']}")):
                    cands.append(base + [state, u, f"link on Instagram profile @{h}, observed {s['observed_at'][:10]}"])
            for m in nonex:
                if ID.ig_handle(m["Instagram"]) == h and m["YouTube"].strip():
                    cands.append(base + [state, m["YouTube"].strip(), "non-exclusive roster row with same Instagram handle"])
    B = ["file", "roster_rows", "creator", "team"]
    write_csv("youtube_channels.csv", B + ["identity", "identity_evidence", "handle", "channel_id", "subs_roster", "subs_live",
              "total_views", "total_videos", "A", "B", "C", "historical_paid_matches", "safety_keyword_matches"], ch_rows)
    write_csv("youtube_last30.csv", B + ["date", "url", "brand", "type", "format", "title", "views", "likes", "comments"], last_rows)
    write_csv("youtube_historical_paid.csv", B + ["date", "url", "proof_kind", "proof_text", "title"], hist_rows)
    write_csv("youtube_safety_flags.csv", B + ["date", "url", "issue", "matched_text", "in_last_30"], risk_rows)
    write_csv("missing_info.csv", B + ["youtube_state", "issue_count", "issues"], gaps)
    write_csv("youtube_candidates_to_confirm.csv", B + ["youtube_state", "candidate_url", "where_found"], cands)
    z = os.path.join(ROOT, "exclusive-creators-222-enriched.zip")
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(files):
            zf.write(os.path.join(OUT, f), f)
    print("dossiers", len(files), "| zip entries", len(zipfile.ZipFile(z).namelist()))
    print("youtube states", Counter(g[4] for g in gaps))
    print("channels", len(ch_rows), "last30", len(last_rows), Counter(x[7] for x in last_rows), "historical", len(hist_rows),
          "risk", len(risk_rows), "candidates", len(cands))
    c = Counter()
    for g in gaps:
        for s in g[6].split("; "):
            c[re.sub(r"\d+", "N", s)[:70]] += 1
    print(c.most_common(14))


if __name__ == "__main__":
    main()
