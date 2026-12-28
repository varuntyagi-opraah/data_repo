"""Judge digests with the LOCAL Qwen model (mlx_lm.server at 127.0.0.1:8080), zero Claude tokens.
  python3 -B qwen_judge.py ids NX-S-076,NX-067      # writes creator_research/nonexclusive/results_qwen/<ID>.json
  python3 -B qwen_judge.py compare NX-S-076,...      # compare with Claude results of the same ids
Guard: every row's url must appear verbatim in the digest, otherwise the row is dropped (no invented links)."""
import json, os, re, sys, time, urllib.request

BASE = os.path.expanduser("~/Downloads/creator_research/nonexclusive")
OUT = os.path.join(BASE, os.environ.get("QOUT", "results_qwen"))
os.makedirs(OUT, exist_ok=True)
URL = "http://127.0.0.1:8080/v1/chat/completions"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from research import BLOCK
BIO = r"(?i)wiki(bio|fy|star)|starsunfolded|famousbirthdays|celebsagewiki|biography|networth|net-worth|thepersonage|stardom|socialblade|hypeauditor|starngage|feedspot|favikon|vidiq|playboard"
KEYS = ["achievements", "background", "family", "vehicles", "brand_press", "controversies", "news", "accounts"]

SYSTEM = """You extract facts about ONE Indian social-media creator from a digest of web search results, for an internal brand-pitch knowledge base.
Rules:
- Use ONLY the digest. Never invent facts or URLs. Every row's url must be copied exactly from the digest.
- Attribute a fact only if the line clearly refers to THIS creator (same Instagram handle, same YouTube channel, or full name with matching niche/city). Namesakes: leave out and mention in not_found.
- confidence: "Verified" = creator's own account/post or reputable outlet naming the handle/channel; "Likely" = reputable outlet naming the full name with matching niche; "Unverified" = stats/aggregator sites or weak match.
- Never record full birth dates, net worth or income, phone numbers, street addresses, private emails, vehicle registration numbers, or private (non-public) relatives.
- If age is unknown or the creator may be under 18, use only achievements, background (professional), brand_press, accounts.
- brand_press only when the text says partnership / ambassador / campaign / sponsored. Do not call a likely promotion paid.
- One short sentence per detail. Dates as YYYY-MM-DD, YYYY-MM, YYYY or "-".
Reply with ONLY a JSON object:
{"identity_note": str, "summary": str (2-3 sentences, only confirmed facts), "achievements": [row], "background": [row], "family": [row], "vehicles": [row],
 "brand_press": [row], "controversies": [row], "news": [row], "accounts": [row], "not_found": [str], "reported_minor": bool}
row = {"date": str, "detail": str, "confidence": str, "checked": str (source type), "url": str}"""


THINK = os.environ.get("QTHINK", "1") == "1"


def ask(digest, think=THINK):
    body = {"model": "Qwen3.8-27B-4bit", "temperature": 0, "max_tokens": 8000 if think else 3000,
            "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": digest}],
            "chat_template_kwargs": {"enable_thinking": think}}
    req = urllib.request.Request(URL, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=900) as r:
        return json.load(r)["choices"][0]["message"]["content"]


def parse(text):
    text = re.sub(r"(?s)<think>.*?</think>", "", text or "")
    m = re.search(r"(?s)\{.*\}", text)
    return json.loads(m.group(0)) if m else None


