"""Build ~/Downloads/opraah_knowledge_base/: master tables, lookups, README and the find.py search tool."""
import collections, csv, json, os, re, shutil, zipfile

D = os.path.expanduser("~/Downloads")
OUT = os.path.join(D, "opraah_knowledge_base")
SETS = [("Super Exclusive", "superexclusive_knowledge_graph", "SE"), ("Exclusive", "exclusive_knowledge_graph", "EX"),
        ("Non-Exclusive", "nonexclusive_knowledge_graph", "NX")]
SKIP_SE = {"mahi-deswal", "suhana-grover", "tage-tunia"}      # on the Exclusive roster; kept once, there
rows, brandmap, conflicts = [], collections.defaultdict(lambda: {"sector": "", "A": [], "B": []}), []
for label, folder, code in SETS:
    p = os.path.join(D, folder, "web_data", "records.json")
    if not os.path.exists(p):
        continue
    for r in json.load(open(p, encoding="utf-8")):
        c = r.get("card")
        if not c or (code == "EX" and r.get("i") == 210) or (code == "SE" and r["num"][3:] in SKIP_SE):
            continue
        folder_files = "creators_final" if code != "SE" else ""
        path = f"{folder}/{r['file']}" if code == "SE" else f"{folder}/creators_final/{r['file']}"
        ig, yt = c["ig"], c["yt"]
        A = [e for e in c["roll"] if e["A"]]
        B = [e for e in c["roll"] if not e["A"]]
        flagged = [f"{n}:{k}" for n, k, _ in c["safety"]["rows"] if k]
        row = {"set": label, "id": r["num"], "name": c["name"], "team": c["team"], "categories": "; ".join(c["categories"]), "tags": "; ".join(c["tags"]),
               "city": c["city"], "state": c["state"], "place_confidence": c["place_conf"], "languages": c["languages"],
               "ig_handles": "; ".join("@" + h for h, _, _ in ig), "ig_followers": sum(n or 0 for _, n, _ in ig),
               "ig_engagement": "; ".join(e for _, _, e in ig), "yt_subscribers": sum(s for _, s, _ in yt),
               "manager": c["manager"], "contact_route": c["contact"],
               "brands_disclosed_A": "; ".join(f"{e['brand']} ({e['latest']})" for e in A),
               "brands_likely_B_only": "; ".join(f"{e['brand']} ({e['latest']})" for e in B),
               "recent_sectors_A": "; ".join(s for s, v in c["exposure"].items() if v["A"]),
               "recent_sectors_B": "; ".join(s for s, v in c["exposure"].items() if not v["A"] and v["B"]),
               "safety_status": c["safety"]["status"], "safety_flags": "; ".join(flagged), "safety_high": "; ".join(c["safety"].get("high", [])), "safety_notes": "; ".join(c["safety"].get("notes", [])), "reported_items": len(c["safety"]["reported"]),
               "reported_minor": c.get("minor", False), "possible_duplicates": "; ".join(f"{d['label']} {d['name']} ({d['strength']}: {d['why']})" for d in c.get("dups", [])), "unknown": "; ".join(c["unknown"]), "checked": c["checked"], "file": path}
        w26 = r.get("wrapped_yt_2026") or {}          # 2026 OP Wrapped: YouTube since 1 Jan 2026 (official API)
        ch26 = w26.get("channels", [])
        row.update({"yt_2026_channels": "; ".join(x["channel"] + (" (shared with " + ", ".join(x["shared_with"]) + ")" if x["shared_with"] else "") for x in ch26),
                    "yt_2026_shorts": sum(x["shorts_2026"] for x in ch26) if ch26 else "",
                    "yt_2026_shorts_views": sum(x["shorts_views_total"] for x in ch26) if ch26 else "",
                    "yt_2026_uploads": sum(x["shorts_2026"] + x["videos_2026"] + x["lives_2026"] for x in ch26) if ch26 else "",
                    "yt_2026_all_views": sum(x["all_views_total"] for x in ch26) if ch26 else "",
                    "yt_2026_fetched": w26.get("fetched", "")})
        i26 = r.get("wrapped_ig_2026") or {}          # 2026 OP Wrapped: Instagram reels (Apify, team-supplied list)
        ac26 = i26.get("accounts", [])
        row.update({"ig_2026_reels_with_views": sum(x["reels_with_views"] for x in ac26) if ac26 else "",
                    "ig_2026_reel_views_avg": "; ".join(str(x["views_avg"]) for x in ac26),
                    "ig_2026_reel_views_median": "; ".join(str(x["views_median"]) for x in ac26),
                    "ig_2026_reel_views_total": sum(x["views_total_estimated_all_listed_reels"] for x in ac26) if ac26 else "",
                    "ig_2026_total_is": "; ".join(x["total_is"].split(" ")[0] for x in ac26),
                    "ig_2026_paid_partnership_reels": len(i26.get("paid_partnership_reels", [])) if ac26 else "",
                    "ig_2026_disclosure_hashtag_reels": len(i26.get("disclosure_hashtag_reels", [])) if ac26 else "",
                    "ig_2026_top_hashtags": "; ".join(i26.get("top_hashtags", [])[:5]),
                    "ig_2026_top_mentions": "; ".join(i26.get("top_mentions", [])[:5]),
                    "ig_2026_fetched": i26.get("fetched", "")})
        rows.append(row)
        for e in c["roll"]:
            b = brandmap[e["brand"]]
            b["sector"] = e["sector"]
            b["A" if e["A"] else "B"].append((c["name"], label, e["latest"], e["proof_url"] or e.get("any_url", "")))
        for s, v in c["exposure"].items():
            conflicts.append((s, c["name"], label, "A" if v["A"] else "B", ", ".join(v["A"] + v["B"]), v["latest"]))
