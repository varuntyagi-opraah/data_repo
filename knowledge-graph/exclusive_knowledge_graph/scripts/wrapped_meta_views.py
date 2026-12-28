"""2026 OP Wrapped: reel play counts from the Instagram Graph API "Business Discovery" (free, official), per creator.

Uses the user's Meta app system-user token (meta_token) and the Instagram account assigned to it, never printed. For each creator handle in
list A it pages through the profile's media (50 per call) back to 1 Jan 2026 and saves permalink, timestamp, view_count (= play count),
like_count, comments_count, media_product_type. Business Discovery lists trial reels too, so it cannot tell trial from main; it is only a
view-count source. Works only for Business / Creator accounts; others return an error that is saved.

  python3 -B wrapped_meta_views.py status
  python3 -B wrapped_meta_views.py run [--max-creators N]      # resumable: a creator with a saved file is skipped

Rate limit: the response header x-app-usage reports call_count (percent of the hourly quota). The script pauses when it is above 55 percent
and sleeps 20 minutes on any rate-limit error; 12 s between calls. Output: ~/Downloads/opraah_data/wrapped_2026/meta_views/<handle>.json
"""
import argparse, csv, glob, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

DOWN = os.path.expanduser("~/Downloads")
W = os.path.join(DOWN, "opraah_data", "wrapped_2026")
OUT = os.path.join(W, "meta_views")
LISTA = os.path.join(W, "all36340_zip", "all_176_creators_reels_2026-01-01_to_2026-12-11.csv")
IST = timezone(timedelta(hours=5, minutes=30))
FIELDS = "media_product_type,permalink,timestamp,view_count"      # light: fewer fields = less processing time per call (Meta limits total processing time)
STOP = "2026-01-01"
ENV = "\n".join(open(p).read() for p in (os.path.join(DOWN, "opraah_data", "insta_scraper", ".env.example"),
                                          os.path.join(DOWN, "insta_scraper", ".env.example")) if os.path.exists(p))
K = lambda k: re.search(rf"^{k}=(\S+)", ENV, re.M).group(1)
TOKEN, SECRET, VER = K("meta_token"), K("meta_app_secret"), K("META_GRAPH_VERSION")
IG = "17841453533786569"                      # Instagram account assigned to the system user (needed as the Business Discovery caller)
usage = {"pct": 0}


def say(*a):
    print(datetime.now(IST).strftime("%H:%M:%S"), *a, flush=True)


def scrub(s):
    return str(s).replace(TOKEN, "<token>").replace(SECRET, "<secret>")


def graph(fields):
    url = f"https://graph.facebook.com/{VER}/{IG}?" + urllib.parse.urlencode({"fields": fields, "access_token": TOKEN})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=90) as r:
                try:
                    u = json.loads(r.headers.get("x-app-usage") or "{}")
                    usage["pct"] = max(u.get("call_count", 0), u.get("total_time", 0), u.get("total_cputime", 0))   # the highest of the three limits
                except Exception:
                    pass
                return json.loads(r.read()), None
        except urllib.error.HTTPError as e:
            err = {}
            try:
                err = json.loads(e.read().decode() or "{}").get("error", {})
            except Exception:
                pass
            if err.get("code") in (4, 17, 32, 613, 80002, 80004) or "limit" in scrub(err.get("message", "")).lower():
                say("rate limit reached, NO calls for 60 minutes (retrying while blocked keeps the usage high):", scrub(err.get("message", ""))[:100])
                time.sleep(3600)
                continue
            return None, err
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            time.sleep(10 * (attempt + 1))
    return None, {"message": "network error after retries"}


