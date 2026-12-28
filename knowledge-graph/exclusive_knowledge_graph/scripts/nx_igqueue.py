"""List Non-Exclusive creators with a source file but no scraped Instagram posts."""
import csv, os, sqlite3
import config as CF
import nx

roster = list(csv.DictReader(open(CF.ROSTER, encoding="utf-8-sig")))
db = sqlite3.connect(f"file:{os.path.join(CF.DOWN, 'opraah_data', 'insta_scraper', 'data', 'opraah.db')}?mode=ro", uri=True)
queue = []
for row in sorted(nx.mapping(roster)[0]):
    h = nx.ig_handle(roster[row - 1]["Instagram"])
    if h and h not in queue and not db.execute(
            "select 1 from ig_handle i join account_post a on a.account_id=i.account_id where i.username=?", (h,)).fetchone():
        queue.append(h)
path = os.path.join(CF.DOWN, "opraah_data", "insta_scraper", "data", "kg", "missing_ig_nx.txt")
open(path, "w").write("".join(h + "\n" for h in queue))
print("Instagram handles to collect:", len(queue))
