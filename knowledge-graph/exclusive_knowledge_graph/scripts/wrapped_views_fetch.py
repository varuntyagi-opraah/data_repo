"""2026 OP Wrapped: play counts (views) for every reel in the full list A, fetched BY LINK with Apify, in parallel batches.

Shared by Claude and ChatGPT/Codex. Read /Users/varuntyagi/Downloads/opraah_data/insta_scraper/WRAPPED_APIFY_SHARED_LEDGER.md first.
The trial / main question is NOT part of this job: every reel gets its play count, whatever it is.

  python3 -B wrapped_views_fetch.py status                       # what is done / claimed / left, live credit (spends nothing)
  python3 -B wrapped_views_fetch.py init                         # (once) writes views_fetch/order.txt, the fixed fetch order
  python3 -B wrapped_views_fetch.py run --agent claude  [--max-batches N]
  python3 -B wrapped_views_fetch.py run --agent chatgpt [--max-batches N]
  python3 -B wrapped_views_fetch.py recover                      # saves results of batches whose process was stopped (no second charge)
  python3 -B wrapped_views_fetch.py merge                        # builds the all-reels play-count CSV from every result file

No duplicates: a batch (up to 500 next reels in order.txt that nobody has taken) is written to views_fetch/batches/ under a file lock
BEFORE any money is spent; every reel already in any batch file is skipped. One worker thread per Apify account the agent owns
(accounts.csv), so an agent's accounts run in parallel. Each run has a spend cap. Keys are read from .env.example, never printed.
Apify actor apify/instagram-reel-scraper: $0.0026 per reel returned + $0.001 per run.
"""
import argparse, collections, csv, fcntl, glob, json, os, re, sys, threading, time, urllib.error, urllib.request
from datetime import datetime, timedelta, timezone

DOWN = os.path.expanduser("~/Downloads")
W = os.path.join(DOWN, "opraah_data", "wrapped_2026")
V = os.path.join(W, "views_fetch")
BATCHES = os.path.join(V, "batches")
ORDER = os.path.join(V, "order.txt")
LISTA = os.path.join(W, "all36340_zip", "all_176_creators_reels_2026-01-01_to_2026-12-11.csv")
ACCTS = os.path.join(W, "grid_fetch", "accounts.csv")           # owner of each Apify account (shared with the grid-fetch setup)
ACTOR = "apify~instagram-reel-scraper"
PRICE, START, CAP, BATCH = 0.0026, 0.001, 9999, 500          # no fixed cap: each account is used up to its own monthly limit minus a 1-cent margin (the user raised some limits)
TIERS = [10, 20, 30, 40, 50, 60, 80, 100, 150, 200, 300, 500, 1000, 5000]   # reels per creator, spread evenly over the year
IST = timezone(timedelta(hours=5, minutes=30))
LOCK_PATH = os.path.join(V, "claim.lock")
PRINT = threading.Lock()


def now():
    return datetime.now(IST).strftime("%Y-%m-%d %H:%M:%S")


def say(*a):
    with PRINT:
        print(datetime.now(IST).strftime("%H:%M:%S"), *a, flush=True)


def tokens():
    toks = {}
    for p in (os.path.join(DOWN, "opraah_data", "insta_scraper", ".env.example"), os.path.join(DOWN, "insta_scraper", ".env.example")):
        if os.path.exists(p):
            for n, t in re.findall(r"^(apify_api\d+)=(\S+)", open(p).read(), re.M):
                toks.setdefault(n, t)
    return toks


TOK = tokens()
sc = lambda u: re.search(r"/reel/([A-Za-z0-9_-]+)", u).group(1)


def call(acct, method, url, body=None):
    tok = TOK[acct]
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None, method=method,
                                 headers={"Authorization": "Bearer " + tok, "Content-Type": "application/json"})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            msg = e.read().decode("utf-8", "replace").replace(tok, "<token>")
            if e.code in (400, 401, 402, 403, 404):
                raise RuntimeError(f"HTTP {e.code}: {msg[:300]}")
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            pass
        time.sleep(5 * 2 ** attempt)
    raise RuntimeError("Apify unreachable")


def credit_left(acct):
    d = call(acct, "GET", "https://api.apify.com/v2/users/me/limits")["data"]
    return min(CAP, d["limits"]["maxMonthlyUsageUsd"] - 0.01) - (d["current"].get("monthlyUsageUsd") or 0)


def owners():
    with open(ACCTS, encoding="utf-8-sig") as f:
        return {r["apify_account"]: r["owner"] for r in csv.DictReader(f)}