os.makedirs(OUT, exist_ok=True)
head = list(rows[0])
with open(os.path.join(OUT, "creators_master.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, head)
    w.writeheader()
    w.writerows(rows)
json.dump(rows, open(os.path.join(OUT, "creators_master.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open(os.path.join(OUT, "brands_master.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["brand", "sector", "creators_with_disclosed_work_A", "creators_likely_only_B"])
    for b, v in sorted(brandmap.items(), key=lambda kv: (-len(kv[1]["A"]), kv[0].lower())):
        w.writerow([b, v["sector"], " | ".join(f"{n} [{s}] {d} {u}" for n, s, d, u in v["A"]), " | ".join(f"{n} [{s}] {d}" for n, s, d, _ in v["B"])])
with open(os.path.join(OUT, "sector_conflicts_last_180_days.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["sector", "creator", "set", "evidence", "brands", "latest"])
    w.writerows(sorted(conflicts, key=lambda r: (r[0], r[5]), reverse=False))
# lookup pages
def page(name, title, key, multi=True, minf=0):
    g = collections.defaultdict(list)
    for r in rows:
        vals = [x.strip() for x in re.split(r";|/", r[key]) if x.strip()] if multi else [r[key]]
        for v in vals or ["UNKNOWN"]:
            g[v].append(r)
    L = [f"# {title}", "", "Creators grouped by value. Sorted by Instagram followers. Open the creator's file for proof links.", ""]
    for v, rs in sorted(g.items(), key=lambda kv: -len(kv[1])):
        L += [f"## {v} ({len(rs)})", "", "| creator | set | team | IG followers | YT subscribers | safety | disclosed brands (A) | file |", "|---|---|---|---|---|---|---|---|"]
        for r in sorted(rs, key=lambda r: -(r["ig_followers"] + r["yt_subscribers"])):
            L.append(f"| {r['name']} | {r['set']} | {r['team']} | {r['ig_followers']:,} | {r['yt_subscribers']:,} | {r['safety_status'].split(':')[0][:40]} | "
                     f"{r['brands_disclosed_A'][:90] or '-'} | {r['file']} |")
        L.append("")
    open(os.path.join(OUT, name), "w", encoding="utf-8").write("\n".join(L) + "\n")
page("by_category.md", "Creators by category", "categories")
page("by_city.md", "Creators by city", "city", multi=False)
page("by_language.md", "Creators by language (captions, titles, YouTube audio)", "languages")
page("by_team.md", "Creators by team", "team", multi=False)
by_sector = collections.defaultdict(list)
for s, n, st, ev, br, d in conflicts:
    by_sector[s].append((n, st, ev, br, d))
L = ["# Sector exposure: who worked in which sector in the last 180 days", "",
     "Use before pitching a brand: any creator listed under the brand's sector may conflict. A = disclosed, B = looks promotional only.", ""]
for s, rs in sorted(by_sector.items(), key=lambda kv: -len(kv[1])):
    L += [f"## {s} ({len(rs)})", "", "| creator | set | evidence | brands | latest |", "|---|---|---|---|---|"]
    L += [f"| {n} | {st} | {ev} | {br[:100]} | {d} |" for n, st, ev, br, d in sorted(rs, key=lambda r: r[4], reverse=True)]
    L.append("")
open(os.path.join(OUT, "by_sector_exposure.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "find.py"), os.path.join(OUT, "find.py"))
n = collections.Counter(r["set"] for r in rows)
print("creators", len(rows), dict(n), "| brands", len(brandmap), "| with A", sum(bool(r["brands_disclosed_A"]) for r in rows),
      "| languages known", sum(r["languages"] != "UNKNOWN" for r in rows), "| safety review", sum(r["safety_status"].startswith("REVIEW") for r in rows), "| notes only", sum(r["safety_status"].startswith("CONTENT") for r in rows),
      "| cannot assess", sum("CANNOT" in r["safety_status"] for r in rows))
