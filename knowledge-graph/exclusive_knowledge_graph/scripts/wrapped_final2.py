"""2026 OP Wrapped v2: rebuild the FINAL workbook from ALL play counts (play_counts_all_reels.csv) and add Instagram columns to the YouTube tab.

  /Library/Frameworks/Python.framework/Versions/3.11/bin/python3 -B wrapped_final2.py        # needs openpyxl (plain python3 with it)

Reuses the logic of wrapped_final.py unchanged (brand deals, favourite brand, best brand per month, highlights); only the INPUT changes:
  - Instagram tab: every reel with a play count in play_counts_all_reels.csv (Apify + Meta Business Discovery + ChatGPT's worker),
    songs/captions/hashtags/mentions/paid label from the newest source that has them, top-reel songs from top_reel_songs_*.csv.
  - YouTube tab: the existing YouTube columns plus an Instagram block (ig_*) for the creators' Instagram accounts, read from
    meta_views_ytig/<handle>.json (Meta Business Discovery: link, date, views, likes, comments, caption; no song / paid label).
Output: the three CSVs in opraah_data/wrapped_2026/, and 2026_OP_Wrapped_FINAL.xlsx written to BOTH ~/Downloads/ and ~/Downloads/opraah_data/
(the previous versions are copied to opraah_data/wrapped_2026/backups/ first, never deleted).
"""
import csv, glob, json, os, re, shutil, sys
from collections import Counter, defaultdict
from datetime import datetime

import wrapped_final as WF

DOWN, OUT = WF.DOWN, WF.OUT
MAXCELL = 32000                       # Excel allows 32,767 characters per cell
IG_TAB_EXTRA = ["ig_reels_in_list_A", "ig_reels_without_play_count"]
BASE_NEW_IG = [c for c in WF.COLS if c.startswith("ig_")]


def trunc(v):
    if isinstance(v, str) and len(v) > MAXCELL:
        return v[:MAXCELL - 40] + " ... (cut for Excel, full text in the CSV)"
    return v


def hashtags_of(text):
    return " ".join(re.findall(r"#\w+", text or ""))


def mentions_of(text):
    return " ".join(re.findall(r"@[A-Za-z0-9._]+", text or ""))


def load_all():
    S = WF.load()
    # ----- raw Apify items from EVERY result file (brands from co-authors / tagged accounts, music)
    raw = {}
    pats = [os.path.join(OUT, "apify_reel_scraper", "*.json"), os.path.join(OUT, "grid_fetch", "*", "*.json"),
            os.path.join(OUT, "views_fetch", "batches", "*.json")]
    for pat in pats:
        for p in glob.glob(pat):
            try:
                d = json.load(open(p, encoding="utf-8"))
            except Exception:
                continue
            for it in d.get("items", []) if isinstance(d, dict) else []:
                if isinstance(it, dict) and it.get("shortCode"):
                    old = raw.get(it["shortCode"])
                    if not old or (it.get("coauthorProducers") or it.get("taggedUsers") or it.get("musicInfo")) and not (old.get("coauthorProducers") or old.get("taggedUsers")):
                        raw[it["shortCode"]] = it
    S["raw"] = raw
    # ----- ChatGPT's top-reel songs (read through its login), by exact shortcode
    songs = {}
    for p in glob.glob(os.path.join(OUT, "top_reel_songs_*.csv")):
        for r in WF.csvrows(p):
            title, art, orig = (r.get("music_title") or "").strip(), (r.get("artist") or "").strip(), (r.get("original_audio") or "").strip().lower()
            if orig in ("true", "yes", "1"):
                songs[r["shortcode"]] = "original audio"
            elif title or art:
                songs[r["shortcode"]] = " - ".join(x for x in (title, art) if x)
    # ----- Instagram-tab reels: every row of play_counts_all_reels.csv with a count, by vendor code
    reels, in_list, no_count = defaultdict(list), Counter(), Counter()
    for r in WF.csvrows(os.path.join(OUT, "play_counts_all_reels.csv")):
        code = re.search(r"/reel/([A-Za-z0-9_-]+)", r["reel_link"]).group(1)
        for vc in r["vendor_code"].split(" / "):
            vc = vc.strip()
            in_list[vc] += 1
            if r["status"] != "ok":
                no_count[vc] += 1
                continue
            reels[vc].append({"instagram_handle": r["instagram_handle"], "shortcode": code, "views": r["play_count"], "hashtags": r["hashtags"],
                              "caption_mentions": r["caption_mentions"], "paid_partnership_label": r["paid_partnership_label"] or "No",
                              "reel_url": f"https://www.instagram.com/reel/{code}/", "posted_date_ist": r["posted_date"], "song": r["song"] or songs.get(code, "")})
    S["reels"], S["in_list"], S["no_count"] = reels, in_list, no_count
    S["songs_by_code"] = songs
    # ----- YouTubers' Instagram reels (Meta Business Discovery), by handle
    yt = {}
    for p in glob.glob(os.path.join(OUT, "meta_views_ytig", "*.json")):
        d = json.load(open(p, encoding="utf-8"))
        yt[os.path.basename(p)[:-5]] = d
    for p in glob.glob(os.path.join(OUT, "apify_ytig", "*.json")):       # Apify by profile: has song + paid label, so it wins over Meta
        d = json.load(open(p, encoding="utf-8"))
        items = []
        for i in d["items"]:
            if i.get("videoPlayCount") is None or not i.get("url") or (i.get("timestamp") or "") < "2026-01-01":
                continue
            mi = i.get("musicInfo") or {}
            song = " - ".join(x for x in (mi.get("song_name"), mi.get("artist_name")) if x)
            items.append({"permalink": i["url"], "view_count": i["videoPlayCount"], "caption": i.get("caption") or "",
                          "timestamp": i["timestamp"], "_song": song, "_paid": bool(i.get("paidPartnership"))})
        yt[os.path.basename(p)[:-5]] = {"error": "", "items": items, "followers_count": None, "media_count": None, "_apify": True}
    S["ytig"] = yt
    return S


