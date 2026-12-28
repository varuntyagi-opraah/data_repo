"""Verify reel play counts against Meta Business Discovery, starting from reel LINKS.

  python3 -B wrapped_verify_links.py LINK [LINK ...]          # verify these reels
  python3 -B wrapped_verify_links.py --sample 30              # verify 30 random reels that already have a play count
  python3 -B wrapped_verify_links.py --sample 30 --max-calls 60

How it works (Meta has no 'lookup by link' without app review, so it goes through the creator):
  1. the link's shortcode -> creator handle, posted date and the play count we hold (play_counts_all_reels.csv);
  2. Business Discovery lists that creator's media newest first, 50 per call; the tool pages down to the reel's date and looks for the
     reel's permalink;
  3. Meta's `view_count` is compared with ours. Views keep growing, so Meta >= ours is normal: OK = within 5 percent or Meta is higher
     (up to the growth since our fetch); FLAG = Meta is lower than ours by more than 5 percent or the reel is not found.
Calls share Meta's hourly limit with the other Meta jobs: run it when they are idle (the script stops at --max-calls).
Result: wrapped_2026/verify_links_<time>.csv
"""
import argparse, csv, os, random, re, sys
from datetime import datetime, timedelta

import wrapped_meta_views as M

W = M.W


def holdings():
    out = {}
    for r in csv.DictReader(open(os.path.join(W, "play_counts_all_reels.csv"), encoding="utf-8-sig")):
        code = re.search(r"/reel/([A-Za-z0-9_-]+)", r["reel_link"]).group(1)
        out.setdefault(code, []).append(r)
    return out


def verify(links, max_calls):
    hold = holdings()
    rows, calls = [], 0
    for link in links:
        m = re.search(r"instagram\.com/(?:[^/]+/)?(?:reel|reels|p|tv)/([A-Za-z0-9_-]+)", link)
        code = m.group(1) if m else link.strip()
        rs = hold.get(code)
        if not rs:
            rows.append({"link": link, "result": "FLAG: link is not in the team's list (cannot find the creator)"})
            continue
        r = next((x for x in rs if x["status"] == "ok"), rs[0])
        handle, date = r["instagram_handle"], r["posted_date"]
        ours = int(r["play_count"]) if r["status"] == "ok" and r["play_count"] else None
        stop = (datetime.strptime(date, "%Y-%m-%d") - timedelta(days=1)).strftime("%Y-%m-%d")
        d = M.pull(handle, stop, "media_product_type,permalink,timestamp,view_count")
        calls += d.get("calls", 1)
        if d["error"]:
            rows.append({"link": link, "handle": handle, "date": date, "ours": ours, "result": "FLAG: Meta cannot read this account: " + d["error"][:80]})
            continue
        hit = next((i for i in d["items"] if code in i.get("permalink", "")), None)
        if not hit or hit.get("view_count") is None:
            rows.append({"link": link, "handle": handle, "date": date, "ours": ours, "result": "FLAG: reel not returned by Meta (deleted, or no view count)", "calls": d.get("calls")})
        else:
            meta = hit["view_count"]
            if ours is None:
                res = "NEW: we had no count; Meta says %d" % meta
            else:
                diff = (meta - ours) / max(ours, 1) * 100
                res = ("OK" if diff >= -5 else "FLAG") + f": Meta {meta:,} vs ours {ours:,} ({diff:+.2f}%)"
            rows.append({"link": link, "handle": handle, "date": date, "ours": ours, "meta": meta, "result": res, "calls": d.get("calls")})
        print(rows[-1]["result"], "|", handle, date, link, flush=True)
        if calls >= max_calls:
            print(f"stopped: reached --max-calls {max_calls}")
            break
    p = os.path.join(W, f"verify_links_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv")
    cols = ["link", "handle", "date", "ours", "meta", "result", "calls"]
    with open(p, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    ok = sum(1 for r in rows if r["result"].startswith("OK"))
    print(f"verified {len(rows)} reels | OK {ok} | FLAG {sum(1 for r in rows if r['result'].startswith('FLAG'))} | {calls} calls | {p}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("links", nargs="*")
    ap.add_argument("--sample", type=int, default=0)
    ap.add_argument("--max-calls", type=int, default=80)
    a = ap.parse_args()
    links = list(a.links)
    if a.sample:
        recent = [r for rs in holdings().values() for r in rs if r["status"] == "ok" and r["posted_date"] >= "2026-09-01"]   # recent reels need few calls
        random.seed(11)
        links += [r["reel_link"] for r in random.sample(recent, min(a.sample, len(recent)))]
    if not links:
        sys.exit("give reel links or --sample N")
    verify(links, a.max_calls)
