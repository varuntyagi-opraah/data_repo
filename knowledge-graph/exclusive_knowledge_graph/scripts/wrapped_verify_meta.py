"""Verify the Wrapped numbers with a SECOND source: Meta Business Discovery (free). Runs in the background after the fetches.

  python3 -B wrapped_verify_meta.py [--creators 40] [--per-creator 5] [--max-calls 140]

VIEWS: samples recent reels (since 1 Oct 2026, so few pages are needed) from a random set of creators, finds each reel in Meta's list of that
creator's media and compares Meta's view_count with the play count we saved. Views change all the time, so the rule is tolerant:
   reel older than 30 days:  OK if Meta is within -5 percent .. +15 percent of ours
   reel 30 days or newer:    OK if Meta is at least -5 percent of ours (it may have grown a lot)
   otherwise FLAG. Reels Meta does not return are listed as NOT FOUND (deleted or not readable), not as errors.
BRANDS: the disclosed Instagram brand posts in the workbook that fall inside the pulled window are re-read (caption) and checked:
   hashtag basis  -> the disclosure hashtag (#ad, #sponsored, #collab ...) must be in Meta's caption;
   all disclosed  -> the brand name or its @handle appears in the caption (if not, 'not in caption': the brand may be a tagged account or a
                     co-author, which Business Discovery does not show; it is reported, not counted as wrong).
   (the paid-partnership label itself cannot be read through Business Discovery.)
Output: wrapped_2026/verify_views_<time>.csv, verify_brands_<time>.csv and a summary printed at the end.
"""
import argparse, csv, json, os, random, re, statistics
from datetime import date, datetime, timedelta

import wrapped_meta_views as M

W, DOWN = M.W, os.path.expanduser("~/Downloads")
TODAY = date(2026, 12, 14)
FIELDS = "media_product_type,permalink,timestamp,view_count,caption"
DISC = {"#ad", "#ads", "#advertisement", "#sponsored", "#collab", "#collaboration", "#paidpartnership", "#paidcollab", "#partnership"}
code_of = lambda u: (re.search(r"/(?:reel|p|tv)/([A-Za-z0-9_-]+)", u or "") or [0, ""])[1]


def load():
    pc = list(csv.DictReader(open(os.path.join(W, "play_counts_all_reels.csv"), encoding="utf-8-sig")))
    by = {}
    for r in pc:
        if r["status"] == "ok" and r["posted_date"] >= "2026-10-01":
            by.setdefault(r["instagram_handle"], []).append(r)
    posts = {}                                                    # disclosed Instagram brand posts from the delivered workbook CSV
    for r in csv.DictReader(open(os.path.join(W, "2026_OP_Wrapped_FINAL_Instagram.csv"), encoding="utf-8-sig")):
        h = (r.get("ig_handle") or "").lstrip("@").lower()
        for part in (r.get("disclosed_brand_posts_detail") or "").split(" | "):
            m = re.match(r"(\d{4}-\d{2}-\d{2}) Instagram (.+?) (?:[\d.]+[KMB]? views|views n/a) \[(.*?)\] (https?://\S+)$", part.strip())
            if m and h:
                posts.setdefault(h, {})[code_of(m.group(4))] = {"date": m.group(1), "brand": m.group(2), "basis": m.group(3), "url": m.group(4)}
    return by, posts


def bucket(r):
    s = r.get("play_count_source_file", "")
    return "apify" if ("apify" in s or "views_fetch" in s and "private" not in s and "meta-" not in s) else ("meta" if "meta_views" in s else "other")