def ig_from_ytig(S, row):
    """Instagram block for one YouTube-tab creator: run the unchanged Instagram logic on that creator's Meta Business Discovery reels."""
    vc = (row.get("Vendor code") or "").strip()
    h = WF.handle_of(row.get("Instagram"))
    blank = {}
    if not h:
        return {"ig_data_status": "no Instagram link in the sheet"}, blank
    d = S["ytig"].get(h)
    if d is None:
        return {"ig_handle": "@" + h, "ig_data_status": "pending: not fetched yet"}, blank
    if d.get("error"):
        return {"ig_handle": "@" + h, "ig_data_status": "not readable by Meta Business Discovery (personal or private account): " + d["error"][:80]}, blank
    rows = []
    for i in d["items"]:
        m = re.search(r"/(?:reel|p)/([A-Za-z0-9_-]+)", i.get("permalink", ""))
        if not m or i.get("view_count") is None:
            continue
        code = m.group(1)
        cap = i.get("caption") or ""
        rows.append({"instagram_handle": h, "shortcode": code, "views": i["view_count"], "hashtags": hashtags_of(cap),
                     "caption_mentions": mentions_of(cap), "paid_partnership_label": "Yes" if i.get("_paid") else "No", "reel_url": i["permalink"],
                     "posted_date_ist": i["timestamp"][:10], "song": i.get("_song", "")})
        S["raw"].setdefault(code, {"mentions": [x.lstrip("@") for x in mentions_of(cap).split()]})
    S["reels"][vc] = rows
    if not d.get("_apify"):
        S["profiles"][h] = {"followersCount": d.get("followers_count"), "postsCount": d.get("media_count"), "verified": None}
    pseudo = {"Vendor code": vc, "Instagram": row.get("Instagram"), "Creator name": row.get("Creator name"), "IG followers": row.get("IG followers")}
    o = WF.summarise(S, "Instagram", pseudo)                     # exactly the same logic as the Instagram tab
    out = {}
    for k, v in o.items():
        if k in ("web_highlights", "web_highlight_sources"):
            continue                                              # the YouTube tab already has them
        out[k if k.startswith("ig_") else "ig_" + k] = v
    if d.get("_apify"):
        out["ig_followers_source"] = "sheet value (the Apify reel scraper does not return followers)"
        out["ig_verified"] = "not returned by the Apify reel scraper"
        tr = out.get("ig_top_reel")
        trow = next((x for x in rows if tr and x["shortcode"] in tr), None)
        out["ig_top_reel_song"] = (trow and trow["song"]) or "not available for this reel"
    else:
        out["ig_followers_source"] = "Instagram Business Discovery 14 Dec 2026"
        out["ig_verified"] = "not returned by Business Discovery"
        out["ig_top_reel_song"] = "not available (Business Discovery gives no music data)" if rows else ""
    out["ig_reels_2026_with_views"] = len(rows)
    out["ig_data_status"] = "ok" if rows else "ok, but no reels with views since 1 Jan 2026"
    return out, True


