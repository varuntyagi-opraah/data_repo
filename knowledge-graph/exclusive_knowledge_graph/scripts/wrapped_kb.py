"""2026 OP Wrapped metrics for the dossiers and the master table.

Reads the CSVs written by wrapped_yt.py (YouTube, official API) from ~/Downloads/opraah_data/wrapped_2026/.
Matched to a dossier by the roster vendor code. Missing files simply mean no section.
"""
import csv, os

DIR = os.path.join(os.path.expanduser("~/Downloads"), "opraah_data", "wrapped_2026")
YT_SUMMARY = os.path.join(DIR, "youtube_summary_since_2026-01-01.csv")
YT_VIDEOS = "opraah_data/wrapped_2026/youtube_videos_since_2026-01-01.csv"
IG_SUMMARY = os.path.join(DIR, "instagram_reels_summary_since_2026-01-01.csv")
IG_REELS = "opraah_data/wrapped_2026/instagram_reels_views_since_2026-01-01.csv"


def _load():
    by = {}
    if os.path.exists(YT_SUMMARY):
        with open(YT_SUMMARY, encoding="utf-8-sig") as f:
            rows = [r for r in csv.DictReader(f) if r.get("channel_id")]
        owners = {}
        for r in rows:
            owners.setdefault(r["channel_id"], []).append(r["creator"])
        for r in rows:
            r["shared_with"] = [n for n in owners[r["channel_id"]] if n != r["creator"]]
            by.setdefault(r["vendor_code"], []).append(r)
    return by


YT = _load()


