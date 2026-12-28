"""2026 OP Wrapped: views of every YouTube upload since 1 Jan 2026 (IST) for the creators in the Wrapped sheet.

  python3 -B wrapped_yt.py            # fetch (cached per channel; --refresh to refetch) and write the CSVs

Channel per creator:
  - YouTube tab: the sheet's own YouTube link.
  - Instagram tab and "Needs verification": the channel already on file for that vendor code
    (Nov roster link, or a channel found earlier from the creator's own Instagram bio). Nothing is guessed.
Type: "Short" when the video is in the channel's Shorts playlist (UUSH), "Live" when it was a live stream, else "Video".
Official YouTube Data API only; the key is read from yt_api.txt and never printed or saved.
Output: ~/Downloads/opraah_data/wrapped_2026/ (raw cache in youtube/, CSVs next to it).
"""
import csv, json, os, re, sys, urllib.parse, zipfile
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from statistics import median

import yt_fetch as Y

DOWN = os.path.expanduser("~/Downloads")
SHEET = next((p for p in (os.path.join(DOWN, "opraah_data", "2026 OP Wrapped.xlsx"), os.path.join(DOWN, "2026 OP Wrapped.xlsx")) if os.path.exists(p)), os.path.join(DOWN, "opraah_data", "2026 OP Wrapped.xlsx"))
OUT = os.path.join(DOWN, "opraah_data", "wrapped_2026")
CACHE = os.path.join(OUT, "youtube")
IST = timezone(timedelta(hours=5, minutes=30))
SINCE = datetime(2026, 1, 1, tzinfo=IST)
SINCE_Z = SINCE.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
REFRESH = "--refresh" in sys.argv
Y.MAX_PAGES, Y.BUDGET = 40, 9500       # 40 pages = 2,000 uploads in 2026 per channel at most
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
ROSTERS = [("Exclusive", os.path.join(DOWN, "opraah_data", "exclusive-roster-2026-11-16.csv"),
            os.path.join(DOWN, "exclusive_knowledge_graph", "youtube_data", "channels")),
           ("Non-Exclusive", os.path.join(DOWN, "opraah_data", "non-exclusive-roster-2026-11-16.csv"),
            os.path.join(DOWN, "nonexclusive_knowledge_graph", "youtube_data", "channels"))]


# ---------- sheet (stdlib xlsx reader)
def read_xlsx(path):
    z = zipfile.ZipFile(path)
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS):
            parts = [t.text or "" for t in si.findall("m:t", NS)]
            parts += [t.text or "" for r in si.findall("m:r", NS) for t in r.findall("m:t", NS)]
            shared.append("".join(parts))
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rel = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
    out = {}
    for s in wb.find("m:sheets", NS):
        t = rel[s.get("{%s}id" % NS["r"])].lstrip("/")
        out[s.get("name")] = sheet_rows(z.read(t if t.startswith("xl/") else "xl/" + t), shared)
    return out


def col(ref):
    n = 0
    for ch in re.match(r"[A-Z]+", ref).group(0):
        n = n * 26 + ord(ch) - 64
    return n - 1


def sheet_rows(xml, shared):
    rows = []
    for row in ET.fromstring(xml).find("m:sheetData", NS).findall("m:row", NS):
        vals = {}
        for c in row.findall("m:c", NS):
            v, t = c.find("m:v", NS), c.get("t")
            if t == "s":
                val = shared[int(v.text)]
            elif t == "inlineStr":
                val = "".join(x.text or "" for x in c.iter("{%s}t" % NS["m"]))
            elif v is None:
                val = None
            else:
                val = v.text
            vals[col(c.get("r"))] = val
        if vals:
            rows.append([vals.get(i) for i in range(max(vals) + 1)])
    head = [str(h).strip() if h else "" for h in rows[0]]
    return [{h: (r[i].strip() if i < len(r) and isinstance(r[i], str) else (r[i] if i < len(r) else None))
             for i, h in enumerate(head) if h} for r in rows[1:] if any(x not in (None, "") for x in r)]


# ---------- channel per creator
def roster_channels():
    """vendor code -> list of (set, row, roster YouTube url, cached channel record or None)."""
    m = {}
    for setn, path, chdir in ROSTERS:
        with open(path, encoding="utf-8-sig") as f:
            for i, r in enumerate(csv.DictReader(f), 1):
                p = os.path.join(chdir, f"row-{i:03d}.json")
                rec = Y.load(p) if os.path.exists(p) else None
                m.setdefault(r["Vendor Code"].strip(), []).append((setn, i, r["YouTube"].strip(), rec))
    return m


