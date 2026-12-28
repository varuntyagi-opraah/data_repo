"""Fetch YouTube data for the Exclusive roster with the official Data API v3.

  python3 yt_fetch.py channels          # resolve roster URLs -> channel stats (~1 unit each)
  python3 yt_fetch.py videos            # uploads, last-30 details, shorts list, top comments

Only roster YouTube URLs are used. Raw responses are cached in ../youtube_data/ so a rerun
resumes (use --refresh to refetch). The API key is read from yt_api.txt and never saved.
"""
import csv, json, os, re, sys, threading, time, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

import config as CF
import nx

ROOT = CF.ROOT
DATA = os.path.join(ROOT, "youtube_data")
ROSTER = CF.ROSTER
KEYFILE = CF.KEYFILE
API = "https://www.googleapis.com/youtube/v3/"
MAX_PAGES = 100          # history cap: 5000 uploads per channel
BUDGET = 9500            # stop before the 10,000 daily quota
REFRESH = "--refresh" in sys.argv
COMMENTS = "--no-comments" not in sys.argv
KEY = re.search(r"AIza[\w-]+", open(KEYFILE).read()).group(0)
LOCK = threading.Lock()


class Quota(Exception):
    pass


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def usage_path():
    # the API quota day runs on Pacific time
    os.makedirs(CF.QUOTA_DIR, exist_ok=True)
    return os.path.join(CF.QUOTA_DIR, f"quota_pt_{datetime.now(ZoneInfo('America/Los_Angeles')):%Y%m%d}.txt")


def spend(n):
    with LOCK:
        p = usage_path()
        used = int(open(p).read()) if os.path.exists(p) else 0
        if used + n > BUDGET:
            raise Quota(f"local budget reached ({used} units)")
        open(p, "w").write(str(used + n))


def api(endpoint, cost=1, **params):
    spend(cost)
    url = API + endpoint + "?" + urllib.parse.urlencode({**params, "key": KEY})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=40) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace").replace(KEY, "<key>")
            if e.code == 403 and "quota" in body.lower():
                raise Quota(body[:200])
            if e.code in (400, 401, 403, 404):
                reason = re.search(r'"reason":\s*"(\w+)"', body)
                return {"_error": e.code, "_reason": reason.group(1) if reason else body[:200]}
            time.sleep(3 * 2 ** attempt)
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if attempt == 3:
                return {"_error": 0, "_reason": type(e).__name__ + " " + str(e)[:120]}
            time.sleep(3 * 2 ** attempt)
    return {"_error": 500, "_reason": "server error after retries"}


