"""Wikidata / Wikipedia lookup keyed ONLY on exact YouTube channel ID or Instagram handle.
Only public handles and channel IDs are sent. Writes ../web_data/wikidata.json."""
import csv, glob, json, os, time, urllib.parse, urllib.request
import identity as ID

OUT = os.path.join(ID.ROOT, "web_data")
UA = {"User-Agent": "creator-research-script/1.0", "Accept": "application/sparql-results+json"}


def get(url, data=None):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=UA), timeout=90) as r:
                return json.loads(r.read())
        except Exception as e:
            if attempt == 3:
                raise
            time.sleep(5 * 2 ** attempt)


def query(prop, values):
    vals = " ".join(json.dumps(v) for v in values)
    q = f"""SELECT ?k ?item ?itemLabel ?itemDescription ?article ?site WHERE {{
      VALUES ?k {{ {vals} }} ?item wdt:{prop} ?k .
      OPTIONAL {{ ?article schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> . }}
      OPTIONAL {{ ?item wdt:P856 ?site . }}
      SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }} }}"""
    return get("https://query.wikidata.org/sparql", urllib.parse.urlencode({"query": q}).encode())["results"]["bindings"]


def main():
    keys = {"P2397": {}, "P2003": {}}
    for f in glob.glob(os.path.join(ID.ROOT, "youtube_data", "channels", "*.json")):
        d = json.load(open(f))
        if d["channel"]:
            keys["P2397"].setdefault(d["channel"]["id"], []).append(d["row"])
    for i, r in enumerate(csv.DictReader(open(ID.ROSTER, encoding="utf-8-sig")), 1):
        h = ID.ig_handle(r["Instagram"])
        if h:
            keys["P2003"].setdefault(h, []).append(i)
    out = {}
    for prop, m in keys.items():
        vals = list(m)
        for k in range(0, len(vals), 100):
            for b in query(prop, vals[k:k + 100]):
                g = lambda n: b.get(n, {}).get("value", "")
                for row in m[g("k")]:
                    e = out.setdefault(str(row), {}).setdefault(g("item"), {
                        "label": g("itemLabel"), "description": g("itemDescription"), "article": g("article"),
                        "website": g("site"), "matched_on": []})
                    tag = ("YouTube channel ID " if prop == "P2397" else "Instagram handle ") + g("k")
                    if tag not in e["matched_on"]:
                        e["matched_on"].append(tag)
    for row in out.values():
        for e in row.values():
            if e["article"]:
                title = e["article"].rsplit("/", 1)[-1]
                s = get("https://en.wikipedia.org/api/rest_v1/page/summary/" + title)
                e["extract"] = s.get("extract", "")
                time.sleep(0.5)
    os.makedirs(OUT, exist_ok=True)
    json.dump(out, open(os.path.join(OUT, "wikidata.json"), "w"), ensure_ascii=False, indent=1)
    print("roster rows with a Wikidata item:", len(out))
    for row, items in sorted(out.items(), key=lambda a: int(a[0])):
        for u, e in items.items():
            print(row, e["label"], "|", e["description"], "|", "wiki" if e.get("extract") else "", "|", e["matched_on"])


if __name__ == "__main__":
    main()
