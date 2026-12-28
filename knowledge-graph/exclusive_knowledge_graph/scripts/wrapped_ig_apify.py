"""2026 OP Wrapped: Instagram reel views with Apify (apidojo/instagram-scraper, $0.0005 per reel on the free plan).

  python3 -B wrapped_ig_apify.py fetch     # runs batches (resumable: a saved batch is never paid for again)
  python3 -B wrapped_ig_apify.py csv       # builds the CSVs from the saved batches

Input: the user's link list (unzipped into opraah_data/wrapped_2026/reel_links_zip/). Each unique reel is fetched once.
Tokens come from insta_scraper/.env.example (apify_api1, apify_api2) and are never printed or saved.
Each Apify account is on the free plan ($5 a month), so batches are split across the two accounts with a charge cap per run.
"""
import csv, json, os, re, sys, threading, time, urllib.error, urllib.request
from datetime import datetime, timedelta, timezone
from statistics import median

DOWN = os.path.expanduser("~/Downloads")
OUT = os.path.join(DOWN, "opraah_data", "wrapped_2026")
LINKS = os.path.join(OUT, "final_links_zip", "all_176_FINAL_MAIN_ONLY_verified_2026.csv")          # user's final list (6,624 rows)
LINKS_SUMMARY = os.path.join(OUT, "final_links_zip", "all_176_FINAL_MAIN_ONLY_verified_summary.csv")  # handle -> vendor code
OLD_LINKS = os.path.join(OUT, "reel_links_zip", "all_176_creators_reels_PERFECT_main_only.csv")      # earlier list (post time, author)
RAW = os.path.join(OUT, "apify_reel_scraper")        # apify/instagram-reel-scraper results (views = Instagram plays)
ACTOR = "apify~instagram-reel-scraper"
PRICE = 0.0026                                      # per reel returned, + $0.001 per run (free plan)
BATCH = 500
TIERS = [60, 70, 80, 90, 100, 150, 200, 400]   # reels per creator, spread evenly over the year; first tier fits the free credit
CAP = 4.92                                          # stop each account just under its $5.00 free-plan limit
ACCOUNTS = ["apify_api1", "apify_api2", "apify_api3", "apify_api4", "apify_api5", "apify_api6", "apify_api7", "apify_api8"]
IST = timezone(timedelta(hours=5, minutes=30))
ENV = "\n".join(open(p).read() for p in (os.path.join(DOWN, "opraah_data", "insta_scraper", ".env.example"),   # moved here 11 Dec 2026
                                          os.path.join(DOWN, "insta_scraper", ".env.example")) if os.path.exists(p))   # user added apify_api4 here
TOK = dict(reversed(re.findall(r"^(apify_api\d+)=(\S+)", ENV, re.M)))   # every apify_apiN key found (first file wins)


def log(*a):
    print(datetime.now(IST).strftime("%H:%M:%S"), *a, flush=True)


def call(tok, method, url, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None, method=method,
                                 headers={"Authorization": "Bearer " + tok, "Content-Type": "application/json"})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            msg = e.read().decode("utf-8", "replace")
            for t in TOK.values():
                msg = msg.replace(t, "<token>")
            if e.code in (400, 401, 402, 403, 404):
                raise RuntimeError(f"HTTP {e.code}: {msg[:300]}")
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            pass
        time.sleep(5 * 2 ** attempt)
    raise RuntimeError("Apify API unreachable after retries")


