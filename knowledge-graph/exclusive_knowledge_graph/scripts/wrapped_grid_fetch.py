"""2026 OP Wrapped: fetch each creator's MAIN reels (profile Reels grid, trial reels skipped) with views, from Apify.

Shared by Claude and ChatGPT/Codex. Read /Users/varuntyagi/Downloads/opraah_data/insta_scraper/WRAPPED_APIFY_SHARED_LEDGER.md first.

  python3 -B wrapped_grid_fetch.py status                                  # claims, accounts, credit (no spend)
  python3 -B wrapped_grid_fetch.py init                                    # (once) create claims.csv + accounts.csv if missing
  python3 -B wrapped_grid_fetch.py run --agent claude  [--max-creators N] [--dry-run]
  python3 -B wrapped_grid_fetch.py run --agent chatgpt [--max-creators N] [--dry-run]

How duplicates are prevented:
  * a creator row in claims.csv is taken under a file lock (status TODO -> IN_PROGRESS), so two agents never fetch the same creator;
  * an agent only uses Apify accounts that accounts.csv assigns to it (override: --force-account, only if the other agent agreed in the ledger);
  * raw results are saved one file per creator, per agent: grid_fetch/<agent>/<handle>.json, never overwritten.
Apify: apify/instagram-reel-scraper, skipTrialReels=true, onlyPostsNewerThan=2026-01-01 -> only reels on the profile grid (main),
$0.0026 per reel returned + $0.001 per run. Each run has a spend cap (maxTotalChargeUsd). Keys are read from .env.example and never printed.
"""
import argparse, csv, fcntl, json, os, re, sys, time, urllib.error, urllib.request
from datetime import datetime, timedelta, timezone

DOWN = os.path.expanduser("~/Downloads")
W = os.path.join(DOWN, "opraah_data", "wrapped_2026")
G = os.path.join(W, "grid_fetch")
CLAIMS = os.path.join(G, "claims.csv")
ACCTS = os.path.join(G, "accounts.csv")
LOG = os.path.join(G, "run_log.jsonl")
ACTOR = "apify~instagram-reel-scraper"
PRICE, START = 0.0026, 0.001
CAP = 4.92
IST = timezone(timedelta(hours=5, minutes=30))
CLAIM_COLS = ["handle", "creator_name", "vendor_code", "reels_in_full_list", "reels_in_final_list", "assigned_to", "status",
              "claimed_by", "apify_account", "run_id", "reels_returned", "reels_with_views", "charged_usd", "started_ist",
              "finished_ist", "notes"]
# Account split on 14 Dec 2026 (balanced credit). api1 and api4 are used up. Change only after agreeing in the ledger.
ACCT_DEFAULT = [("apify_api1", "none", "used up ($5.02)"), ("apify_api2", "claude", "$2.30 on 14 Dec"),
                ("apify_api3", "chatgpt", "$0.08 on 14 Dec"), ("apify_api4", "none", "used up ($4.92)"),
                ("apify_api5", "claude", "$4.42 on 14 Dec"), ("apify_api6", "claude", "$4.92 on 14 Dec"),
                ("apify_api7", "chatgpt", "$4.92 on 14 Dec"), ("apify_api8", "chatgpt", "$4.92 on 14 Dec")]


def now():
    return datetime.now(IST).strftime("%Y-%m-%d %H:%M:%S")


def tokens():
    toks = {}
    for p in (os.path.join(DOWN, "opraah_data", "insta_scraper", ".env.example"), os.path.join(DOWN, "insta_scraper", ".env.example")):
        if os.path.exists(p):
            for n, t in re.findall(r"^(apify_api\d+)=(\S+)", open(p).read(), re.M):
                toks.setdefault(n, t)
    return toks


TOK = tokens()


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
    return min(CAP, d["limits"]["maxMonthlyUsageUsd"]) - (d["current"].get("monthlyUsageUsd") or 0)