def resolve_url(url):
    """Sheet YouTube link -> channel item (official API), cached."""
    path = os.path.join(CACHE, "resolve", re.sub(r"[^\w@.-]", "_", url)[:150] + ".json")
    if os.path.exists(path) and not REFRESH:
        return Y.load(path)
    u = urllib.parse.urlparse(url if "://" in url else "https://" + url)
    seg = [urllib.parse.unquote(s) for s in u.path.split("/") if s]
    tries = []
    if seg and seg[0].startswith("@"):
        tries = [("forHandle", seg[0])]
    elif len(seg) > 1 and seg[0] == "channel":
        tries = [("id", seg[1])]
    elif len(seg) > 1 and seg[0] in ("c", "user"):
        tries = [("forUsername", seg[1]), ("forHandle", "@" + seg[1])]
    elif seg and seg[0] not in ("watch", "shorts", "live", "playlist"):
        tries = [("forHandle", "@" + seg[0]), ("forUsername", seg[0])]
    out = {"url": url, "channel": None, "method": "", "error": "not a channel link" if not tries else ""}
    for k, v in tries:
        r = Y.api("channels", part="snippet,statistics,contentDetails", **{k: v})
        if r.get("items"):
            out.update(channel=r["items"][0], method=f"{k}={v}", error="")
            break
        out["error"] = r.get("_reason") or f"no channel for {k}={v}"
    Y.save(path, out)
    return out


# ---------- uploads since 1 Jan 2026
def playlist_since(pid):
    items, token, err = [], "", ""
    for _ in range(Y.MAX_PAGES):
        p = dict(part="contentDetails", playlistId=pid, maxResults=50)
        if token:
            p["pageToken"] = token
        r = Y.api("playlistItems", **p)
        if "_error" in r:
            err = r["_reason"]
            break
        got = r.get("items", [])
        items += got
        token = r.get("nextPageToken", "")
        dates = [i["contentDetails"].get("videoPublishedAt") for i in got if i["contentDetails"].get("videoPublishedAt")]
        if not token or (dates and min(dates) < SINCE_Z):
            break
    return items, err, bool(token)


def channel_videos(cid):
    path = os.path.join(CACHE, "channels", f"{cid}.json")
    if os.path.exists(path) and not REFRESH:
        return Y.load(path)
    up, err, more = playlist_since("UU" + cid[2:])
    ids = [i["contentDetails"]["videoId"] for i in up if (i["contentDetails"].get("videoPublishedAt") or "") >= SINCE_Z]
    shorts, serr = set(), ""
    if ids:
        sh, serr, _ = playlist_since("UUSH" + cid[2:])
        shorts = {i["contentDetails"]["videoId"] for i in sh}
        if serr == "playlistNotFound":          # channel has no Shorts
            serr = ""
    vids = []
    for k in range(0, len(ids), 50):
        r = Y.api("videos", part="snippet,contentDetails,statistics,liveStreamingDetails", id=",".join(ids[k:k + 50]))
        if "_error" in r:
            raise RuntimeError(f"videos.list {cid}: {r['_reason']}")
        vids += r.get("items", [])
    out = {"channel_id": cid, "fetched_at": Y.now(), "since": SINCE_Z, "uploads_error": err,
           "more_pages_not_read": more and bool(ids) and min(
               i["contentDetails"].get("videoPublishedAt") or "9" for i in up) >= SINCE_Z,
           "shorts_error": serr, "shorts_ids": sorted(shorts), "videos": vids}
    Y.save(path, out)
    return out


