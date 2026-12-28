# Opraah creator knowledge base (INTERNAL - not for publication)

One place to answer: who fits a brief, what have they done for brands, is it safe, and is there a conflict.
Built 1-2 Dec 2026 from Instagram and YouTube data (official YouTube API; Instagram public pages), the 16 Nov rosters,
and web research. Every creator file starts with a **PITCH CARD** - read that first.

## What is here
| File | Use |
|---|---|
| `creators_master.csv` / `.json` | One row per creator: category, tags, city, language, followers, engagement, manager, disclosed brands (A), likely-only brands (B), recent sectors, safety status, what is unknown, file path |
| `find.py` | Search the master table from a brief (examples below) |
| `brands_master.csv` | Brand -> sector -> creators with disclosed work (with proof link) and creators with likely-only work |
| `sector_conflicts_last_180_days.csv`, `by_sector_exposure.md` | Who worked in which sector recently (competitor check) |
| `by_category.md`, `by_city.md`, `by_language.md`, `by_team.md` | Browse lists |
| Creator files | `../exclusive_knowledge_graph/creators_final/`, `../superexclusive_knowledge_graph/creators/`, `../nonexclusive_knowledge_graph/creators_final/` (path is in the master table) |
| Graph | `knowledge_graph/` folder inside each set (graph.json, nodes.csv, edges.csv) |

## Answer a brief in 2 minutes
Brief: "tech creator in Delhi, phone launch, no controversy".
```
python3 find.py --category "Technology" --city Delhi --exclude-sector Smartphones --no-review
```
`--exclude-sector` removes anyone with Smartphone brand work (disclosed OR likely) in the last 180 days. Then open each file's pitch card,
quote only the **A** rows with their proof links, and read the safety table.
Other filters: `--language Hindi --min-followers 200000 --team Gaming --tag skincare --brand Meesho --no-notes --set Exclusive`.

## Definitions (use these words with brands)
- **A = disclosed**: the creator's own caption or video carries a proof token (#ad, #Collaboration, paid-promotion label, sponsor statement, discount code, affiliate link with disclosure). Safe to cite as past disclosed work, with the link.
- **B = looks promotional, no disclosure found.** May be a gift, demo or personal purchase. Never call it paid.
- **C = no sponsorship signal.**
- **Confidence**: Verified = creator's own profile/post or official data; Likely = roster, news read, or rule-based; Unverified = search summary or low-quality site; Unknown = not found.

## Brand safety
Every file has a 10-check table (alcohol, betting/real-money gaming, loan apps, piracy, political, sexualised, strong profanity,
hate/violence/self-harm, child safety, misleading-claim wording) built from captions, video titles and descriptions, plus reported controversies.
- `REVIEW BEFORE PITCH` = a high-severity keyword category (betting, loan, piracy, hate/violence, child safety) or a reported controversy.
- `CONTENT NOTES` = alcohol, political, profanity, sexualised or claim wording found. Check fit for the brand.
- `UNKNOWN - CANNOT ASSESS` = no content collected. Never treat as safe.
- "No keyword flag" is **not** a clearance. Videos were not watched. Keyword hits can be false (open the link).
Flagged by people, not keywords: **ADITECH** has child-safety review items (titles about romantic proposals involving girls described as 10-12 years old).

## Known limits
- Rates, contracts, exclusivity, audience age/gender/geography: UNKNOWN everywhere (internal or creator-only data). Fields are in the card for the team to fill.
- Internal contact details are not in these files. Cards show public contacts and "through Opraah management".
- Sector map covers about half of brand names (the long tail of one-off brands is "Unclassified"). Conflict checks therefore miss unclassified brands; read the brand list in the card too.
- Language is guessed from captions/titles plus YouTube audio language; a Hindi-speaking creator with English titles shows as English.
- Instagram likes/comments are partly missing (no Meta token). YouTube sponsorships are checked on the latest 300 uploads for super exclusive, all collected uploads for others.
- Research notes (awards, family, news) exist only for: all 14 super exclusive and the 10 largest exclusive creators. Others show "Nothing found" only where research ran.
- Non-Exclusive creators are added after their Instagram collection completes.
- Reported minors: only professional information; confirm age and guardian consent first.

## Refresh
`exclusive_knowledge_graph/scripts/`: `python3 -B build_final.py` (Exclusive; `DATASET=nonexclusive` for the others), `python3 -B se_build.py` (Super Exclusive), then `python3 -B kb_master.py`.
Sector map: `brand_sectors.txt`. Safety words: `kb_common.py`.
