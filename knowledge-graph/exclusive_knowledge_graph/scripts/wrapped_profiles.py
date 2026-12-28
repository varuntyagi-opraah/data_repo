"""2026 OP Wrapped: current Instagram profile numbers (followers, posts, verified, category) for the sheet's Instagram tab.

Apify apify/instagram-profile-scraper on the free plan ($0.0026 per profile; the 'about' section with the join date is paid-only,
so it is not requested). Uses the apify_api5 key. Output: opraah_data/wrapped_2026/instagram_profiles.json
"""
import csv, json, os, re, sys, time

import wrapped_ig_apify as A
import wrapped_yt as W

OUT = os.path.join(A.OUT, "instagram_profiles.json")
KEY = "apify_api5"


def handle(url):
    m = re.search(r"instagram\.com/([A-Za-z0-9._]+)", url or "")
    return m.group(1).lower().rstrip(".") if m else ""


def main():
    sheet = W.read_xlsx(W.SHEET)
    with open(A.LINKS_SUMMARY, encoding="utf-8-sig") as f:
        by_vc = {r["vendor_code"]: r["instagram_handle"].lower() for r in csv.DictReader(f)}
    hs = []
    for r in sheet["Instagram"]:
        h = handle(r.get("Instagram")) or by_vc.get(r.get("Vendor code", ""), "")
        if h and h not in hs:
            hs.append(h)
    have = json.load(open(OUT)) if os.path.exists(OUT) else {}
    todo = [h for h in hs if h not in have]
    A.log(f"profiles: {len(hs)} handles, {len(todo)} to fetch, ~${len(todo) * 0.0026:.2f}")
    if not todo:
        return
    tok = A.TOK[KEY]
    run = A.call(tok, "POST", f"https://api.apify.com/v2/acts/apify~instagram-profile-scraper/runs?maxTotalChargeUsd={len(todo) * 0.0026 + 0.01:.3f}",
                 {"usernames": todo})["data"]
    while True:
        time.sleep(15)
        st = A.call(tok, "GET", f"https://api.apify.com/v2/actor-runs/{run['id']}")["data"]
        if st["status"] not in ("READY", "RUNNING"):
            break
    items = A.call(tok, "GET", f"https://api.apify.com/v2/datasets/{st['defaultDatasetId']}/items?clean=1&limit=1000")
    for it in items:
        if isinstance(it, dict) and it.get("username"):
            have[it["username"].lower()] = {k: it.get(k) for k in ("username", "fullName", "followersCount", "followsCount", "postsCount",
                                                                   "verified", "isBusinessAccount", "businessCategoryName", "private", "id")}
            have[it["username"].lower()]["fetched_at"] = st.get("finishedAt")
    json.dump(have, open(OUT, "w"), ensure_ascii=False, indent=1)
    A.log(f"profiles: status {st['status']}, saved {len(have)} of {len(hs)}, charged {st.get('chargedEventCounts')}; missing {[h for h in hs if h not in have][:20]}")


if __name__ == "__main__":
    main()