def save(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + ".tmp", "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False)
    os.replace(path + ".tmp", path)


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def roster():
    with open(ROSTER, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


PARTS = "snippet,statistics,contentDetails,brandingSettings,topicDetails,status"


def resolve(row_no, url):
    path = os.path.join(DATA, "channels", f"row-{row_no:03d}.json")
    if os.path.exists(path) and not REFRESH:
        return load(path)
    u = urllib.parse.urlparse(url.strip() if "://" in url else "https://" + url.strip())
    seg = [urllib.parse.unquote(s) for s in u.path.split("/") if s]
    out = {"row": row_no, "roster_url": url, "fetched_at": now(), "channel": None, "method": "", "error": ""}
    tries = []
    if seg and seg[0].startswith("@"):
        tries = [("forHandle", seg[0])]
    elif len(seg) > 1 and seg[0] == "channel":
        tries = [("id", seg[1])]
    elif len(seg) > 1 and seg[0] in ("c", "user"):
        tries = [("forUsername", seg[1]), ("forHandle", "@" + seg[1])]
    elif seg:
        tries = [("forHandle", "@" + seg[0]), ("forUsername", seg[0])]
    for k, v in tries:
        r = api("channels", part=PARTS, **{k: v})
        if r.get("items"):
            out.update(channel=r["items"][0], method=f"{k}={v}")
            break
        out["error"] = r.get("_reason") or f"no channel returned for {k}={v}"
    if out["channel"]:
        out["error"] = ""
    save(path, out)
    return out


def channels():
    wanted = set(nx.mapping(roster())[0]) if CF.NX else None  # Non-Exclusive: only creators with a source file
    rows = [(i, r["YouTube"].strip()) for i, r in enumerate(roster(), 1)
            if r["YouTube"].strip() and (wanted is None or i in wanted)]
    os.makedirs(DATA, exist_ok=True)
    with ThreadPoolExecutor(8) as ex:
        res = list(ex.map(lambda a: resolve(*a), rows))
    ok = [r for r in res if r["channel"]]
    n = sum(int(r["channel"]["statistics"].get("videoCount", 0)) for r in ok)
    pages = sum(min(MAX_PAGES, -(-int(r["channel"]["statistics"].get("videoCount", 0)) // 50)) for r in ok)
    print(f"roster URLs {len(rows)} | resolved {len(ok)} | videos {n} | history pages {pages}")
    for r in res:
        if not r["channel"]:
            print("  UNRESOLVED row", r["row"], r["roster_url"], r["error"])


def playlist(pid, stop_before=None):
    items, token, pages, err = [], "", 0, ""
    while pages < MAX_PAGES:
        p = dict(part="snippet,contentDetails", playlistId=pid, maxResults=50)
        if token:
            p["pageToken"] = token
        r = api("playlistItems", **p)
        if "_error" in r:
            err = r["_reason"]
            break
        pages += 1
        items += r.get("items", [])
        token = r.get("nextPageToken", "")
        if not token:
            break
        if stop_before and r.get("items") and min(
                i["contentDetails"].get("videoPublishedAt", "9") for i in r["items"]) < stop_before:
            break
    return items, bool(token), err


def pub(i):
    return i["contentDetails"].get("videoPublishedAt") or ""


def videos_one(cid):
    d = os.path.join(DATA, "videos")
    path = os.path.join(d, f"{cid}.json")
    if os.path.exists(path) and not REFRESH:
        return load(path)
    items, truncated, err = playlist("UU" + cid[2:])
    public = sorted((i for i in items if pub(i)), key=pub, reverse=True)
    out = {"channel_id": cid, "fetched_at": now(), "uploads_error": err, "history_truncated": truncated,
           "uploads": [{"id": i["contentDetails"]["videoId"], "published": pub(i), "title": i["snippet"]["title"],
                        "description": i["snippet"].get("description", "")} for i in public],
           "last30": [], "shorts_ids": [], "shorts_error": "", "comments": {}}
    ids = [u["id"] for u in out["uploads"][:30]]
    if ids:
        r = api("videos", part="snippet,contentDetails,statistics,paidProductPlacementDetails,status,liveStreamingDetails",
                id=",".join(ids))
        if "_error" in r:
            raise RuntimeError(f"videos.list {cid}: {r['_reason']}")
        out["last30"] = sorted(r["items"], key=lambda v: v["snippet"]["publishedAt"], reverse=True)
        sh, _, serr = playlist("UUSH" + cid[2:], stop_before=min(u["published"] for u in out["uploads"][:30]))
        out["shorts_ids"] = [i["contentDetails"]["videoId"] for i in sh]
        out["shorts_error"] = serr
        for vid in ids if COMMENTS else []:
            c = api("commentThreads", part="snippet", videoId=vid, order="relevance", maxResults=5,
                    textFormat="plainText")
            if "_error" in c:
                out["comments"][vid] = {"error": c["_reason"]}
                continue
            own = []
            for t in c.get("items", []):
                s = t["snippet"]["topLevelComment"]["snippet"]
                if (s.get("authorChannelId") or {}).get("value") == cid:  # creator's own comments only
                    own.append(s.get("textDisplay", ""))
            out["comments"][vid] = {"creator_comments": own}
    save(path, out)
    return out


def paid_history(cid):
    """Official paid-promotion flag for every upload older than the last 30."""
    path = os.path.join(DATA, "paid_flags", f"{cid}.json")
    if os.path.exists(path) and not REFRESH:
        return
    ups = load(os.path.join(DATA, "videos", f"{cid}.json"))["uploads"][30:]
    flagged, checked = [], 0
    for k in range(0, len(ups), 50):
        r = api("videos", part="paidProductPlacementDetails", id=",".join(u["id"] for u in ups[k:k + 50]))
        if "_error" in r:
            raise RuntimeError(f"paid flags {cid}: {r['_reason']}")
        checked += len(r["items"])
        flagged += [v["id"] for v in r["items"]
                    if (v.get("paidProductPlacementDetails") or {}).get("hasPaidProductPlacement")]
    save(path, {"channel_id": cid, "fetched_at": now(), "older_uploads": len(ups), "checked": checked,
                "flagged": flagged})


def videos():
    size = {}
    os.makedirs(os.path.join(DATA, "channels"), exist_ok=True)
    for f in sorted(os.listdir(os.path.join(DATA, "channels"))):
        r = load(os.path.join(DATA, "channels", f))
        if r["channel"]:
            size[r["channel"]["id"]] = int(r["channel"]["statistics"].get("videoCount", 0))
    cids = sorted(size, key=size.get)  # smallest first, so a limited quota completes the most channels
    failed = []

    def run(c):
        try:
            videos_one(c)
            paid_history(c)
        except Quota as e:
            failed.append((c, "QUOTA " + str(e)[:80]))
        except Exception as e:
            failed.append((c, repr(e)[:200].replace(KEY, "<key>")))

    with ThreadPoolExecutor(8) as ex:
        list(ex.map(run, cids))
    used = open(usage_path()).read() if os.path.exists(usage_path()) else "0"
    quota = sum(f[1].startswith("QUOTA") for f in failed)
    print(f"videos + paid flags: {len(cids) - len(failed)}/{len(cids)} channels done; {quota} wait for quota; units used {used}")
    for f in failed:
        if not f[1].startswith("QUOTA"):
            print("  FAILED", *f)


if __name__ == "__main__":
    {"channels": channels, "videos": videos}[sys.argv[1]]()