def pull(handle, stop=STOP, fields=None):
    items, after, calls, mc, fol = [], None, 0, None, None
    while True:
        inner = "media.limit(50)" if not after else f"media.after({after}).limit(50)"
        r, err = graph(f"business_discovery.username({handle}){{username,followers_count,media_count,{inner}{{{fields or FIELDS}}}}}")
        calls += 1
        if usage["pct"] >= 90:
            say(f"usage {usage['pct']}% of the limit (highest of call_count / total_time): pausing 6 minutes")
            time.sleep(360)
        if err:
            return {"handle": handle, "error": scrub(err.get("message", "")), "code": err.get("code"), "calls": calls, "items": items}
        bd = r["business_discovery"]
        mc, fol = bd.get("media_count"), bd.get("followers_count")
        m = bd["media"]
        items += m["data"]
        after = (m.get("paging") or {}).get("cursors", {}).get("after")
        if not m["data"] or m["data"][-1]["timestamp"][:10] < stop or not after:
            break
        time.sleep(20)                          # gentle: at most about 180 calls an hour
    return {"handle": handle, "error": "", "calls": calls, "media_count": mc, "followers_count": fol,
            "fetched_ist": datetime.now(IST).strftime("%Y-%m-%d %H:%M:%S"), "items": items}


def claimed_in_progress():
    """Shortcodes another worker (Apify batch or ChatGPT's private worker) has claimed and not finished: do not fetch them here."""
    out = set()
    for p in glob.glob(os.path.join(W, "views_fetch", "batches", "*.json")):
        try:
            d = json.load(open(p, encoding="utf-8"))
        except Exception:
            continue
        if str(d.get("status", "")).startswith("IN_PROGRESS"):
            out.update(d.get("requested", []))
    return out


def missing_map():
    """creator handle -> {shortcode: posted_date} of list-A reels that do NOT have a play count yet (read from play_counts_all_reels.csv).
    Reels that already have a play count are never wanted: creators with none missing are skipped, paging stops at the oldest missing reel,
    and only the missing reels are saved."""
    out, busy = {}, claimed_in_progress()
    for r in csv.DictReader(open(os.path.join(W, "play_counts_all_reels.csv"), encoding="utf-8-sig")):
        c = re.search(r"/reel/([A-Za-z0-9_-]+)", r["reel_link"]).group(1)
        if r["status"] != "ok" and c not in busy:
            out.setdefault(r["instagram_handle"], {})[c] = r["posted_date"]
    return out


def handles():
    """Creators this job may fetch, in order: first the ones the plan gives to META (most missing reels first), then the APIFY_BY_LINK creators
    that still have missing reels (Apify credit is used up). INSTAGRAM_PRIVATE (ChatGPT) creators are never fetched here. Reels already
    counted or claimed by anyone are dropped per creator at fetch time."""
    m = missing_map()
    plan = os.path.join(W, "source_plan.csv")
    src = {r["handle"]: r["assigned_source"] for r in csv.DictReader(open(plan, encoding="utf-8-sig"))} if os.path.exists(plan) else {}
    meta = sorted((h for h in m if src.get(h) == "META"), key=lambda h: -len(m[h]))
    rest = sorted((h for h in m if src.get(h) == "APIFY_BY_LINK"), key=lambda h: -len(m[h]))
    return meta + rest


def claim_file(h):
    return os.path.join(W, "views_fetch", "batches", f"meta-{h}.json")


def claim(h, want):
    """Mark this creator's missing reels as taken (IN_PROGRESS_META) in the shared batch folder, so no other worker fetches them."""
    os.makedirs(os.path.dirname(claim_file(h)), exist_ok=True)
    json.dump({"id": f"meta-{h}", "agent": "claude", "account": "meta_business_discovery", "status": "IN_PROGRESS_META",
               "requested": sorted(want), "items": [], "claimed_ist": datetime.now(IST).strftime("%Y-%m-%d %H:%M:%S")}, open(claim_file(h), "w"))


def release(h):
    """Release the claim when done: reels Meta could not read go back to the pool; the ones it read are counted via meta_views/<handle>.json."""
    p = claim_file(h)
    if os.path.exists(p):
        d = json.load(open(p))
        d["status"] = "RELEASED"
        d["released_ist"] = datetime.now(IST).strftime("%Y-%m-%d %H:%M:%S")
        json.dump(d, open(p, "w"))


YT_OUT = os.path.join(W, "meta_views_ytig")
YT_FIELDS = "media_product_type,permalink,timestamp,view_count,like_count,comments_count,caption"