def build_tab(S, tab):
    rows = S["sheet"][tab]
    orig = list(rows[0].keys())
    out = []
    ig_cols_yt = []
    for r in rows:
        base = {k: r.get(k) for k in orig}
        for k in ("IG followers", "YT subscribers"):
            if isinstance(base.get(k), str) and re.fullmatch(r"\d+(?:\.0)?", base[k]):
                base[k] = int(float(base[k]))
        base["Earliest agreement date"] = WF.serial_date(base.get("Earliest agreement date"))
        o = WF.summarise(S, tab, r)
        if tab == "Instagram":
            vc = (r.get("Vendor code") or "").strip()
            code = (S["reels"].get(vc) or [None])[0]
            top = o.get("ig_top_reel")
            if top:                                              # song of the top reel: newest non-empty source, else ChatGPT's file
                tc = re.search(r"/reel/([A-Za-z0-9_-]+)", top).group(1)
                row_top = next((x for x in S["reels"].get(vc, []) if x["shortcode"] == tc), None)
                o["ig_top_reel_song"] = (row_top and row_top["song"]) or S["songs_by_code"].get(tc) or "not available for this reel"
            o["ig_reels_in_list_A"] = S["in_list"].get(vc, 0)
            o["ig_reels_without_play_count"] = S["no_count"].get(vc, 0)
        else:
            igo, ok = ig_from_ytig(S, r)
            o = {**{k: v for k, v in o.items() if not k.startswith("ig_")}, **igo}   # YouTube tab: YouTube columns + the Instagram block
            ig_cols_yt = ig_cols_yt or []
        out.append({**base, **o})
    return orig, out


SHARED_FOR_IG = [c for c in WF.COLS if not c.startswith(("ig_", "yt_")) and c not in ("web_highlights", "web_highlight_sources")]


def tab_columns(tab, orig, out):
    """Fixed column lists: they never depend on how much data has arrived."""
    if tab == "Instagram":
        cols = [c for c in WF.COLS if not c.startswith("yt_")] + IG_TAB_EXTRA
    else:
        yt_part = [c for c in WF.COLS if not c.startswith("ig_")]
        ig_part = ["ig_data_status"] + [c for c in WF.COLS if c.startswith("ig_")] + ["ig_" + c for c in SHARED_FOR_IG]
        cols = yt_part + ig_part
    seen = set()
    return [c for c in orig + [c for c in cols if c not in orig] if not (c in seen or seen.add(c))]


def describe_new(cols):
    """Descriptions for the new columns: reuse the existing wording, Instagram-prefixed where the YouTube tab now carries the Instagram version."""
    base = {g[0]: g for g in WF.GUIDE}
    extra = []
    for c in cols:
        if c in base:
            continue
        if c in IG_TAB_EXTRA:
            extra.append((c, "Instagram", {"ig_reels_in_list_A": "How many reels the team's full list (list A, 1 Jan to 11 Dec 2026, main + trial) has for this creator.",
                                           "ig_reels_without_play_count": "How many of those reels still have NO play count (restricted, deleted or not readable). ig_views_2026 adds only reels with a count."}[c],
                          "Team's full reel list; play counts from Apify, Meta, ChatGPT's worker"))
        elif c == "ig_data_status":
            extra.append((c, "YouTube", "Whether the creator's Instagram account was read: ok / no Instagram link in the sheet / personal or private account Meta cannot read / pending.", "Meta Business Discovery run 14 Dec 2026"))
        elif c.startswith("ig_") and c[3:] in base:
            g = base[c[3:]]
            extra.append((c, "YouTube", "Instagram version: " + g[2], "Instagram reels read through Meta Business Discovery (link, date, views, caption); " + g[3]))
        else:
            extra.append((c, "YouTube", "Instagram column (same meaning as the Instagram tab).", "Meta Business Discovery"))
    return extra