def links():
    """Final list rows, normalised (vendor code from its summary; post time and author from the earlier list when known)."""
    with open(LINKS_SUMMARY, encoding="utf-8-sig") as f:
        vc = {r["instagram_handle"]: r["vendor_code"] for r in csv.DictReader(f)}
    with open(OLD_LINKS, encoding="utf-8-sig") as f:
        old = {re.search(r"/reel/([A-Za-z0-9_-]+)", r["reel_link"]).group(1): r for r in csv.DictReader(f)}
    with open(LINKS, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        o = old.get(re.search(r"/reel/([A-Za-z0-9_-]+)", r["reel_link"]).group(1), {})
        r["vendor_code"] = vc.get(r["instagram_handle"], "")
        r["posted_time"] = o.get("posted_time", "")
        r["primary_author_username"] = o.get("primary_author_username", "")
        r["collab_with"] = o.get("collab_with", "")
    codes = list(dict.fromkeys(re.search(r"/reel/([A-Za-z0-9_-]+)", r["reel_link"]).group(1) for r in rows))
    return rows, codes


def spent(tok):
    lim = call(tok, "GET", "https://api.apify.com/v2/users/me/limits")["data"]
    return lim["current"].get("monthlyUsageUsd") or 0.0, lim["limits"].get("maxMonthlyUsageUsd") or 5.0


def priority():
    """Shortcodes in fetch order: every creator's first 34 reels (spread over the year), then more per creator, tier by tier."""
    rows, codes = links()
    by = {}
    for r in rows:
        by.setdefault(r["vendor_code"], []).append(re.search(r"/reel/([A-Za-z0-9_-]+)", r["reel_link"]).group(1))
    order, seen = [], set()
    for K in TIERS:
        for v in by.values():
            n = len(v)
            pick = v if n <= K else [v[round(i * (n - 1) / (K - 1))] for i in range(K)]
            for c in pick:
                if c not in seen:
                    seen.add(c)
                    order.append(c)
    order += [c for c in codes if c not in seen]
    return order


def requested():
    done = set()
    for p in os.listdir(RAW) if os.path.isdir(RAW) else []:
        if p.endswith(".json"):
            done.update(json.load(open(os.path.join(RAW, p), encoding="utf-8"))["requested"])
    return done


LOCK = threading.Lock()


def run_batch(acct, b, tag):
    """One Apify run for the reels in b on account acct; saved as one batch file. Returns items."""
    tok = TOK[acct]
    cap = round(len(b) * PRICE + 0.002, 4)
    run = call(tok, "POST", f"https://api.apify.com/v2/acts/{ACTOR}/runs?maxTotalChargeUsd={cap}&memory=1024",
               {"username": [f"https://www.instagram.com/reel/{c}/" for c in b], "resultsLimit": 1})["data"]
    log(f"{tag}: {len(b)} reels on {acct}, run {run['id']}")
    return save_run(acct, tok, run["id"], b, tag)


def save_run(acct, tok, run_id, b, tag):
    while True:
        st = call(tok, "GET", f"https://api.apify.com/v2/actor-runs/{run_id}")["data"]
        if st["status"] not in ("READY", "RUNNING", "ABORTING"):
            break
        time.sleep(20)
    items, off = [], 0
    while True:
        page = call(tok, "GET", f"https://api.apify.com/v2/datasets/{st['defaultDatasetId']}/items?clean=1&offset={off}&limit=1000")
        items += page
        off += len(page)
        if len(page) < 1000:
            break
    path = os.path.join(RAW, f"batch-{tag}.json")
    json.dump({"batch": tag, "account": acct, "run_id": run_id, "status": st["status"], "requested": b,
               "finished_at": st.get("finishedAt"), "charged": st.get("chargedEventCounts"), "items": items},
              open(path + ".tmp", "w", encoding="utf-8"), ensure_ascii=False)
    os.replace(path + ".tmp", path)
    ok = sum(1 for i in items if isinstance(i, dict) and i.get("videoPlayCount") is not None)
    log(f"batch {tag}: status {st['status']}, {len(items)} items, {ok} with views, charged {st.get('chargedEventCounts')}")
    return st["status"], items


def fetch():
    """All accounts work in parallel, one run each at a time, taking the next reels in priority order."""
    os.makedirs(RAW, exist_ok=True)
    order = priority()
    taken = set(requested())
    stamp = datetime.now(IST).strftime("%H%M")

    def worker(acct):
        n = 0
        while True:
            used, mx = spent(TOK[acct])
            left = min(CAP, mx) - used
            with LOCK:
                todo = [c for c in order if c not in taken]
                size = min(BATCH, int((left - 0.002) / PRICE), len(todo))
                if size < 50 and not (todo and size == len(todo) and size > 0):
                    log(f"{acct}: done ({'limit reached' if todo else 'no reels left'}, ${left:.2f} left)")
                    return
                b = todo[:size]
                taken.update(b)
            n += 1
            try:
                status, items = run_batch(acct, b, f"{stamp}-{acct[-1]}-{n:02d}")
            except Exception as e:
                log(f"{acct}: ERROR {str(e)[:200]}; giving its reels back")
                with LOCK:
                    taken.difference_update(b)
                return
            if status != "SUCCEEDED" and not items:
                log(f"STOP {acct}: run ended {status} with no items")
                with LOCK:
                    taken.difference_update(b)
                return

    skip = set(sys.argv[sys.argv.index("--skip") + 1].split(",")) if "--skip" in sys.argv else set()
    threads = [threading.Thread(target=worker, args=(a,)) for a in ACCOUNTS if a not in skip]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    left = [c for c in order if c not in requested()]
    log(f"parallel fetch finished: {len(order) - len(left)} of {len(order)} reels requested, {len(left)} not requested")


def recover(acct, run_id):
    """Save the dataset of a run that was started by a stopped process (no second charge)."""
    tok = TOK[acct]
    st = call(tok, "GET", f"https://api.apify.com/v2/actor-runs/{run_id}")["data"]
    inp = call(tok, "GET", f"https://api.apify.com/v2/key-value-stores/{st['defaultKeyValueStoreId']}/records/INPUT")
    b = [re.search(r"/reel/([A-Za-z0-9_-]+)", u).group(1) for u in inp["username"]]
    save_run(acct, tok, run_id, b, f"recovered-{run_id[:6]}")


def num(v):
    return int(v) if isinstance(v, (int, float)) else ""


def build_csv():
    from collections import Counter
    rows, codes = links()
    got, err, asked, when = {}, {}, set(), ""
    for p in sorted(os.listdir(RAW)):
        if not p.endswith(".json"):
            continue
        d = json.load(open(os.path.join(RAW, p), encoding="utf-8"))
        asked.update(d["requested"])
        when = max(when, d.get("finished_at") or "")
        for it in d["items"]:
            if not isinstance(it, dict):
                continue
            c = it.get("shortCode") or (re.search(r"/reel/([A-Za-z0-9_-]+)", it.get("inputUrl") or it.get("url") or "") or [0, ""])[1]
            if c and it.get("shortCode"):
                got[c] = it
            elif c:
                err[c] = it.get("error") or "error"
    out, per = [], {}
    for r in rows:
        c = re.search(r"/reel/([A-Za-z0-9_-]+)", r["reel_link"]).group(1)
        it = got.get(c) or {}
        if c not in asked:
            status = "not in the sample (free credit used up)"
        elif not it:
            status = {"restricted_page": "restricted (age-limited or private)"}.get(err.get(c), "not returned (deleted, private or blocked)")
        elif it.get("videoPlayCount") is None:
            status = "no view count returned"
        else:
            status = "ok"
        rec = {"creator": r["creator_name"], "vendor_code": r["vendor_code"], "instagram_handle": r["instagram_handle"],
               "reel_url": f"https://www.instagram.com/reel/{c}/", "shortcode": c, "posted_date_ist": r["posted_date"],
               "posted_time_ist": r["posted_time"], "primary_author": r["primary_author_username"], "is_collab": r["is_collab"],
               "collab_with": r["collab_with"], "views": num(it.get("videoPlayCount")), "likes": num(it.get("likesCount")),
               "comments": num(it.get("commentsCount")), "duration_s": round(it["videoDuration"], 1) if it.get("videoDuration") else "",
               "paid_partnership_label": ("Yes" if it.get("paidPartnership") else "No") if it else "",
               "caption": (it.get("caption") or "").strip() if it else "",
               "caption_mentions": " ".join("@" + m for m in it.get("mentions") or []) if it else "",
               "hashtags": " ".join("#" + h for h in it.get("hashtags") or []) if it else "",
               "status": status,
               "source": "Apify apify/instagram-reel-scraper (Instagram plays)" if it else ""}
        out.append(rec)
        per.setdefault((r["vendor_code"], r["creator_name"], r["instagram_handle"]), []).append(rec)
    summ = []
    for (vc, name, h), rs in per.items():
        vals = [x["views"] for x in rs if x["views"] != ""]
        n, tried = len(rs), sum(1 for x in rs if not x["status"].startswith("not in the sample"))
        full = tried == n
        avg = sum(vals) / len(vals) if vals else None
        summ.append({"creator": name, "vendor_code": vc, "instagram_handle": h, "reels_in_list": n, "reels_checked": tried,
                     "reels_with_views": len(vals), "coverage": "all reels" if full else "even sample across the year",
                     "views_of_checked_reels": sum(vals), "views_avg": round(avg) if vals else "",
                     "views_median": int(median(vals)) if vals else "", "views_max": max(vals) if vals else "",
                     "views_total_estimated_all_listed_reels": (sum(vals) if full else round(avg * n)) if vals else "",
                     "total_is": ("exact (every reel checked; unavailable reels count as 0)" if full else "estimate = average x reels in list") if vals else "",
                     "collab_reels": sum(x["is_collab"] == "Yes" for x in rs),
                     "paid_partnership_reels": sum(x["paid_partnership_label"] == "Yes" for x in rs),
                     "unavailable": sum(x["status"].startswith(("restricted", "not returned", "no view")) for x in rs),
                     "fetched_utc": when[:19]})
    for name, data in (("instagram_reels_views_since_2026-01-01.csv", out), ("instagram_reels_summary_since_2026-01-01.csv", summ)):
        p = os.path.join(OUT, name)
        with open(p + ".tmp", "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(data[0]))
            w.writeheader()
            w.writerows(data)
        os.replace(p + ".tmp", p)
    log(f"rows {len(out)} | unique reels {len(codes)} | requested {len(asked)} | with views {len(got)} | statuses {dict(Counter(x['status'] for x in out))}")
    log(f"creators {len(summ)} | with views {sum(1 for x in summ if x['reels_with_views'])} | all reels checked {sum(1 for x in summ if x['coverage'] == 'all reels')}")


if __name__ == "__main__":
    if sys.argv[1] == "recover":
        recover(sys.argv[2], sys.argv[3])
    else:
        {"fetch": fetch, "csv": build_csv}[sys.argv[1]]()
