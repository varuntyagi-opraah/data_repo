# Opraah creator knowledge base - START HERE (context for a new chat)

Last updated: 2026-12-02. Read this whole file first; it replaces repeating the original prompts.
Older, longer notes are kept in `docs/creator_context_history_to_2026-12-02.md` (nothing was deleted).

## 1. The task
The user works at **Opraah** (creator management / influencer marketing, India). We build an **internal** knowledge base
(never published) so sales, brand partnerships and creator management can pitch creators to brands fast and safely.
It will later feed an internal chatbot (not built yet; not requested now). Six uses:
1. Pitch fast: category, tags, city, language, past brand work with proof links, safety flags.
2. Match creator to brief; spot conflicts (a creator who already did a competitor brand).
3. Brand-safety check (alcohol, betting, piracy, political, sexualised, hate/violence, child safety, claims); no content = UNKNOWN - CANNOT ASSESS, never "safe".
4. History: has the creator worked with this brand, when, **paid (A) or only likely (B)**?
5. Train new joiners / chatbot: answer only from files, with source + date + confidence; UNKNOWN when unverified.
6. Never mislead a brand: do not call a likely demo a paid deal.

## 2. Standing rules (from the user)
- **Never delete data.** Originals stay untouched. New files keep ALL supplied text (appendix) plus new structured data.
- A = disclosed / proof token (#ad, #Collaboration, paid-promotion flag, sponsor statement, discount code, affiliate link with disclosure).
  B = looks promotional, no disclosure (never call paid). C = no sponsorship signal. Counts must add up.
- Every fact: source link, date, confidence (Verified = creator's own post/profile or official data; Likely; Unverified; Unknown). Never invent.
- Use only roster handles; never attribute a similar-name account. City level only. No home address, private phone, net worth, full birth date.
- Reported minors: professional information only. Internal roster fields (emails, phones, vendor codes, Exec POC) are NOT put in MD files.
- User wants short, plain answers. Say what is unknown. Report failures honestly.

## 3. Where things are (all under `~/Downloads/`)
| Path | What |
|---|---|
| `opraah_knowledge_base/` | **Master layer**: `README.md`, `creators_master.csv/.json`, `brands_master.csv`, sector conflict lists, by_category/city/language/team pages, `find.py` search tool, ZIP |
| `exclusive_knowledge_graph/creators_final/` | 222 Exclusive dossiers (`creator-NNN-name.md` = roster row), `INDEX.md`, `index.csv`; `knowledge_graph/` graph; originals in `exclusive-creators-all-222 (1)/` (never modify) |
| `superexclusive_knowledge_graph/` | 14 Super Exclusive people: `creators/`, `knowledge_graph/`, `source/` (user's Meta-chatbot audits, untouched), ZIP |
| `nonexclusive_knowledge_graph/` | 1,715 Non-Exclusive dossiers + graph; `source/` (batch ZIP files unpacked); stubs = `creator-nx-s-NNN` (no Instagram handle, not audited) |
| `creator_research/` | Per-creator web research for subagents: `RULES.md`, `*/briefs/`, `*/results/`; exclusive order in `exclusive/order.json` |
| `opraah_data/` | Rosters (`exclusive-roster-2026-11-16.csv`, `non-exclusive-roster-2026-11-16.csv`), `yt_api.txt` (YouTube key: never print or save), partner profiles (internal, not merged) |
| `insta_scraper/` | Instagram scraper repo, SQLite `data/opraah.db` (backups `data/opraah.backup-*.db`), this file |
| `exclusive_knowledge_graph/scripts/` | The whole pipeline (below) |
Supplied inputs: `~/Downloads/all_14_creators_complete.zip` (Super Exclusive), `nonexclusive-creators-batch-*.zip` and `nonexclusive-creators-stubs-all-517.zip` (Non-Exclusive).

## 4. Pipeline (in `exclusive_knowledge_graph/scripts/`)
- `build_final.py` builds dossiers; `DATASET=nonexclusive` switches set (`config.py`). `build_graph.py` builds the graph. `se_build.py` builds Super Exclusive. `kb_master.py` builds `opraah_knowledge_base/`.
- `kb_common.py`: pitch card, brand sectors (`brand_sectors.txt`), languages, 10-check safety matrix, appendix helpers.
- `yt_fetch.py` / `se_youtube.py` (official YouTube API, cached), `yt_classify.py` (A/B/C rules), `identity.py`, `nx.py` (ZIP ingest), `research.py` (screens subagent results), `se_data.py`, `se_notes.py`, `se_profiles.py`, `research_briefs.py`.
- `run_nonexclusive.sh [scrape]`: unpack ZIPs, collect missing Instagram (hours), YouTube (`--no-comments`), rebuild Non-Exclusive.
Non-Exclusive research: `DATASET=nonexclusive python3 -B research_briefs.py nonexclusive` writes briefs; results go to `creator_research/nonexclusive/results/NX-nnn.json`; `build_final.py` merges them.
Rebuild all: `cd ~/Downloads/exclusive_knowledge_graph/scripts && python3 -B build_final.py && python3 -B build_graph.py && python3 -B se_build.py && python3 -B kb_master.py`
(Non-Exclusive: `./run_nonexclusive.sh`). Rebuilds always regenerate outputs; do not hand-edit them. Hand inputs: `categories.txt`, `brand_aliases.txt`, `ig_review.csv`, `brand_sectors.txt`, `se_notes.py`, `se_profiles.py`.

## 5. Current state (2026-12-02)
- **Exclusive (222)** and **Super Exclusive (14)**: dossiers, graph, pitch cards, safety matrix, appendices with all supplied text. 3 creators (Mahi Deswal, Suhana Grover, Tage Tunia) are on both rosters; kept once in the master.
- Web research (news, brand press, controversies, awards) done for all 14 Super Exclusive and ALL 221 Exclusive (a few files are empty because only namesakes or a refused search; Dhruv Raj Chauhan 085 needs a retry) (order in `creator_research/exclusive/order.json`; results in `creator_research/exclusive/results/`). none remain. For Non-Exclusive use the same method (8 subagents x 4 creators, 5 searches each, per user message; WebSearch allows 200 per message) but only for larger accounts. The user now cares more about pitch data than awards/family; research is optional.
- YouTube channels the roster lacks: `scripts/yt_discover.py` found 18 Exclusive channels linked from the creator's own Instagram bio / link page (official API, latest 300 uploads); dossiers show `youtube_channel_found_via`. 66 Exclusive rows still have no channel. Single-video bio links were skipped.
- **Non-Exclusive (1,715)**: 87 web research results saved. The latest pass added 12 creators and refreshed NX-603, NX-074, NX-735 and NX-773, with 63 sourced findings across all 16. NX-769 still has no evidence rows. Next missing accounts by roster order are NX-786, NX-776 and NX-643. The existing results and generated outputs were archived before the rebuild under `creator_research/nonexclusive/history/continuation-20261202T110848Z/`. The Instagram run reached its rebuild stage. The dossier, graph and master rebuild verification is pending. Check `nonexclusive_knowledge_graph/last_run.log` and `insta_scraper/data/kg/nonexclusive_research_2026-12-02_continuation/` for progress. Never start a second scraper while one runs.
- YouTube quota (10,000/day, shared key) resets 13:30 IST. On 2 Dec all 376 Non-Exclusive channels were collected (none pending) and GamerFleet's LitFleet (4.33M) was added. The Non-Exclusive dossiers still need a rebuild to show it.

## 6. Needs a human decision or action
- **ADITECH (Exclusive 221)**: child-safety review flag (several 2023-24 titles about romantic proposals involving girls described as 10-12). Hold from pitches until reviewed.
- Mythpat (GTA 6 stream clip, Nov 2026), Sourav Joshi (HIBOX probe mention 2024, E20 apology 2026, dog-bowl dare backlash), Slayy Point (Elvish Yadav dispute 2024; Delhi High Court deepfake suit 2026): read their safety sections before any pitch.
- Savage Siblings (002) and Kratika Moyal (106): possible minors; confirm age and guardian consent.
- Nayan Shelke (166): roster Instagram looks like a team account; personal one may be @assassinsarmy01.
- Roster identity issues: Bandana Rai (168) Instagram bio says Bibek Jung Kunwar; Rakesh Sharma (217) city Bulandshahr per press vs Meerut on roster; Shivam Grover (055) Delhi vs Chandigarh; Alfesh Shaikh (119) and Nazmeen Sulde (117) were booked in July 2025 over a car-bonnet dance (reported open).
- Open choices for the user: internal contact details in a separate restricted file; merge the internal partner-profile spreadsheet; combined all-sets graph; rates / audience fields (UNKNOWN everywhere, must come from the team).
- Roster oddities: Sejal Bhadoria rows 131 and 210 (same person); `ishowayuu` Instagram shared by Sahil (164) and Vivek Chaurasia (216).

## 7. Gotchas learned
- Instagram scraper: logged-out, about 300 requests/hour, no Meta token (so many posts lack likes/comments). It backs off when Instagram says "slow down"; do not bypass.
- WebSearch tool: 200 searches per user turn shared by all subagents; subagents cost about 60-120k tokens each. Subagents must not fetch a refused page by another route. Spawn them only when the user asks.
- `#Collaboration` counts as disclosure (A). Keyword safety flags can be false (open the link); "no flag" is not a clearance.
- Brand sector map covers about half of brand names; unclassified brands are invisible to conflict checks.
- `se_data.py` etc set `DATASET=superexclusive`; `config.py` default is Exclusive.
- Do not print or save the YouTube API key. No secrets in MD files.

- `Opraah Final Creator Dossiers/` (in insta_scraper) is a copy of the three creator folders for the user; refresh it after each rebuild by copying changed `.md` files.

## Update 2026-12-04 (round 5)
- Non-Exclusive web research now covers ~223 creators (round 5 added 52, ids in `creator_research/nonexclusive/round5.json`; many came back thin or empty: namesakes, refused searches, no roster handle). Results validated (no drops), dups.py, NX build, graph and `kb_master.py` rebuilt; master = 1,947 creators, 560 with disclosed (A) brands, 207 REVIEW BEFORE PITCH.
- New duplicates noted by agents: NX-786 = EX-087, NX-S-158 = EX-100, NX-768 vs EX-054, NX-S-503 vs NX-067 (not merged).
- Check NX-643 (Assassins ARMY) wedding date 5 Dec 2026 in its file. Two agents used 3 searches (NX-768, NX-S-229).
- Nothing deleted. 'Opraah Final Creator Dossiers/Non-Exclusive' refreshed from the rebuild; Exclusive and Super Exclusive folders unchanged this round.

## Update 2026-12-10 (cheaper research pipeline)
- `scripts/web_auto.py` (no LLM): Wikidata (identity only by own IG/YouTube id) + Wikipedia summary + Google News RSS -> `creator_research/nonexclusive/auto/`. User approved sending NX names/handles to Wikidata/Google News.
- `scripts/digest.py` (venv `exclusive_knowledge_graph/.venv`, ddgs + trafilatura): 2 free searches + page extracts -> `nonexclusive/digest/<ID>.md` (~3 KB). Claude judges (normal model, NEVER Haiku) read 25 digests each, no web tools: ~4.6k tokens/creator vs ~16k before.
- `nx_yt_candidates.py` + `yt_discover.py`: YouTube channels from creators' own IG bios (294 found).
- Accuracy guards: research.py shows Google News headlines only if the headline contains the creator's handle; others stay in auto/ as leads for the judges. Local Qwen (`insta_scraper/local_llm`, `qwen_judge.py` -> `results_qwen/`) is TEST ONLY and never merged: first test showed full birth date, private father, wrong name spelling, inflated confidence, 2/4 bad JSON.
- Never delete data (user repeated 10 Dec).
- Progress log with dates/times of finished work: `PROGRESS_LOG.md` (same folder). Update it after every finished step.