def secs(iso):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    if not m:
        return ""
    d, h, mi, s = (int(x or 0) for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + s


def num(v):
    return int(v) if v not in (None, "") else ""


def main():
    sheet = read_xlsx(SHEET)
    ros = roster_channels()
    creators = []
    for tab in ("Instagram", "YouTube", "Needs verification"):
        for r in sheet.get(tab, []):
            vc = (r.get("Vendor code") or "").strip()
            c = {"tab": tab, "name": r.get("Creator name") or "", "vendor": vc, "ig": r.get("Instagram") or "",
                 "channels": [], "note": ""}
            if r.get("YouTube"):
                res = resolve_url(r["YouTube"].strip())
                if res["channel"]:
                    c["channels"].append((res["channel"], "sheet YouTube link", r["YouTube"].strip()))
                else:
                    c["note"] = f"sheet YouTube link did not resolve ({res['error']})"
            if not c["channels"]:
                seen = set()
                for setn, row, url, rec in ros.get(vc, []):
                    ch = rec and rec.get("channel")
                    if ch and ch["id"] not in seen:
                        seen.add(ch["id"])
                        how = rec.get("method", "") if rec.get("discovered") else "roster YouTube link"
                        c["channels"].append((ch, f"{setn} {how}".strip(), rec.get("roster_url") or url))
                    elif url and not ch and not c["note"]:
                        res = resolve_url(url)
                        if res["channel"] and res["channel"]["id"] not in seen:
                            seen.add(res["channel"]["id"])
                            c["channels"].append((res["channel"], f"{setn} roster YouTube link", url))
                if not c["channels"] and not c["note"]:
                    c["note"] = "no YouTube channel on file" if vc in ros else "vendor code not in Nov rosters; no YouTube on file"
            creators.append(c)

    vrows, srows = [], []
    for c in creators:
        if not c["channels"]:
            srows.append({"sheet_tab": c["tab"], "creator": c["name"], "vendor_code": c["vendor"], "channel": "",
                          "channel_url": "", "channel_source": "", "note": c["note"]})
            continue
        for ch, src, link in c["channels"]:
            cid = ch["id"]
            try:
                d = channel_videos(cid)
            except Y.Quota as e:
                print("QUOTA STOP:", str(e)[:120])
                d = None
            base = {"sheet_tab": c["tab"], "creator": c["name"], "vendor_code": c["vendor"],
                    "channel": ch["snippet"]["title"].strip(), "channel_id": cid,
                    "channel_url": f"https://www.youtube.com/channel/{cid}", "channel_source": src}
            if d is None:
                srows.append({**base, "note": "not fetched: daily API quota reached, rerun after 13:30 IST"})
                continue
            short_ids = set(d["shorts_ids"])
            per = {"Short": [], "Video": [], "Live": []}
            for v in sorted(d["videos"], key=lambda v: v["snippet"]["publishedAt"], reverse=True):
                st = v.get("statistics", {})
                kind = "Short" if v["id"] in short_ids else ("Live" if v.get("liveStreamingDetails") else "Video")
                when = datetime.strptime(v["snippet"]["publishedAt"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc).astimezone(IST)
                views = num(st.get("viewCount"))
                per[kind].append(views if views != "" else None)
                vrows.append({**{k: base[k] for k in ("sheet_tab", "creator", "vendor_code", "channel", "channel_id")},
                              "type": kind, "video_id": v["id"],
                              "url": f"https://www.youtube.com/{'shorts/' if kind == 'Short' else 'watch?v='}{v['id']}",
                              "published_ist": when.strftime("%Y-%m-%d %H:%M"), "title": v["snippet"]["title"],
                              "duration_s": secs(v.get("contentDetails", {}).get("duration")),
                              "views": views, "likes": num(st.get("likeCount")), "comments": num(st.get("commentCount")),
                              "fetched_at_utc": d["fetched_at"]})
            notes = []
            if d["uploads_error"]:
                notes.append("uploads list error: " + d["uploads_error"])
            if d["shorts_error"]:
                notes.append("Shorts list error (Shorts may show as Video): " + d["shorts_error"])
            if d["more_pages_not_read"]:
                notes.append(f"more than {Y.MAX_PAGES * 50} uploads in 2026; older ones not read")
            row = {**base, "subscribers": num(ch.get("statistics", {}).get("subscriberCount")), "fetched_at_utc": d["fetched_at"]}
            for k, lab in (("Short", "shorts"), ("Video", "videos"), ("Live", "lives")):
                vals = [x for x in per[k] if x is not None]
                row[f"{lab}_2026"] = len(per[k])
                row[f"{lab}_views_total"] = sum(vals)
                row[f"{lab}_views_median"] = int(median(vals)) if vals else ""
                if k == "Short":
                    row["shorts_views_avg"] = round(sum(vals) / len(vals)) if vals else ""
                    row["shorts_views_max"] = max(vals) if vals else ""
                if len(vals) < len(per[k]):
                    notes.append(f"{len(per[k]) - len(vals)} {lab} hide their view count")
            row["all_views_total"] = sum(row[f"{lab}_views_total"] for lab in ("shorts", "videos", "lives"))
            row["note"] = "; ".join(notes) if notes else ("no uploads since 1 Jan 2026" if not d["videos"] else "")
            srows.append(row)

    os.makedirs(OUT, exist_ok=True)
    vcols = ["sheet_tab", "creator", "vendor_code", "channel", "channel_id", "type", "video_id", "url", "published_ist",
             "title", "duration_s", "views", "likes", "comments", "fetched_at_utc"]
    scols = ["sheet_tab", "creator", "vendor_code", "channel", "channel_id", "channel_url", "channel_source", "subscribers",
             "shorts_2026", "shorts_views_total", "shorts_views_avg", "shorts_views_median", "shorts_views_max",
             "videos_2026", "videos_views_total", "videos_views_median", "lives_2026", "lives_views_total",
             "lives_views_median", "all_views_total", "fetched_at_utc", "note"]
    for name, cols, rows in (("youtube_videos_since_2026-01-01.csv", vcols, vrows),
                             ("youtube_summary_since_2026-01-01.csv", scols, srows)):
        with open(os.path.join(OUT, name + ".tmp"), "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
        os.replace(os.path.join(OUT, name + ".tmp"), os.path.join(OUT, name))
    have = [r for r in srows if r.get("channel_id")]
    print(f"creators {len(creators)} | with a channel {len({(r['sheet_tab'], r['vendor_code']) for r in have})} | "
          f"channels {len(have)} | uploads since 1 Jan 2026: {len(vrows)} "
          f"(Shorts {sum(r['type'] == 'Short' for r in vrows)}, Videos {sum(r['type'] == 'Video' for r in vrows)}, "
          f"Live {sum(r['type'] == 'Live' for r in vrows)})")
    for tab in ("Instagram", "YouTube", "Needs verification"):
        t = [c for c in creators if c["tab"] == tab]
        print(f"  {tab}: {len(t)} creators, {sum(1 for c in t if c['channels'])} with a channel")
    print("API units used today (shared counter):", open(Y.usage_path()).read())


if __name__ == "__main__":
    main()
