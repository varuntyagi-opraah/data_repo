"""Non-Exclusive helpers: read the batch ZIPs, match files to roster rows, assign categories.

  python3 nx.py ingest      # unpack every ~/Downloads/nonexclusive*.zip (safe to repeat)
"""
import csv, glob, os, re, sys, zipfile
from collections import Counter

import config as CF

SRC = os.path.join(CF.DOWN, "nonexclusive_knowledge_graph", "source")
NAME = re.compile(r"^nonexclusive-nx-(s-)?(\d+)-[^/\\]*\.md$", re.I)
STUB = 100000             # stubs (NX-S-nnn: roster rows with no Instagram handle) sort after NX-nnn


def number(base):
    m = NAME.match(base)
    return int(m.group(2)) + (STUB if m.group(1) else 0)


def label(n):
    return f"NX-S-{n - STUB:03d}" if n > STUB else f"NX-{n:03d}"


def ingest():
    os.makedirs(SRC, exist_ok=True)
    zips = sorted(glob.glob(os.path.join(CF.DOWN, "*onexclusive*.zip")) + glob.glob(os.path.join(CF.DOWN, "*on-exclusive*.zip")),
                  key=os.path.getmtime)  # a newer ZIP replaces an older copy of the same creator
    seen, replaced, skipped = {}, 0, []
    for z in zips:
        with zipfile.ZipFile(z) as f:
            for member in f.namelist():
                base = os.path.basename(member)
                if not NAME.match(base):
                    if not member.endswith("/") and "__MACOSX" not in member and not base.startswith("."):
                        skipped.append(f"{os.path.basename(z)}:{member}")
                    continue
                n, data = number(base), f.read(member)
                if n in seen and seen[n][1] != data:
                    replaced += 1
                seen[n] = (base, data, os.path.basename(z))
    for n, (base, data, _) in seen.items():
        for old in glob.glob(os.path.join(SRC, f"nonexclusive-{label(n).lower()}-*.md")):
            if os.path.basename(old) != base:
                os.remove(old)
        with open(os.path.join(SRC, base), "wb") as out:
            out.write(data)
    nums = sorted(n for n in seen if n < STUB)
    stubs = sum(n > STUB for n in seen)
    gaps = sorted(set(range(1, max(nums, default=0) + 1)) - set(nums))
    print(f"zips {len(zips)} | creator files {len(nums)} + stubs {stubs} | highest NX-{max(nums, default=0)} | gaps below that: {len(gaps)} "
          f"{gaps[:20]} | changed between zips {replaced} | other files skipped {len(skipped)} {skipped[:5]}")


def ig_handle(url):
    m = re.search(r"instagram\.com/([^/?#\s]+)", url or "", re.I)
    return m.group(1).lower() if m else ""


def field(text, key):
    m = re.search(rf'^{key}:\s*"?@?([^"\n]*)', text, re.M)
    return m.group(1).strip() if m else ""


def mapping(roster):
    """-> {roster_row: [(nx_number, path)]}, [unmatched paths]. Handle first, then name."""
    norm = lambda s: re.sub(r"\W", "", (s or "").lower())
    byh, byn = {}, {}
    for i, r in enumerate(roster, 1):
        if ig_handle(r["Instagram"]):
            byh.setdefault(ig_handle(r["Instagram"]), []).append(i)
        byn.setdefault(norm(r["Creator Name"]), []).append(i)
    out, bad, used = {}, [], set()
    for path in sorted(glob.glob(os.path.join(SRC, "*.md")), key=lambda p: number(os.path.basename(p))):
        n = number(os.path.basename(path))
        t = open(path, encoding="utf-8").read()
        if n > STUB:  # a stub names its roster row; accept it only if the name agrees and the row has no handle
            i = int(field(t, "roster_idx") or 0)
            if 0 < i <= len(roster) and norm(roster[i - 1]["Creator Name"]) == norm(field(t, "creator_name")) \
                    and not ig_handle(roster[i - 1]["Instagram"]) and i not in used:
                used.add(i)
                out.setdefault(i, []).append((n, path))
            else:
                bad.append(path)
            continue
        h, nm = field(t, "instagram_handle").lower(), norm(field(t, "creator_name"))
        c = byh.get(h, [])
        c = [x for x in c if norm(roster[x - 1]["Creator Name"]) == nm] or c or byn.get(nm, [])
        c = [x for x in c if x not in used] or c
        if not c:
            bad.append(path)
            continue
        row = min(c, key=lambda x: abs(x - n))
        used.add(row)
        out.setdefault(row, []).append((n, path))
    return out, bad