def brand_check(p, caption):
    cap = (caption or "").lower()
    tags = {t.lower() for t in re.findall(r"#\w+", caption or "")}
    res = {}
    want = {t.lower() for t in re.findall(r"#\w+", p["basis"])}
    if want:                                                   # the basis names a hashtag (e.g. "hashtag #ad", "knowledge base: caption scan: hashtag #ad")
        res["disclosure"] = "OK: hashtag present" if (tags & DISC or tags & want) else "FLAG: disclosure hashtag NOT in Meta's caption"
    else:
        res["disclosure"] = "not checkable through Meta (" + p["basis"][:40] + ")"
    name = re.sub(r"[^a-z0-9]", "", p["brand"].lower().lstrip("@"))
    flat = re.sub(r"[^a-z0-9@]", "", cap)
    res["brand"] = "OK: brand name/handle in caption" if name and name in flat else "not in caption (may be a tag or co-author, not visible here)"
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--creators", type=int, default=40)
    ap.add_argument("--per-creator", type=int, default=5)
    ap.add_argument("--max-calls", type=int, default=140)
    a = ap.parse_args()
    by, posts = load()
    random.seed(2026)
    with_posts = [h for h in by if h in posts and any(c in {code_of(r["reel_link"]) for r in by[h]} for c in posts[h])]
    others = [h for h in by if h not in with_posts]
    pick = random.sample(with_posts, min(a.creators // 2, len(with_posts))) + random.sample(others, min(a.creators - a.creators // 2, len(others)))
    vrows, brows, calls = [], [], 0
    for h in pick:
        sample = random.sample(by[h], min(a.per_creator, len(by[h])))
        want = {code_of(r["reel_link"]): r for r in sample}
        for c in posts.get(h, {}):                                 # also include this creator's disclosed posts inside the recent window
            r = next((x for x in by[h] if code_of(x["reel_link"]) == c), None)
            if r:
                want[c] = r
        oldest = min(r["posted_date"] for r in want.values())
        stop = (datetime.strptime(oldest, "%Y-%m-%d") - timedelta(days=1)).strftime("%Y-%m-%d")
        d = M.pull(h, stop, FIELDS)
        calls += d.get("calls", 1)
        if d["error"]:
            vrows.append({"handle": h, "result": "NOT READABLE: " + d["error"][:80]})
            continue
        got = {code_of(i["permalink"]): i for i in d["items"]}
        for c, r in want.items():
            ours = int(r["play_count"])
            age = (TODAY - datetime.strptime(r["posted_date"], "%Y-%m-%d").date()).days
            i = got.get(c)
            if not i or i.get("view_count") is None:
                vrows.append({"handle": h, "reel": r["reel_link"], "posted": r["posted_date"], "age_days": age, "ours": ours, "source": bucket(r), "result": "NOT FOUND in Meta's list (deleted or not readable)"})
            else:
                diff = (i["view_count"] - ours) / max(ours, 1) * 100
                ok = diff >= -5 and (age <= 30 or diff <= 15)
                vrows.append({"handle": h, "reel": r["reel_link"], "posted": r["posted_date"], "age_days": age, "ours": ours, "meta": i["view_count"],
                              "diff_pct": round(diff, 2), "source": bucket(r), "result": "OK" if ok else "FLAG"})
            if c in posts.get(h, {}) and i:
                b = brand_check(posts[h][c], i.get("caption"))
                brows.append({"handle": h, "reel": r["reel_link"], "brand": posts[h][c]["brand"], "basis": posts[h][c]["basis"],
                              "disclosure_check": b["disclosure"], "brand_in_caption": b["brand"], "caption_start": (i.get("caption") or "")[:120].replace("\n", " ")})
        print(f"@{h}: {len(want)} reels checked, {calls} calls so far", flush=True)
        if calls >= a.max_calls:
            print("stopped at --max-calls")
            break
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    for name, rows, cols in (("views", vrows, ["handle", "reel", "posted", "age_days", "ours", "meta", "diff_pct", "source", "result"]),
                             ("brands", brows, ["handle", "reel", "brand", "basis", "disclosure_check", "brand_in_caption", "caption_start"])):
        with open(os.path.join(W, f"verify_{name}_{stamp}.csv"), "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
    found = [r for r in vrows if "diff_pct" in r]
    print("\nVIEWS: checked", len(vrows), "| compared", len(found), "| OK", sum(r["result"] == "OK" for r in found), "| FLAG", sum(r["result"] == "FLAG" for r in found),
          "| not found", sum("NOT FOUND" in r["result"] for r in vrows), "| not readable", sum("NOT READABLE" in r["result"] for r in vrows))
    if found:
        d = [r["diff_pct"] for r in found]
        print(f"   difference Meta vs ours: median {statistics.median(d):+.2f}% | within 2%: {sum(abs(x) <= 2 for x in d)} of {len(d)} | worst {min(d):+.1f}% / {max(d):+.1f}%")
        for s in ("apify", "meta", "other"):
            ds = [r["diff_pct"] for r in found if r["source"] == s]
            if ds:
                print(f"   source {s}: n={len(ds)} median {statistics.median(ds):+.2f}%")
    print("BRANDS: checked", len(brows), "| disclosure hashtag OK", sum(r["disclosure_check"].startswith("OK") for r in brows), "| FLAG", sum(r["disclosure_check"].startswith("FLAG") for r in brows),
          "| not checkable (paid-partnership label etc.)", sum(r["disclosure_check"].startswith("not checkable") for r in brows),
          "| brand name in caption", sum(r["brand_in_caption"].startswith("OK") for r in brows), "| not in caption", sum(r["brand_in_caption"].startswith("not") for r in brows))
    print("calls used:", calls)


if __name__ == "__main__":
    main()
