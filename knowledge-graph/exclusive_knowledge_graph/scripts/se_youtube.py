"""Official YouTube data for the Super Exclusive set (several channels per person).
Reads the latest 300 uploads per channel to stay inside the shared daily quota."""
import os, sys

os.environ["DATASET"] = "superexclusive"
import yt_fetch as Y

# creator slug -> channel handles taken from the supplied audit files (main channel first)
CHANNELS = {
    "sourav-joshi": ["souravjvlogs", "souravjoshiarts"], "mythpat": ["mythpat", "mythpatty"],  # @myth_yt (in the audit file) is a different creator
    "techno-gamerz": ["technogamerzofficial"], "gamerfleet": ["anshubisht", "gamerfleet", "notgamerfleet", "gamerfleetshortsog", "id:UCrBV4KLmgBJ9CbOW5BpYTBA"],  # last = LitFleet, linked from the GamerFleet channel
    "slayy-point": ["slayypointofficial", "slayypop", "slayyshorts"], "sahil-joshi": ["sahiljoshivlogs7376", "sahiljoshi1040"],
    "piyush-joshi": ["piyushjocgaming"], "urmila-lawekar": ["urmilaaa"], "mahi-deswal": ["mahi.deswal"], "tage-tunia": ["tunia18"],  # roster YouTube URL
}
Y.MAX_PAGES = 6        # 300 uploads
Y.BUDGET = 9960        # use what is left of today's 10,000, keeping a small margin
Y.COMMENTS = False


def one(handle):
    path = os.path.join(Y.DATA, "channels", handle.replace(":", "-") + ".json")
    if os.path.exists(path):
        rec = Y.load(path)
    else:
        r = Y.api("channels", part=Y.PARTS, forUsername=handle[2:]) if handle.startswith("c:") else Y.api("channels", part=Y.PARTS, id=handle[3:]) if handle.startswith("id:") else Y.api("channels", part=Y.PARTS, forHandle="@" + handle)
        rec = {"handle": handle, "fetched_at": Y.now(), "channel": (r.get("items") or [None])[0],
               "error": r.get("_reason", "")}
        Y.save(path, rec)
    if rec["channel"]:
        cid = rec["channel"]["id"]
        Y.videos_one(cid)
        Y.paid_history(cid)
    return rec


if __name__ == "__main__":
    order = [(s, h[k]) for k in range(8) for s, h in CHANNELS.items() if k < len(h)]
    for slug, h in order:
        try:
            r = one(h)
            c = r["channel"]
            if c:
                st, sn = c["statistics"], c["snippet"]
                print(f"{slug} @{h}: '{sn['title']}' subs {st.get('subscriberCount')} videos {st.get('videoCount')}")
            else:
                print(f"{slug} @{h}: NOT FOUND {r['error']}")
        except Y.Quota as e:
            print(f"{slug} @{h}: QUOTA {str(e)[:60]}")
        except Exception as e:
            print(f"{slug} @{h}: FAILED {repr(e)[:200].replace(Y.KEY, '<key>')}")
    print("units used today", open(Y.usage_path()).read() if os.path.exists(Y.usage_path()) else 0)
