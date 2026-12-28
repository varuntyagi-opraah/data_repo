"""Read creators' own public link-in-bio pages (the URL is in their Instagram bio or YouTube
channel description). Writes ../web_data/links.json. No names or roster data are sent."""
import csv, html, json, os, re, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

import config as CF
import identity as ID
import nx

OUT = os.path.join(ID.ROOT, "web_data")
HOSTS = ("linktr.ee", "beacons.ai", "beacons.page", "bio.link", "topmate.io", "linkin.bio", "msha.ke", "bio.site",
         "taplink.cc", "campsite.bio", "linkpop.com", "heylink.me", "solo.to", "hoo.be", "lnk.bio", "allmylinks.com",
         "linkr.bio", "wlo.link", "superprofile.bio", "zaap.bio", "instabio.cc")
URL = re.compile(r"(?:https?://)?(?:www\.)?(?:" + "|".join(map(re.escape, HOSTS)) + r")/[A-Za-z0-9_.\-/]+", re.I)


def fetch(url):
    u = url if url.lower().startswith("http") else "https://" + url
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "creator-research-script/1.0"})
        with urllib.request.urlopen(req, timeout=25) as r:
            page = r.read(1_500_000).decode("utf-8", "replace")
    except Exception as e:
        return {"url": u, "error": f"{type(e).__name__} {getattr(e, 'code', '')}".strip()}
    meta = lambda p: html.unescape((re.search(r'<meta[^>]+(?:property|name)="' + p + r'"[^>]+content="([^"]*)"', page) or [0, ""])[1])
    host = urllib.parse.urlparse(u).netloc.lower().removeprefix("www.")
    links = []
    for l in re.findall(r'(?:href=|"url":\s*)"(https?://[^"\\]+)"', page):
        h = urllib.parse.urlparse(l).netloc.lower()
        if host.split(".")[0] not in h and not re.search(
                r"googletag|google-analytics|gstatic|googleapis|cloudflare|sentry|schema\.org|w3\.org|cdn|\.(?:css|js|png|jpg|svg|woff2?)(?:\?|$)", l, re.I):
            links.append(html.unescape(l))
    return {"url": u, "title": meta("og:title"), "description": meta("(?:og:)?description"),
            "links": list(dict.fromkeys(links))[:40]}


def main():
    ig = {}
    roster = list(csv.DictReader(open(ID.ROSTER, encoding="utf-8-sig")))
    wanted = set(nx.mapping(roster)[0]) if CF.NX else None
    for i, r in enumerate(roster, 1):
        if wanted is not None and i not in wanted:
            continue
        texts = []
        s = ID.ig_snapshot(ID.ig_handle(r["Instagram"]))
        if s:
            texts.append(f"{s['biography']} {s['website']} {s['bio_links_json']}")
        p = os.path.join(ID.ROOT, "youtube_data", "channels", f"row-{i:03d}.json")
        if os.path.exists(p):
            ch = json.load(open(p))["channel"]
            if ch:
                texts.append(ch["snippet"].get("description", ""))
        urls = list(dict.fromkeys(u.rstrip("./") for t in texts for u in URL.findall(urllib.parse.unquote(t))))
        if urls:
            ig[str(i)] = urls[:4]
    with ThreadPoolExecutor(4) as ex:
        out = {k: list(ex.map(fetch, v)) for k, v in ig.items()}
    os.makedirs(OUT, exist_ok=True)
    json.dump(out, open(os.path.join(OUT, "links.json"), "w"), ensure_ascii=False, indent=1)
    flat = [p for v in out.values() for p in v]
    print("creators with link pages", len(out), "| pages", len(flat), "| read", sum("error" not in p for p in flat))


if __name__ == "__main__":
    main()