def yt_handles():
    """Instagram handles of the YouTube-tab creators (plus 'Needs verification'); their reel links are NOT in any list, Business Discovery finds them."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import wrapped_yt
    sheet = wrapped_yt.read_xlsx(wrapped_yt.SHEET)
    out = {}
    for tab in ("YouTube", "Needs verification"):
        for r in sheet.get(tab, []):
            m = re.search(r"instagram\.com/([A-Za-z0-9._]+)", r.get("Instagram") or "")
            if m:
                out[m.group(1).lower().rstrip(".")] = (r.get("Creator name"), r.get("Vendor code"), tab)
    return out


def run_youtubers(maxn):
    os.makedirs(YT_OUT, exist_ok=True)
    hs = yt_handles()
    say(f"YouTuber Instagram accounts: {len(hs)}")
    n = 0
    for h, (name, vc, tab) in sorted(hs.items()):
        p = os.path.join(YT_OUT, h + ".json")
        if os.path.exists(p):
            continue
        # one owner per YouTuber account: the first of Meta / Apify to create the claim file keeps it (O_EXCL is atomic)
        cdir = os.path.join(W, "ytig_claims")
        os.makedirs(cdir, exist_ok=True)
        try:
            os.close(os.open(os.path.join(cdir, h + ".claim"), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            say(f"@{h}: already claimed by the Apify job, skipped")
            continue
        d = pull(h, STOP, YT_FIELDS)
        d["items"] = [i for i in d["items"] if i.get("media_product_type") == "REELS" and i["timestamp"][:10] >= STOP]
        d.update(creator=name, vendor_code=vc, sheet_tab=tab)
        json.dump(d, open(p + ".tmp", "w", encoding="utf-8"), ensure_ascii=False)
        os.replace(p + ".tmp", p)
        got = sum(1 for i in d["items"] if i.get("view_count") is not None)
        say(f"@{h} ({name}): {'ERROR ' + d['error'][:80] if d['error'] else str(got) + ' reels with views since 1 Jan 2026, ' + str(d['calls']) + ' calls'} | quota {usage['pct']}%")
        n += 1
        if n >= maxn:
            break
    say("run finished (youtubers)")


def status():
    hs = handles()
    done = [h for h in hs if os.path.exists(os.path.join(OUT, h + ".json"))]
    errs = [h for h in done if json.load(open(os.path.join(OUT, h + ".json")))["error"]]
    print(f"creators {len(hs)} | saved {len(done)} | with error {len(errs)} | left {len(hs) - len(done)}")
    for h in errs[:20]:
        print("  error", h, json.load(open(os.path.join(OUT, h + ".json")))["error"][:100])


MISSING = {}


def run(maxn):
    os.makedirs(OUT, exist_ok=True)
    n = 0
    for h in handles():
        p = os.path.join(OUT, h + ".json")
        if os.path.exists(p):
            continue
        want = missing_map().get(h)                     # refreshed before EVERY creator: reels fetched or claimed by anyone meanwhile are dropped
        if not want:
            say(f"@{h}: nothing missing any more (fetched by another source), skipped")
            continue
        claim(h, want)
        d = pull(h, min(want.values()))
        d["items"] = [i for i in d["items"] if (re.search(r"/(?:reel|p)/([A-Za-z0-9_-]+)", i.get("permalink", "")) or [0, ""])[1] in want]
        d["kept_only_missing"] = True
        d["missing_wanted"] = len(want)
        json.dump(d, open(p + ".tmp", "w", encoding="utf-8"), ensure_ascii=False)
        os.replace(p + ".tmp", p)
        release(h)
        got = sum(1 for i in d["items"] if i.get("view_count") is not None)
        say(f"@{h}: {'ERROR ' + d['error'][:80] if d['error'] else str(got) + ' of ' + str(len(want)) + ' missing reels got a view count, ' + str(d['calls']) + ' calls'} | quota {usage['pct']}%")
        n += 1
        if n >= maxn:
            break
    say("run finished")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["status", "run", "run-youtubers"])
    ap.add_argument("--max-creators", type=int, default=10**6)
    a = ap.parse_args()
    status() if a.cmd == "status" else (run_youtubers(a.max_creators) if a.cmd == "run-youtubers" else run(a.max_creators))
