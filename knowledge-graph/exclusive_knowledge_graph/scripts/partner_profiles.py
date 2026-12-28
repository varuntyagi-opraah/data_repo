"""Match Exclusive creators to the internal partner-profile spreadsheet. Writes review CSVs only;
nothing is merged into dossiers. Gender, relationship, children, car, pet and notes are never read out."""
import csv, os, re, zipfile, xml.etree.ElementTree as E
import identity as ID

XLSX = os.path.expanduser("~/Downloads/opraah_data/Creator Partner Profiles.xlsx")
REP = os.path.join(ID.ROOT, "reports")
loc = lambda t: t.split("}")[-1]
norm = lambda s: re.sub(r"\W", "", (s or "").lower())


def sheet():
    z = zipfile.ZipFile(XLSX)
    shared = ["".join(t.text or "" for t in si.iter() if loc(t.tag) == "t")
              for si in E.fromstring(z.read("xl/sharedStrings.xml"))]
    head = None
    for r in E.fromstring(z.read("xl/worksheets/sheet1.xml")).iter():
        if loc(r.tag) != "row":
            continue
        d = {}
        for c in r:
            col = re.match("[A-Z]+", c.get("r", "A")).group(0)
            v = "".join(t.text or "" for t in c.iter() if loc(t.tag) in ("v", "t"))
            d[col] = shared[int(v)] if c.get("t") == "s" and v else v
        if head is None:
            if d.get("A") == "Creator name":
                head = d
            continue
        yield {head[k]: v for k, v in d.items() if k in head}


profiles = list(sheet())
roster = list(csv.DictReader(open(ID.ROSTER, encoding="utf-8-sig")))
gaps = list(csv.DictReader(open(os.path.join(REP, "missing_info.csv"), encoding="utf-8-sig")))
ig = lambda v: ID.ig_handle(v) or (re.sub(r"^@", "", (v or "").strip()).lower() if "/" not in (v or "") else "")
keep = ["Profile city", "Content categories", "Content tags", "On-camera style", "Brands worked with", "Instagram", "YouTube"]
out, cand = [], []
for g in gaps:
    r = roster[int(g["roster_rows"].split(";")[0]) - 1]
    h = ID.ig_handle(r["Instagram"])
    m = [p for p in profiles if h and ig(p.get("Instagram")) == h]
    how = "Instagram handle"
    if not m:
        m = [p for p in profiles if norm(p.get("Creator name")) == norm(r["Creator Name"])]
        how = "name only - confirm"
    if not m:
        continue
    p = max(m, key=lambda x: sum(bool(x.get(k)) for k in keep))
    base = [g["file"], g["roster_rows"], r["Creator Name"], r["Team"]]
    out.append(base + [how] + [p.get(k, "") for k in keep])
    if p.get("YouTube", "").strip() and g["youtube_state"] != "AUDITED":
        cand.append(base + [g["youtube_state"], p["YouTube"].strip(), f"partner profile spreadsheet, matched on {how}"])
B = ["file", "roster_rows", "creator", "team"]
with open(os.path.join(REP, "partner_profile_suggestions_INTERNAL.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(B + ["matched_on"] + keep); w.writerows(out)
path = os.path.join(REP, "youtube_candidates_to_confirm.csv")
old = [x for x in csv.reader(open(path, encoding="utf-8-sig")) if x and "partner profile" not in x[-1]]
with open(path, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerows(old + cand)
print("matched", len(out), "of", len(gaps), "| handle matches", sum(x[4] == "Instagram handle" for x in out))
for i, k in enumerate(keep):
    print(" ", k, sum(bool(x[5 + i].strip()) for x in out))
print("youtube candidates total files", len({x[0] for x in old[1:] + cand}), "from profiles", len(cand))
