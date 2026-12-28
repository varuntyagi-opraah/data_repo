"""Shared work claims so several agents (Claude, Codex, ...) never research the same creator twice.
  python3 claim.py next  <agent> <n> [--need digest]   # claim the next n unresearched NX creators by reach; prints ids
  python3 claim.py done  <agent> <id,id,...>           # mark finished (result file written)
  python3 claim.py release <agent> <id,id,...>         # give back unfinished ids
  python3 claim.py status                              # who holds what
State: ~/Downloads/creator_research/nonexclusive/claims.json (append-only history; never delete)."""
import fcntl, json, os, sys, time

BASE = os.path.expanduser("~/Downloads/creator_research/nonexclusive")
PATH = os.path.join(BASE, "claims.json")
LOCK = PATH + ".lock"
STALE_H = 6  # a claim older than this with no result is treated as abandoned


def now():
    return time.strftime("%Y-%m-%d %H:%M")


def locked(fn):
    with open(LOCK, "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        st = json.load(open(PATH)) if os.path.exists(PATH) else {"claims": {}, "history": []}
        out = fn(st)
        tmp = PATH + ".tmp"
        json.dump(st, open(tmp, "w"), indent=1)
        os.replace(tmp, PATH)
        return out


def has_result(cid):
    return os.path.exists(os.path.join(BASE, "results", cid + ".json"))


def active(st, cid):
    c = st["claims"].get(cid)
    if not c or c["status"] != "claimed":
        return False
    age_h = (time.time() - time.mktime(time.strptime(c["since"], "%Y-%m-%d %H:%M"))) / 3600
    return age_h < STALE_H


def nxt(agent, n, need_digest):
    order = json.load(open(os.path.join(BASE, "order.json")))

    def f(st):
        got = []
        for _, cid, name in order:
            if has_result(cid) or active(st, cid):
                continue
            if need_digest and not os.path.exists(os.path.join(BASE, "digest", cid + ".md")):
                continue
            st["claims"][cid] = {"agent": agent, "status": "claimed", "since": now(), "name": name}
            st["history"].append([now(), agent, "claim", cid])
            got.append(cid)
            if len(got) >= n:
                break
        return got
    return locked(f)


def mark(agent, ids, status):
    def f(st):
        for cid in ids:
            st["claims"][cid] = {**st["claims"].get(cid, {}), "agent": agent, "status": status, "since": now()}
            st["history"].append([now(), agent, status, cid])
    locked(f)


def status():
    st = json.load(open(PATH)) if os.path.exists(PATH) else {"claims": {}}
    by = {}
    for cid, c in st["claims"].items():
        k = (c["agent"], c["status"] if c["status"] != "claimed" or active(st, cid) else "stale")
        by.setdefault(k, []).append(cid)
    for (a, s), ids in sorted(by.items()):
        print(f"{a:8} {s:9} {len(ids):4}  {','.join(sorted(ids)[:12])}{' ...' if len(ids) > 12 else ''}")
    print("results files:", len(os.listdir(os.path.join(BASE, "results"))), "| digests:", len(os.listdir(os.path.join(BASE, "digest"))))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "next":
        print(",".join(nxt(sys.argv[2], int(sys.argv[3]), "--need" in sys.argv)))
    elif cmd in ("done", "release"):
        mark(sys.argv[2], sys.argv[3].split(","), "done" if cmd == "done" else "released")
    else:
        status()