class Lock:
    def __enter__(self):
        os.makedirs(BATCHES, exist_ok=True)
        self.f = open(LOCK_PATH, "w")
        fcntl.flock(self.f, fcntl.LOCK_EX)
        return self

    def __exit__(self, *a):
        fcntl.flock(self.f, fcntl.LOCK_UN)
        self.f.close()


def load_json(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def save_json(p, obj):
    with open(p + ".tmp", "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False)
    os.replace(p + ".tmp", p)


def taken():
    """Every reel already claimed in any batch file (released batches do not count)."""
    t = set()
    for p in glob.glob(os.path.join(BATCHES, "*.json")):
        d = load_json(p)
        if d.get("status") != "RELEASED":
            t.update(d["requested"])
    return t


def have_views():
    """Reels that already have a play count from any earlier work (list C fetch, grid fetch, experiments)."""
    have = set()
    for p in glob.glob(os.path.join(W, "apify_reel_scraper", "*.json")) + glob.glob(os.path.join(W, "grid_fetch", "*", "*.json")):
        for i in load_json(p)["items"]:
            if isinstance(i, dict) and i.get("shortCode") and i.get("videoPlayCount") is not None:
                have.add(i["shortCode"])
    return have


def init():
    os.makedirs(BATCHES, exist_ok=True)
    if os.path.exists(ORDER):
        print("order.txt already exists (the order is fixed once written):", ORDER)
        return
    per, seen = collections.defaultdict(list), set()
    for r in csv.DictReader(open(LISTA, encoding="utf-8-sig")):
        c = sc(r["reel_link"])
        if c not in seen:
            seen.add(c)
            per[r["instagram_handle"]].append((r["posted_date"] + " " + r["posted_time"], c))
    have = have_views()
    rem = {h: [c for _, c in sorted(v) if c not in have] for h, v in per.items()}
    order, done = [], set()
    for K in TIERS:
        for h in sorted(rem):
            v = rem[h]
            pick = v if len(v) <= K else [v[round(i * (len(v) - 1) / (K - 1))] for i in range(K)]
            for c in pick:
                if c not in done:
                    done.add(c)
                    order.append(c)
    open(ORDER, "w").write("\n".join(order) + "\n")
    print(f"order.txt written: {len(order)} reels still need views (of {len(seen)} unique in list A; {len(seen & have)} already had views)")


def read_order():
    return [l.strip() for l in open(ORDER) if l.strip()]


def status():
    order = read_order()
    t = taken()
    files = [load_json(p) for p in glob.glob(os.path.join(BATCHES, "*.json"))]
    by = collections.Counter((d["agent"], d["status"]) for d in files)
    print(f"order: {len(order)} reels | claimed in batches: {len(t & set(order))} | not claimed: {len(set(order) - t)}")
    print("batches by agent/status:", dict(by))
    usd = sum(float(d.get("usd") or 0) for d in files)
    print(f"charged in batches so far: ${usd:.2f}")
    own = owners()
    for a, o in own.items():
        try:
            print(f"  {a} owner={o} usable ${credit_left(a):.2f}")
        except Exception as e:
            print(f"  {a} owner={o} credit check failed")


ALLOWED = None            # optional set of shortcodes this run may claim (set by --plan-source)


def counted():
    """Shortcodes that already have a play count in the latest merged CSV: never claimed again."""
    out = set()
    p = os.path.join(W, "play_counts_all_reels.csv")
    if os.path.exists(p):
        for r in csv.DictReader(open(p, encoding="utf-8-sig")):
            if r["status"] == "ok":
                out.add(sc(r["reel_link"]))
    return out


def allowed_by_plan(sources):
    """Shortcodes of list A whose creators ALL have assigned_source in `sources` (source_plan.csv). Reels of other sources are never claimed."""
    plan = {r["handle"]: r["assigned_source"] for r in csv.DictReader(open(os.path.join(W, "source_plan.csv"), encoding="utf-8-sig"))}
    handles = collections.defaultdict(set)
    for r in csv.DictReader(open(LISTA, encoding="utf-8-sig")):
        handles[sc(r["reel_link"])].add(r["instagram_handle"])
    return {c for c, hs in handles.items() if hs and all(plan.get(h) in sources for h in hs)}


def claim(agent, acct):
    with Lock():
        order, t = read_order(), taken() | counted()
        left = credit_left(acct)
        todo = [c for c in order if c not in t and (ALLOWED is None or c in ALLOWED)]
        size = min(BATCH, int((left - START - 0.01) / PRICE), len(todo))
        if size < 5:
            return None
        n = len(glob.glob(os.path.join(BATCHES, "*.json"))) + 1
        b = todo[:size]
        bid = f"b{n:04d}-{agent}-{acct[-1]}"
        d = {"id": bid, "agent": agent, "account": acct, "status": "IN_PROGRESS", "claimed_ist": now(), "requested": b, "run_id": "", "items": []}
        save_json(os.path.join(BATCHES, bid + ".json"), d)
        return d


def finish(path, d, st, items):
    d.update(status="DONE" if st["status"] == "SUCCEEDED" else f"CHECK ({st['status']})", run_id=d["run_id"], usd=st.get("usageTotalUsd"),
             charged=st.get("chargedEventCounts"), finished_at=st.get("finishedAt"), finished_ist=now(), items=items)
    save_json(path, d)
    ok = sum(1 for i in items if isinstance(i, dict) and i.get("videoPlayCount") is not None)
    say(f"{d['id']}: {st['status']}, {len(d['requested'])} requested, {ok} with views, ${st.get('usageTotalUsd')} on {d['account']}")


def fetch_dataset(acct, st):
    items, off = [], 0
    while True:
        page = call(acct, "GET", f"https://api.apify.com/v2/datasets/{st['defaultDatasetId']}/items?clean=1&offset={off}&limit=1000")
        items += page
        off += len(page)
        if len(page) < 1000:
            return items


def worker(agent, acct, max_batches, stop):
    n = 0
    while n < max_batches and not stop.is_set():
        d = claim(agent, acct)
        if not d:
            say(f"{acct}: nothing more to claim (no reels left or credit too low)")
            return
        path = os.path.join(BATCHES, d["id"] + ".json")
        cap = round(len(d["requested"]) * PRICE + START + 0.002, 4)
        try:
            run = call(acct, "POST", f"https://api.apify.com/v2/acts/{ACTOR}/runs?maxTotalChargeUsd={cap}&memory=1024",
                       {"username": [f"https://www.instagram.com/reel/{c}/" for c in d["requested"]], "resultsLimit": 1})["data"]
            d["run_id"] = run["id"]
            save_json(path, d)                                  # run id saved at once so a stopped process can be recovered
            say(f"{d['id']}: {len(d['requested'])} reels on {acct}, run {run['id']}")
            while True:
                time.sleep(15)
                st = call(acct, "GET", f"https://api.apify.com/v2/actor-runs/{run['id']}")["data"]
                if st["status"] not in ("READY", "RUNNING"):
                    break
            finish(path, d, st, fetch_dataset(acct, st))
        except Exception as e:
            say(f"{acct}: ERROR {str(e)[:150]}")
            if not d.get("run_id"):                             # nothing was started: give the reels back
                d["status"] = "RELEASED"
                save_json(path, d)
            return
        n += 1


def run(agent, max_batches, only="", plan_source=""):
    global ALLOWED
    if plan_source:
        ALLOWED = allowed_by_plan(set(plan_source.split(",")))
        say(f"restricted to creators with assigned_source in {plan_source}: {len(ALLOWED)} reels eligible")
    own = owners()
    mine = [a for a, o in own.items() if o == agent and a in TOK and (not only or a in only.split(","))]
    say(f"agent {agent}: accounts {mine}; one parallel worker per account")
    if not mine:
        sys.exit("no Apify account assigned to this agent in accounts.csv")
    stop = threading.Event()
    ts = [threading.Thread(target=worker, args=(agent, a, max_batches, stop)) for a in mine]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    say("run finished")


def recover():
    for p in sorted(glob.glob(os.path.join(BATCHES, "*.json"))):
        d = load_json(p)
        if d["status"] == "IN_PROGRESS" and d.get("run_id"):
            acct = d["account"]
            while True:
                st = call(acct, "GET", f"https://api.apify.com/v2/actor-runs/{d['run_id']}")["data"]
                if st["status"] not in ("READY", "RUNNING"):
                    break
                time.sleep(10)
            finish(p, d, st, fetch_dataset(acct, st))
        elif d["status"] == "IN_PROGRESS":
            d["status"] = "RELEASED"
            save_json(p, d)
            say(d["id"], "had no run: released")


def merge():
    """One row per reel of list A with its play count, from every result file (the newest fetch wins)."""
    best = {}
    extra = {}                 # per reel: song, caption, hashtags, mentions, paid label, each from the NEWEST source that has a non-empty value

    def take(it, src, when):
        c = it.get("shortCode")
        if not c:
            return
        # (1) descriptive fields are chosen field by field, so a newer record without them never wipes an older one that has them
        m = it.get("musicInfo") or {}
        song = "original audio" if m.get("uses_original_audio") else " - ".join(x for x in (m.get("song_name"), m.get("artist_name")) if x)
        cand = {"song": song, "caption": (it.get("caption") or "").strip(), "hashtags": " ".join("#" + h for h in it.get("hashtags") or []),
                "mentions": " ".join("@" + x for x in it.get("mentions") or []),
                "paid": ("Yes" if it.get("paidPartnership") else "No") if ("ownerUsername" in it and "videoPlayCount" in it) else ""}
        e = extra.setdefault(c, {})
        for k, v in cand.items():
            if v and (k not in e or (when or "") >= e[k][1]):
                e[k] = (v, when or "")
        # (2) the play count itself: the newest fetch wins
        if it.get("videoPlayCount") is not None and (c not in best or (when or "") >= best[c][5]):
            best[c] = (it["videoPlayCount"], it.get("likesCount"), it.get("commentsCount"), it.get("timestamp", "")[:10], src, when or "", "")
    for p in glob.glob(os.path.join(W, "apify_reel_scraper", "*.json")) + glob.glob(os.path.join(W, "grid_fetch", "*", "*.json")) + glob.glob(os.path.join(BATCHES, "*.json")):
        d = load_json(p)
        for it in d["items"]:
            if isinstance(it, dict):
                take(it, os.path.relpath(p, W), d.get("finished_at"))
    # Meta Business Discovery results (wrapped_meta_views.py): view_count = play count; only reels that had no count are saved there
    for p in glob.glob(os.path.join(W, "meta_views", "*.json")):
        d = load_json(p)
        when = (d.get("fetched_ist") or "").replace(" ", "T")
        for i in d.get("items", []):
            m = re.search(r"/(?:reel|p)/([A-Za-z0-9_-]+)", i.get("permalink", ""))
            if m and i.get("view_count") is not None:
                take({"shortCode": m.group(1), "videoPlayCount": i["view_count"], "likesCount": i.get("like_count"),
                      "commentsCount": i.get("comments_count"), "timestamp": i.get("timestamp", "")}, os.path.relpath(p, W), when)
    ex = lambda c, k: (extra.get(c, {}).get(k) or ("", ""))[0]
    out = os.path.join(W, "play_counts_all_reels.csv")
    tmp = out + f".tmp{os.getpid()}"                     # unique per process: two workers may merge at the same time
    n = got = 0
    with open(tmp, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["creator_name", "vendor_code", "instagram_handle", "reel_link", "posted_date", "posted_time", "is_collab", "collab_with",
                    "play_count", "likes_apify", "comments_apify", "song", "play_count_source_file", "play_count_fetched_utc", "status",
                    "caption", "hashtags", "caption_mentions", "paid_partnership_label"])
        for r in csv.DictReader(open(LISTA, encoding="utf-8-sig")):
            c = sc(r["reel_link"]); b = best.get(c); n += 1; got += bool(b)
            w.writerow([r["creator_name"], r["vendor_code"], r["instagram_handle"], r["reel_link"], r["posted_date"], r["posted_time"], r["is_collab"], r["collab_with"],
                        b[0] if b else "", b[1] if b else "", b[2] if b else "", ex(c, "song") if b else "", b[4] if b else "", b[5] if b else "",
                        "ok" if b else "not fetched yet (or not returned by Apify)",
                        ex(c, "caption") if b else "", ex(c, "hashtags") if b else "", ex(c, "mentions") if b else "", ex(c, "paid") if b else ""])
    os.replace(tmp, out)
    print(f"merge: {n} rows from list A, {got} with a play count, written to {out}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["status", "init", "run", "recover", "merge"])
    ap.add_argument("--agent", choices=["claude", "chatgpt"])
    ap.add_argument("--max-batches", type=int, default=10**6)
    ap.add_argument("--plan-source", default="", help="only claim reels of creators whose assigned_source in source_plan.csv is one of these (comma list), e.g. INSTAGRAM_PRIVATE")
    ap.add_argument("--only", default="", help="comma list of this agent's accounts to start workers for (use when other workers are already running)")
    a = ap.parse_args()
    {"init": init, "status": lambda: status(), "recover": recover, "merge": merge}.get(a.cmd, lambda: run(a.agent, a.max_batches, a.only, a.plan_source) if a.agent else sys.exit("--agent required"))()
