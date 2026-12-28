"""Apify by-profile fetch of the YouTubers' Instagram reels since 1 Jan 2026. Goes through the handles from the END of the
sorted list (Meta goes from the start). One owner per handle via an atomic claim file in W/ytig_claims."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wrapped_views_fetch as F
import wrapped_meta_views as M
W = M.W
OUT = os.path.join(W, "apify_ytig"); CL = os.path.join(W, "ytig_claims")
os.makedirs(OUT, exist_ok=True); os.makedirs(CL, exist_ok=True)
ACCTS = [a for a in sys.argv[1:] if a.startswith("apify_api")] or ["apify_api4", "apify_api6"]
LIMIT = 400
hs = sorted(M.yt_handles())
for h in reversed(hs):
    if os.path.exists(os.path.join(OUT, h + ".json")) or os.path.exists(os.path.join(M.YT_OUT, h + ".json")):
        continue
    acct = max(ACCTS, key=F.credit_left); left = F.credit_left(acct)
    if left < 0.02:
        F.say(f"credit exhausted (best {acct} ${left:.2f}); stopping"); break
    try:
        os.close(os.open(os.path.join(CL, h + ".claim"), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except FileExistsError:
        continue
    cap = round(min(left, LIMIT * F.PRICE + F.START + 0.002), 4)
    try:
        run = F.call(acct, "POST", f"https://api.apify.com/v2/acts/{F.ACTOR}/runs?maxTotalChargeUsd={cap}&memory=1024",
                     {"username": [h], "onlyPostsNewerThan": "2026-01-01", "resultsLimit": LIMIT})["data"]
        while True:
            time.sleep(10)
            st = F.call(acct, "GET", f"https://api.apify.com/v2/actor-runs/{run['id']}")["data"]
            if st["status"] not in ("READY", "RUNNING"): break
        items = F.fetch_dataset(acct, st)
        full = st["status"] == "SUCCEEDED" and len(items) < LIMIT
        json.dump({"handle": h, "account": acct, "run_id": run["id"], "status": st["status"], "complete": full,
                   "cap": cap, "items": items}, open(os.path.join(OUT, h + ".json"), "w"))
        F.say(f"@{h}: {len(items)} reels, {st['status']}, complete={full}, on {acct}")
    except Exception as e:
        F.say(f"@{h}: ERROR {str(e)[:150]}")
        os.remove(os.path.join(CL, h + ".claim")); break
F.say("APIFY YTIG ENDED")
