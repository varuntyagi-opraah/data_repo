"""Find roster rows that are probably the same person (within Non-Exclusive, and Non-Exclusive vs Exclusive).
Writes ~/Downloads/creator_research/duplicates.json: label -> [{label, name, set, strength, why}]. Run before build_final.py."""
import csv, json, os, re, collections
os.environ.setdefault("DATASET", "nonexclusive")
import config as CF
import nx

D = CF.DOWN
norm = lambda s: re.sub(r"[^a-z0-9]", "", re.sub(r"(?i)\b(official|vlogs?|gaming|tv|yt|vines?|the)\b", "", (s or "").lower()))
words = lambda s: [w for w in re.findall(r"[a-z0-9]+", (s or "").lower()) if len(w) > 1]
ig = lambda u: (re.search(r"instagram\.com/([^/?#\s]+)", u or "", re.I) or [0, ""])[1].lower()
yt = lambda u: (re.search(r"youtube\.com/(@[\w.\-]+|channel/[\w-]+)", u or "", re.I) or [0, ""])[1].lower()
read = lambda p: list(csv.DictReader(open(p, encoding="utf-8-sig")))
nxr, exr = read(os.path.join(D, "opraah_data", "non-exclusive-roster-2026-11-16.csv")), read(os.path.join(D, "opraah_data", "exclusive-roster-2026-11-16.csv"))
mapping = nx.mapping(nxr)[0]
items = [(nx.label(min(n for n, _ in v)), "Non-Exclusive", nxr[i - 1]) for i, v in mapping.items()]
items += [(f"EX-{i:03d}", "Exclusive", r) for i, r in enumerate(exr, 1) if i != 210]
keys = collections.defaultdict(list)
for label, st, r in items:
    name = r["Creator Name"]
    for kind, k in (("same Instagram handle", ig(r["Instagram"])), ("same YouTube channel", yt(r["YouTube"]))):
        if k and len(k) > 3:
            keys[(kind, k)].append((label, st, name))
    n = norm(name)
    if len(n) > 3:
        kind = "same name" if len(words(name)) >= 2 else "same single-word name (may be different people)"
        keys[(kind, n)].append((label, st, name))
import difflib
nm = [(label, st, r["Creator Name"], norm(r["Creator Name"])) for label, st, r in items]
for i, a in enumerate(nm):          # spelling variants such as Fukra Insan / Fukra Insaan
    if len(a[3]) < 7:
        continue
    for b in nm[i + 1:]:
        if a[3] != b[3] and b[3][:1] == a[3][:1] and abs(len(a[3]) - len(b[3])) <= 2 and difflib.SequenceMatcher(None, a[3], b[3]).ratio() >= 0.92:
            keys[("very similar name", a[3] + "|" + b[3])] += [(a[0], a[1], a[2]), (b[0], b[1], b[2])]
out = collections.defaultdict(dict)
for (kind, k), v in keys.items():
    if len({x[0] for x in v}) < 2:
        continue
    strength = "strong" if kind.startswith(("same Instagram", "same YouTube")) else "probable" if kind in ("same name", "very similar name") else "weak"
    for a in v:
        for b in v:
            if a[0] != b[0]:
                cur = out[a[0]].get(b[0])
                if not cur or ["weak", "probable", "strong"].index(strength) > ["weak", "probable", "strong"].index(cur["strength"]):
                    out[a[0]][b[0]] = {"label": b[0], "name": b[2], "set": b[1], "strength": strength, "why": kind}
res = {k: sorted(v.values(), key=lambda d: d["label"]) for k, v in out.items()}
json.dump(res, open(os.path.join(D, "creator_research", "duplicates.json"), "w"), ensure_ascii=False, indent=1)
c = collections.Counter(d["strength"] for v in res.values() for d in v)
print("labels with a possible duplicate:", len(res), dict(c), "| on both rosters:", sum(any(d["set"] == "Exclusive" for d in v) for k, v in res.items() if k.startswith("NX")))