def write_workbook(tabs, guide_rows):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
    NUM = re.compile(r"-?\d+(?:\.\d+)?$")
    WIDE = {"disclosed_brand_posts_detail": 60, "ig_disclosed_brand_posts_detail": 60, "best_brand_by_month": 60, "ig_best_brand_by_month": 60,
            "highlights": 60, "ig_highlights": 60, "web_highlights": 60, "web_highlight_sources": 40, "disclosed_brands_2026": 45,
            "ig_disclosed_brands_2026": 45, "what it means": 90, "source": 45}
    wb = Workbook()
    wb.remove(wb.active)
    HEAD, NEW = PatternFill("solid", fgColor="111111"), PatternFill("solid", fgColor="FF6A00")
    for name, (orig, cols, rows) in tabs.items():
        ws = wb.create_sheet(name)
        head = cols
        ws.append(head)
        textcols = {h for h in head if any(isinstance(r.get(h), str) and not NUM.match(r[h]) and r[h] != "" for r in rows)}
        for r in rows:
            line = []
            for h in head:
                v = r.get(h)
                if v is None or v == "":
                    line.append(None)
                elif isinstance(v, (int, float)) and not isinstance(v, bool):
                    line.append(v)
                elif isinstance(v, str) and h not in textcols and NUM.match(v):
                    line.append(float(v) if "." in v else int(v))
                else:
                    line.append(trunc(v))
            ws.append(line)
        for j, h in enumerate(head, 1):
            c = ws.cell(1, j)
            c.font = Font(name="Arial", bold=True, color="FFFFFF")
            c.fill = HEAD if h in orig else NEW
            c.alignment = Alignment(wrap_text=True, vertical="top")
            ws.column_dimensions[get_column_letter(j)].width = WIDE.get(h, 18 if h in orig else 22)
        for row in ws.iter_rows(min_row=2):
            for c in row:
                v = c.value
                if isinstance(v, str) and v.startswith("http") and " " not in v and len(v) < 2000:
                    c.hyperlink = v
                    c.font = Font(name="Arial", color="0563C1", underline="single")
                else:
                    c.font = Font(name="Arial")
                if isinstance(v, (int, float)) and not isinstance(v, bool):
                    c.number_format = "0.0" if (isinstance(v, float) and not float(v).is_integer()) else "#,##0"
        ws.freeze_panes = "B2"
        ws.auto_filter.ref = ws.dimensions
    g = wb.create_sheet("Column guide")
    g.append(["column", "in file", "what it means", "source"])
    for r in guide_rows:
        g.append([trunc(x) for x in r])
    for j, h in enumerate(["column", "in file", "what it means", "source"], 1):
        c = g.cell(1, j)
        c.font = Font(name="Arial", bold=True, color="FFFFFF")
        c.fill = HEAD
        g.column_dimensions[get_column_letter(j)].width = {1: 30, 2: 20, 3: 90, 4: 45}[j]
    for row in g.iter_rows(min_row=2):
        for c in row:
            c.font = Font(name="Arial")
            c.alignment = Alignment(wrap_text=True, vertical="top")
    g.append([])
    g.append(["Header colours: black = original sheet column, orange = column added for Wrapped. Built " + datetime.now().strftime("%d %b %Y %H:%M IST") + "."])
    g.freeze_panes = "A2"
    return wb


def main():
    S = load_all()
    tabs, guide_cols = {}, {}
    for tab in ("Instagram", "YouTube"):
        orig, rows = build_tab(S, tab)
        cols = tab_columns(tab, orig, rows)
        tabs[tab] = (orig, cols, rows)
        guide_cols[tab] = cols
        p = os.path.join(OUT, f"2026_OP_Wrapped_FINAL_{tab}.csv")
        with open(p + ".tmp", "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
        os.replace(p + ".tmp", p)
        print(f"{tab}: {len(rows)} creators, {len(cols)} columns -> {p}")
    # column guide: existing descriptions + descriptions for the new columns
    seen, guide_rows = set(), []
    allcols = []
    for tab in ("Instagram", "YouTube"):
        for c in guide_cols[tab]:
            if c not in seen:
                seen.add(c)
                allcols.append(c)
    base = {g[0]: g for g in WF.GUIDE}
    newdesc = {g[0]: g for g in describe_new(allcols)}
    for c in allcols:
        g = base.get(c) or newdesc.get(c)
        if not g:
            print("NO DESCRIPTION for column:", c)
            continue
        where = [t for t in ("Instagram", "YouTube") if c in guide_cols[t]]
        guide_rows.append([c, " + ".join(where), g[2], g[3]])
    with open(os.path.join(OUT, "2026_OP_Wrapped_FINAL_column_guide.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["column", "in file", "what it means", "source"])
        w.writerows(guide_rows)
    print("column guide rows:", len(guide_rows), "| columns without a description:", [c for c in allcols if c not in base and c not in newdesc] or "none")
    # workbook: back up the old ones, then write both locations
    wb = write_workbook(tabs, guide_rows)
    os.makedirs(os.path.join(OUT, "backups"), exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    for dest in (os.path.join(DOWN, "2026_OP_Wrapped_FINAL.xlsx"), os.path.join(DOWN, "opraah_data", "2026_OP_Wrapped_FINAL.xlsx")):
        if os.path.exists(dest):
            shutil.copy2(dest, os.path.join(OUT, "backups", f"{os.path.basename(os.path.dirname(dest))}_{stamp}_2026_OP_Wrapped_FINAL.xlsx"))
        wb.save(dest + ".tmp")
        os.replace(dest + ".tmp", dest)
        print("saved", dest)
    for name in tabs:
        for dest in (os.path.join(DOWN, "opraah_data", f"2026_OP_Wrapped_FINAL_{name}.csv"),):
            shutil.copy2(os.path.join(OUT, f"2026_OP_Wrapped_FINAL_{name}.csv"), dest)
    shutil.copy2(os.path.join(OUT, "2026_OP_Wrapped_FINAL_column_guide.csv"), os.path.join(DOWN, "opraah_data", "2026_OP_Wrapped_FINAL_column_guide.csv"))


if __name__ == "__main__":
    main()