class Lock:
    """Exclusive lock on claims.csv.lock so only one process edits claims.csv at a time."""
    def __enter__(self):
        os.makedirs(G, exist_ok=True)
        self.f = open(CLAIMS + ".lock", "w")
        fcntl.flock(self.f, fcntl.LOCK_EX)
        return self

    def __exit__(self, *a):
        fcntl.flock(self.f, fcntl.LOCK_UN)
        self.f.close()


def read_claims():
    with open(CLAIMS, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write_claims(rows):
    with open(CLAIMS + ".tmp", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=CLAIM_COLS)
        w.writeheader()
        w.writerows(rows)
    os.replace(CLAIMS + ".tmp", CLAIMS)


def init():
    os.makedirs(G, exist_ok=True)
    if not os.path.exists(ACCTS):
        with open(ACCTS, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["apify_account", "owner", "note"])
            w.writerows(ACCT_DEFAULT)
    if not os.path.exists(CLAIMS):
        per = list(csv.DictReader(open(os.path.join(W, "skipped_reels_per_creator_ALL.csv"), encoding="utf-8-sig")))
        vc = {}
        for r in csv.DictReader(open(os.path.join(W, "all36340_zip", "all_176_creators_reels_2026-01-01_to_2026-12-11.csv"), encoding="utf-8-sig")):
            vc.setdefault(r["instagram_handle"], r["vendor_code"])
        # smallest creators first (cheapest, most creators covered); alternate agents so both get a similar workload
        per.sort(key=lambda r: (int(r["reels_in_full_list"]), r["instagram_handle"]))
        rows = []
        for i, r in enumerate(per):
            rows.append({"handle": r["instagram_handle"], "creator_name": r["creator_name"], "vendor_code": vc.get(r["instagram_handle"], ""),
                         "reels_in_full_list": r["reels_in_full_list"], "reels_in_final_list": r["in_final_list_under_this_creator"],
                         "assigned_to": "claude" if i % 2 == 0 else "chatgpt", "status": "TODO"})
        write_claims(rows)
    print("claims:", CLAIMS, "| accounts:", ACCTS)


def accounts():
    with open(ACCTS, encoding="utf-8-sig") as f:
        return {r["apify_account"]: r for r in csv.DictReader(f)}


def status():
    rows = read_claims()
    from collections import Counter
    print("claims by status:", dict(Counter(r["status"] for r in rows)))
    for a in ("claude", "chatgpt"):
        mine = [r for r in rows if r["assigned_to"] == a]
        todo = [r for r in mine if r["status"] == "TODO"]
        print(f"  {a}: assigned {len(mine)}, TODO {len(todo)} (worst-case cost of TODO ${sum(int(r['reels_in_full_list']) for r in todo) * PRICE:.2f})")
    for a, r in accounts().items():
        try:
            print(f"  {a} owner={r['owner']} usable ${credit_left(a):.2f}")
        except Exception as e:
            print(f"  {a} owner={r['owner']} credit check failed: {str(e)[:60]}")


def take(agent, mine_accounts, max_n, force):
    """Claim the next TODO creator for this agent under the file lock. Returns (row, account) or None."""
    with Lock():
        rows = read_claims()
        for r in rows:
            if r["status"] != "TODO" or r["assigned_to"] != agent:
                continue
            limit = min(int(r["reels_in_full_list"]) + 25, 3000)
            cap = round(limit * PRICE + START + 0.002, 4)
            acct = next((a for a in mine_accounts if credit_left(a) >= cap), None)
            if not acct:
                continue                      # too big for any account right now; a smaller creator may still fit
            r.update(status="IN_PROGRESS", claimed_by=agent, apify_account=acct, started_ist=now())
            write_claims(rows)
            return r, acct, limit, cap
    return None


def finish(handle, **kv):
    with Lock():
        rows = read_claims()
        for r in rows:
            if r["handle"] == handle:
                r.update(kv)
        write_claims(rows)


def run(agent, max_creators, dry, force_acct):
    own = [a for a, r in accounts().items() if r["owner"] == agent and a in TOK] if not force_acct else force_acct.split(",")
    print(f"agent {agent} uses accounts {own}")
    if not own:
        sys.exit("no Apify account is assigned to this agent in accounts.csv")
    os.makedirs(os.path.join(G, agent), exist_ok=True)
    done = 0
    while done < max_creators:
        if dry:
            rows = [r for r in read_claims() if r["status"] == "TODO" and r["assigned_to"] == agent]
            for r in rows[:max_creators]:
                print(f"  would fetch @{r['handle']} ({r['reels_in_full_list']} reels in full list, worst case ${int(r['reels_in_full_list']) * PRICE:.2f})")
            return
        got = take(agent, own, max_creators, bool(force_acct))
        if not got:
            print("nothing left to take for this agent (no TODO creator fits the credit of its accounts)")
            return
        r, acct, limit, cap = got
        h = r["handle"]
        try:
            run_ = call(acct, "POST", f"https://api.apify.com/v2/acts/{ACTOR}/runs?maxTotalChargeUsd={cap}&memory=1024",
                        {"username": [h], "resultsLimit": limit, "onlyPostsNewerThan": "2026-01-01", "skipTrialReels": True})["data"]
            while True:
                time.sleep(10)
                st = call(acct, "GET", f"https://api.apify.com/v2/actor-runs/{run_['id']}")["data"]
                if st["status"] not in ("READY", "RUNNING"):
                    break
            items, off = [], 0
            while True:
                page = call(acct, "GET", f"https://api.apify.com/v2/datasets/{st['defaultDatasetId']}/items?clean=1&offset={off}&limit=1000")
                items += page
                off += len(page)
                if len(page) < 1000:
                    break
        except Exception as e:
            finish(h, status="TODO", claimed_by="", apify_account="", notes=f"{now()} {agent} error, released: {str(e)[:120]}")
            print("ERROR", h, str(e)[:120])
            return
        p = os.path.join(G, agent, f"{h}.json")
        if os.path.exists(p):                      # never overwrite another result
            p = p.replace(".json", f".{int(time.time())}.json")
        json.dump({"handle": h, "agent": agent, "account": acct, "run_id": run_["id"], "status": st["status"], "input_limit": limit,
                   "charged": st.get("chargedEventCounts"), "usd": st.get("usageTotalUsd"), "finished_at": st.get("finishedAt"), "items": items},
                  open(p, "w", encoding="utf-8"), ensure_ascii=False)
        ok = sum(1 for i in items if isinstance(i, dict) and i.get("videoPlayCount") is not None)
        n = sum(1 for i in items if isinstance(i, dict) and i.get("shortCode"))
        finish(h, status="DONE" if st["status"] == "SUCCEEDED" else f"CHECK ({st['status']})", run_id=run_["id"], reels_returned=n,
               reels_with_views=ok, charged_usd=st.get("usageTotalUsd") or "", finished_ist=now())
        with open(LOG, "a") as f:
            f.write(json.dumps({"t": now(), "agent": agent, "handle": h, "account": acct, "run_id": run_["id"], "reels": n, "with_views": ok,
                                "usd": st.get("usageTotalUsd")}) + "\n")
        print(f"{now()} @{h}: {n} main reels, {ok} with views, ${st.get('usageTotalUsd')} on {acct}")
        done += 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["status", "init", "run"])
    ap.add_argument("--agent", choices=["claude", "chatgpt"])
    ap.add_argument("--max-creators", type=int, default=10**6)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force-account", default="")
    a = ap.parse_args()
    if a.cmd == "init":
        init()
    elif a.cmd == "status":
        status()
    else:
        if not a.agent:
            sys.exit("--agent is required")
        run(a.agent, a.max_creators, a.dry_run, a.force_account)