def _load_ig():
    by = {}
    if os.path.exists(IG_SUMMARY):
        with open(IG_SUMMARY, encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                for vc in r["vendor_code"].split(" / "):      # rows like "OPEX-00131 / OPEX-00145" (one shared handle)
                    by.setdefault(vc.strip(), []).append(r)
    return by


IG = _load_ig()


def _load_ig_reels():
    """vendor code -> per-reel rows with views (for paid-partnership links, hashtags and mentions)."""
    by, p = {}, os.path.join(DIR, "instagram_reels_views_since_2026-01-01.csv")
    if os.path.exists(p):
        with open(p, encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                if r.get("status") == "ok":
                    for vc in r["vendor_code"].split(" / "):
                        by.setdefault(vc.strip(), []).append(r)
    return by


IG_REELS_BY = _load_ig_reels()


def ig_extras(vendor):
    from collections import Counter
    rs = IG_REELS_BY.get((vendor or "").strip(), [])
    tags = Counter(t.lower() for r in rs for t in r.get("hashtags", "").split())
    ments = Counter(m.lower() for r in rs for m in r.get("caption_mentions", "").split())
    paid = sorted((r for r in rs if r.get("paid_partnership_label") == "Yes"), key=lambda r: r["posted_date_ist"], reverse=True)
    DISC = {"#ad", "#ads", "#advertisement", "#sponsored", "#collab", "#collaboration", "#paidpartnership", "#paidcollab", "#partnership"}
    disc = sorted((r for r in rs if r.get("paid_partnership_label") != "Yes" and DISC & {t.lower() for t in r.get("hashtags", "").split()}),
                  key=lambda r: r["posted_date_ist"], reverse=True)
    return {"paid": [(r["posted_date_ist"], r["reel_url"], r.get("caption_mentions", "")) for r in paid],
            "disclosed": [(r["posted_date_ist"], r["reel_url"], r.get("caption_mentions", ""),
                           " ".join(t for t in r.get("hashtags", "").split() if t.lower() in DISC)) for r in disc],
            "top_hashtags": [f"{t} ({n})" for t, n in tags.most_common(10)],
            "top_mentions": [f"{m} ({n})" for m, n in ments.most_common(10)]}


def instagram(vendor):
    return [r for r in IG.get((vendor or "").strip(), []) if _n(r["reels_with_views"]) > 0]


def _n(v):
    return int(v) if v not in (None, "") else 0


def _f(v):
    return f"{_n(v):,}" if v not in (None, "") else "-"


def youtube(vendor):
    """Summary rows for this vendor code (one per channel), or []."""
    return YT.get((vendor or "").strip(), [])


def markdown_ig(vendor):
    rows = instagram(vendor)
    if not rows:
        return []
    L = [f"### 2026 reel views (reels posted 1 Jan 2026 onward, fetched {rows[0]['fetched_utc'][:10]}, Apify, Likely)", "",
         "Views = Instagram plays on the fetch date. The reel list was supplied by the team (main reels only: for some creators "
         "low-like trial reels were left out). When not every reel could be checked (free Apify credit), an even sample across "
         "the year was checked and the total is an estimate (average x reels in the list). Collab reels count for each creator.", "",
         "| account | reels in list | checked | with views | average | median | top | total | total is |", "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| @{r['instagram_handle']} | {_f(r['reels_in_list'])} | {_f(r['reels_checked'])} | {_f(r['reels_with_views'])} | "
                 f"{_f(r['views_avg'])} | {_f(r['views_median'])} | {_f(r['views_max'])} | {_f(r['views_total_estimated_all_listed_reels'])} | {r['total_is']} |")
    L.append("")
    for r in rows:
        if " / " in r["vendor_code"]:
            L.append(f"- @{r['instagram_handle']} is listed for more than one roster row; do not add these together.")
    x = ig_extras(vendor)
    L.append(f"- **Reels with Instagram's paid-partnership label:** {len(x['paid'])}" + (" (proof links below)" if x["paid"] else ""))
    for d, u, m in x["paid"][:15]:
        L.append(f"  - {d}: {u}" + (f" (mentions {m})" if m else ""))
    L.append(f"- **Other reels with a disclosure hashtag (#ad, #sponsored, #collab ...):** {len(x['disclosed'])}")
    for d, u, m, t in x["disclosed"][:15]:
        L.append(f"  - {d}: {u} ({t}{', mentions ' + m if m else ''})")
    L.append(f"- **Top hashtags:** {', '.join(x['top_hashtags']) or 'none'}")
    L.append(f"- **Most-mentioned accounts in captions:** {', '.join(x['top_mentions']) or 'none'} "
             "(a mention is not proof of a paid deal)")
    L += [f"- Every reel with views, likes, comments, caption, @mentions, hashtags and the paid-partnership label: `{IG_REELS}` (internal file).", ""]
    return L


def markdown(vendor):
    rows = youtube(vendor)
    if not rows:
        return []
    when = max(r["fetched_at_utc"][:10] for r in rows)
    L = [f"### 2026 uploads and views (1 Jan 2026 to {when}, official YouTube Data API, Verified)", "",
         "Views are lifetime views of each upload on the fetch date, so recent uploads are still growing. "
         "Short = in the channel's own Shorts list; Live = past live stream.", ""]
    L += ["| channel | Shorts | Shorts views (total / avg / median / top) | Videos | Videos views (total / median) | Live | Live views | all views |",
          "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| [{r['channel']}]({r['channel_url']}) | {_f(r['shorts_2026'])} | "
                 f"{_f(r['shorts_views_total'])} / {_f(r['shorts_views_avg'])} / {_f(r['shorts_views_median'])} / {_f(r['shorts_views_max'])} | "
                 f"{_f(r['videos_2026'])} | {_f(r['videos_views_total'])} / {_f(r['videos_views_median'])} | "
                 f"{_f(r['lives_2026'])} | {_f(r['lives_views_total'])} | {_f(r['all_views_total'])} |")
    L.append("")
    for r in rows:
        if r["shared_with"]:
            L.append(f"- **{r['channel']} is shared with {', '.join(r['shared_with'])}** (same channel in the Wrapped sheet): "
                     "do not add the two creators' numbers together.")
        if r.get("note"):
            L.append(f"- {r['channel']}: {r['note']}.")
        L.append(f"- Channel source: {r['channel_source']}.")
    L += [f"- Every upload with its views, likes and comments: `{YT_VIDEOS}` (internal file).", ""]
    return L


def triples(vendor, name):
    T = []
    for r in instagram(vendor):
        d, src = r["fetched_utc"][:10], f"https://www.instagram.com/{r['instagram_handle']}/"
        T.append((name, "Instagram reel average views (2026 reels)", f"{_n(r['views_avg']):,} over {_n(r['reels_with_views'])} reels on @{r['instagram_handle']}", "Likely", src, d))
        T.append((name, "Instagram reel median views (2026 reels)", f"{_n(r['views_median']):,} on @{r['instagram_handle']}", "Likely", src, d))
        for dd, u, m in ig_extras(vendor)["paid"]:
            T.append((name, "posted reel with Instagram paid-partnership label", u + (f" (mentions {m})" if m else ""), "Likely", u, dd))
        for dd, u, m, t in ig_extras(vendor)["disclosed"]:
            T.append((name, "posted reel with disclosure hashtag", f"{u} ({t}{', mentions ' + m if m else ''})", "Likely", u, dd))
        T.append((name, "Instagram reel views total since 1 Jan 2026", f"{_n(r['views_total_estimated_all_listed_reels']):,} on @{r['instagram_handle']} ({r['total_is'].split(' ')[0]})", "Likely", src, d))
    for r in youtube(vendor):
        d, src = r["fetched_at_utc"][:10], r["channel_url"]
        T.append((name, "YouTube Shorts posted since 1 Jan 2026", f"{_n(r['shorts_2026'])} on {r['channel']}", "Verified", src, d))
        T.append((name, "YouTube Shorts views since 1 Jan 2026", f"{_n(r['shorts_views_total']):,} on {r['channel']}", "Verified", src, d))
        T.append((name, "YouTube views of all uploads since 1 Jan 2026", f"{_n(r['all_views_total']):,} on {r['channel']}", "Verified", src, d))
    return T


def record_ig(vendor):
    rows = instagram(vendor)
    if not rows:
        return None
    return {"since": "2026-01-01", "fetched": rows[0]["fetched_utc"][:10], "source": "Apify apify/instagram-reel-scraper (team-supplied reel list)",
            "paid_partnership_reels": [u for _, u, _ in ig_extras(vendor)["paid"]],
            "disclosure_hashtag_reels": [u for _, u, _, _ in ig_extras(vendor)["disclosed"]],
            "top_hashtags": ig_extras(vendor)["top_hashtags"], "top_mentions": ig_extras(vendor)["top_mentions"],
            "accounts": [{"handle": r["instagram_handle"], "shared_roster_rows": " / " in r["vendor_code"],
                          "total_is": r["total_is"], **{k: _n(r[k]) for k in ("reels_in_list", "reels_checked", "reels_with_views", "views_of_checked_reels", "views_avg", "views_median", "views_max", "views_total_estimated_all_listed_reels", "collab_reels")}}
                         for r in rows]}


def record(vendor):
    """Compact dict for JSON / records.json (kb_master)."""
    rows = youtube(vendor)
    if not rows:
        return None
    keys = ("shorts_2026", "shorts_views_total", "shorts_views_avg", "shorts_views_median", "shorts_views_max",
            "videos_2026", "videos_views_total", "lives_2026", "lives_views_total", "all_views_total")
    return {"since": "2026-01-01", "fetched": max(r["fetched_at_utc"][:10] for r in rows), "source": "official YouTube Data API",
            "channels": [{"channel": r["channel"], "url": r["channel_url"], "shared_with": r["shared_with"],
                          **{k: _n(r[k]) for k in keys}} for r in rows]}