def judge(cid):
    dig = open(os.path.join(BASE, "digest", cid + ".md"), encoding="utf-8").read()
    t0 = time.time()
    raw = ask(dig)
    try:
        d = parse(raw)
    except ValueError:
        d = None
    if not d:
        open(os.path.join(OUT, cid + ".failed"), "w").write(time.strftime("%Y-%m-%d %H:%M") + " bad JSON\n")
        return cid, "bad JSON", round(time.time() - t0)
    dropped = 0
    head = dig.split("\n", 2)
    name = head[0].split(" ", 2)[2].strip() if len(head[0].split(" ", 2)) > 2 else ""
    m = re.search(r"IG @([\w.]+)", dig)
    h = m.group(1).lower() if m and m.group(1) != "-" else ""
    ym = re.search(r"YT https?://(?:www\.)?youtube\.com/(@[\w.\-]+)", dig)
    yh = ym.group(1).lower() if ym else ""
    words = [w for w in re.split(r"\s+", re.sub(r"[^\w\s]", " ", name)) if len(w) > 1]
    STRICT = os.environ.get("QSTRICT") == "1"
    ids = [x for x in (h, yh, ("" if STRICT else (" ".join(words).lower() if len(words) >= 2 else ""))) if x and len(x) >= 4]
    if STRICT and not ids:
        d = {k: [] for k in KEYS}
    for k in KEYS:
        keep = []
        for r in d.get(k) or []:
            ok = isinstance(r, dict) and r.get("url") and r["url"] in dig and r.get("detail") and k != "family"
            if ok:
                lines = dig.splitlines()
                k_ = next((n for n, ln in enumerate(lines) if r["url"] in ln), None)
                ctx = (" ".join(lines[k_:k_ + 2]) if k_ is not None else "").lower() if STRICT else \
                      (next((ln for ln in lines if r["url"] in ln), "") + " " + dig[dig.find(r["url"]):dig.find(r["url"]) + 1300]).lower()
                ok = any(x in ctx for x in ids) and not any(re.search(rx, r["detail"]) for _, rx in BLOCK)
            if not ok:
                dropped += 1
                continue
            own = (h and f"instagram.com/{h}" in r["url"].lower()) or (yh and yh in r["url"].lower())
            if re.search(BIO, r["url"]):
                r["confidence"] = "Unverified"
            elif r.get("confidence") == "Verified" and not own:
                r["confidence"] = "Likely"
            r["checked"] = (r.get("checked") or "") + "; machine-extracted (local Qwen), " + ("handle-matched, not reviewed" if STRICT else "guarded")
            keep.append(r)
        d[k] = keep
    d.update({"id": cid, "searches_run": 0, "method": "local Qwen judge over script digest (qwen_judge.py)" + (", strict handle-match" if os.environ.get("QSTRICT") == "1" else "")})
    for k in ("summary", "identity_note"):
        d[k] = ""      # free text cannot be checked mechanically; not kept
    d["reported_minor"] = True if not d.get("reported_minor") is False else False
    json.dump(d, open(os.path.join(OUT, cid + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return cid, f"rows {sum(len(d[k]) for k in KEYS)} dropped(url not in digest) {dropped}", round(time.time() - t0)


def compare(ids):
    tot = {"claude": 0, "qwen": 0, "shared_url": 0}
    for cid in ids:
        c = json.load(open(os.path.join(BASE, "results", cid + ".json")))
        q = json.load(open(os.path.join(OUT, cid + ".json"))) if os.path.exists(os.path.join(OUT, cid + ".json")) else {}
        cu = {(k, r["url"]) for k in KEYS for r in c.get(k) or [] if "news.google" not in r.get("url", "")}
        qu = {(k, r["url"]) for k in KEYS for r in q.get(k) or []}
        shared = {u for _, u in cu} & {u for _, u in qu}
        tot["claude"] += len(cu); tot["qwen"] += len(qu); tot["shared_url"] += len(shared)
        print(f"{cid:10} claude {len(cu):2} qwen {len(qu):2} shared {len(shared):2} | qwen-only: {[r['detail'][:70] for k in KEYS for r in q.get(k) or [] if r['url'] not in {u for _, u in cu}][:2]}")
    print(tot)


def loop(until_hhmm):
    """judge ready digests with no Claude/Codex result and no Qwen output yet, in reach order, until HH:MM (IST)"""
    order = json.load(open(os.path.join(BASE, "order.json")))
    while True:
        todo = [c for _, c, _ in order if os.path.exists(os.path.join(BASE, "digest", c + ".md"))
                and not os.path.exists(os.path.join(BASE, "results", c + ".json")) and not os.path.exists(os.path.join(OUT, c + ".json")) and not os.path.exists(os.path.join(OUT, c + ".failed"))]
        if not todo:
            time.sleep(60)
        for c in todo[:1]:
            print(time.strftime("%H:%M"), *judge(c), flush=True)
        if time.strftime("%H%M") >= until_hhmm:
            return


if __name__ == "__main__":
    if sys.argv[1] == "loop":
        loop(sys.argv[2])
        sys.exit()
    ids = sys.argv[2].split(",")
    if sys.argv[1] == "compare":
        compare(ids)
    else:
        for cid in ids:
            print(*judge(cid), flush=True)
