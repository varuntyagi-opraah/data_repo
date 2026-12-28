"""All-time most viewed video of every YouTube channel (uploads playlist) + how many views/uploads. YouTube Data API v3 (key never printed)."""
import glob, json, os, urllib.request, urllib.parse
W = os.path.expanduser("~/Downloads/opraah_data/wrapped_2026")
sys_path = os.path.dirname(os.path.abspath(__file__))
import sys; sys.path.insert(0, sys_path)
import yt_fetch as Y
def api(path, **q):
    return Y.api(path, **q)
out = {}
for f in sorted(glob.glob(W + "/youtube/channels/*.json")):
    cid = os.path.basename(f)[:-5]
    ids, tok = [], None
    try:
        while True:
            q = dict(part="contentDetails", playlistId="UU" + cid[2:], maxResults=50)
            if tok: q["pageToken"] = tok
            d = api("playlistItems", **q)
            ids += [i["contentDetails"]["videoId"] for i in d["items"]]
            tok = d.get("nextPageToken")
            if not tok: break
        vids = []
        for i in range(0, len(ids), 50):
            for v in api("videos", part="snippet,statistics", id=",".join(ids[i:i + 50]))["items"]:
                vids.append((int(v["statistics"].get("viewCount", 0)), v["id"], v["snippet"]["title"], v["snippet"]["publishedAt"][:10]))
        vids.sort(reverse=True)
        out[cid] = {"uploads": len(vids), "top5": vids[:5], "top_is_2026": bool(vids) and vids[0][3] >= "2026-01-01"}
        print(cid, len(vids), "top in 2026:", out[cid]["top_is_2026"], flush=True)
    except Exception as e:
        out[cid] = {"error": str(e)[:100]}
        print(cid, "ERR", str(e)[:80], flush=True)
json.dump(out, open(W + "/web2026/yt_alltime.json", "w"), ensure_ascii=False)