# keyword in the earlier content note / roster category -> shared taxonomy
RULES = [("Comedy", r"comedy|comic|skit|humou?r|meme|funny|parody|satire|prank"), ("Fashion", r"fashion|outfit|styling|apparel|saree|try.?on|\bootd\b|model"),
         ("Beauty", r"beauty|makeup|make-up|skin ?care|hair ?care|cosmetic|grooming|nail"), ("Lifestyle", r"lifestyle|vlog|daily life|life content"),
         ("Travel", r"travel|tour|trek|destination|hotel"), ("Food", r"food|recipe|cook|restaurant|cafe|chef|bak(?:e|ing)"),
         ("Technology & AI", r"\btech|gadget|\bAI\b|software|coding|programming|developer"), ("Education", r"educat|tutorial|explainer|learn|study|teach|exam"),
         ("Gaming", r"gaming|gamer|gameplay|esports|bgmi|free fire|minecraft|\bGTA\b"), ("Fitness", r"fitness|gym|workout|yoga|bodybuild"),
         ("Health", r"health|nutrition|doctor|medical|dermat|wellness|mental"), ("Business & Finance", r"business|financ|invest|stock|market|entrepreneur|startup"),
         ("Parenting", r"parent|mother(?:hood)?\b|mom\b|baby|kids"), ("Family entertainment", r"family"), ("Couple content", r"couple|husband|wife|newlywed"),
         ("Music", r"music|sing|rap\b|song"), ("Dance", r"danc|choreograph|lip.?sync"), ("Entertainment", r"entertain|acting|actor|film|cinema|react"),
         ("Self-improvement", r"motivat|self.?(?:help|improvement)|mindset"), ("Pets", r"\bpet|dog|cat\b"), ("Sports", r"cricket|football|sport|athlete"),
         ("Art & Design", r"\bart\b|artist|design|craft|photograph|illustrat"), ("Automotive", r"\bcars?\b|bike|auto(?:motive)?\b|motor"),
         ("Devotional", r"devotion|spiritual|temple|astrolog")]


def categorise(text, roster_row):
    """Likely categories from the earlier content audit note; roster category only as an Unverified fallback."""
    note = field(text, "content_category")
    m = re.search(r"\*\*Content focus:\*\*\s*(.+)", text)
    focus = " ".join(filter(None, [m.group(1) if m else "", note]))
    focus = re.sub(r"(?i)roster category[^;.|]*|from content audit|not verified|likely\s*-|unknown[^;.]*", " ", focus)
    cats = [c for c, rx in RULES if re.search(rx, focus, re.I)][:4]
    if cats:
        lead = re.split(r"\s*[;(]|\.\s", re.sub(r"^\s*(?:Likely\s*-\s*)?", "", m.group(1) if m else note))[0]
        tags = [t.strip(" -.\"'").lower() for t in re.split(r",|/| and | plus ", lead)]
        tags = list(dict.fromkeys(t for t in tags if 2 < len(t) <= 40 and not re.search(r"likely|verified|unknown|roster|content", t)))[:6]
        return {"categories": ";".join(cats), "tags": ";".join(tags), "confidence": "Likely",
                "basis": "keyword rules applied on 2026-12-01 to the earlier content-audit note (not manually reviewed)"}
    raw = f"{roster_row.get('Creator Category', '')} {roster_row.get('Categories', '')}"
    cats = [c for c, rx in RULES if re.search(rx, raw, re.I)][:3]
    if cats:
        return {"categories": ";".join(cats), "tags": "", "confidence": "Unverified", "basis": "roster category only; no content audit"}
    return {}


if __name__ == "__main__" and sys.argv[1:] == ["ingest"]:
    ingest()
