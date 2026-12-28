# New creator discovery for Opraah

Give each researcher **one prompt**. Each assignment targets **100 distinct new creators** across India, for **3,000 total**. The research begins with discovery in GPT or Muse. The existing Opraah profiles are examples of the depth to aim for and a way to screen out current talent.

## Keep the prompts fixed across weeks

**3,000 is the target.** Different topics can lead to the same person. Count a creator once only after checking the identity, roster status and ownership across all batches and prior weeks. Keep the prompts fixed and update the private ledger. A lead ID tracks one reservation. It does not prove two profiles belong to different people.

### Weekly reservations with Python

1. Download the handoff ZIP and keep a single private working folder. Place the internal name check CSV beside the extracted `muse-research` folder. Use the latest Opraah rosters for final clearance.
2. Each researcher proposes candidates in [proposals.csv](proposals.csv), one row per person or creator-led team. Include the batch ID, public name, primary profile link, all known Instagram handles, YouTube channel IDs and handles, and aliases. Use a vertical bar between multiple values. Include former handles and linked accounts. Save each submission as a distinct CSV in `private/inbox/`.
3. Run the following command from the folder containing `muse-research` and the private name check. Use the **same private folder every week** and one coordinator at a time.

```sh
python3 muse-research/reserve.py private --names Opraah-Internal-Name-Check.csv
```

4. The tool checks the screening index, internal names and the persistent ledger. It processes files alphabetically and rows in order. The first eligible proposal reserves the account. Later matches go to `private/review.csv` with the existing owner or source. Check same-name cases manually. For a distinct person with a matching name, the coordinator can enter a reviewed reservation directly into the ledger with a fresh ID and all verified keys. Resolve transfers by changing the owner on the original ledger row. Run again to regenerate queues. The script checks recorded keys and names, so a new alias with no known link requires human review.
5. Send each person their `private/queues/M01.csv` through `M30.csv` file after review. These contain open reservations, including earlier unfinished work. Only research those creators. Before setting a row to `approved`, check all linked accounts, the latest rosters, the returned dossier and the other batches. Mark exclusions `rejected` and retain the row. Count approved identities once, request replacements for shortfalls, and keep all history in `ledger.csv`. Archive processed submissions and the review file outside the inbox before the next run. Keep the ledger and name check private.
6. Use the shared sheet workflow below if you prefer manual coordination. Choose one authoritative tracker. Never start a fresh ledger for a new week.

## Shared sheet workflow

1. Import [claims.csv](claims.csv) once into a shared sheet. Give all 30 researchers access to the same live sheet. Keep one coordinator responsible for reservations. If a tool cannot update the sheet, the researcher sends a proposed list to the coordinator and waits for confirmation before deep research. A static CSV download cannot coordinate concurrent work. Reserve each lead once and use the statuses proposed, reserved, hold, rejected, transferred or approved. Use the same ID on transfer and keep the receiving batch as the current owner.
2. Share [screening-accounts.csv](screening-accounts.csv) with each prompt. It contains account keys from both December 28, 2026 roster exports, including agency talent, and additional signals from the creator knowledge graph and Wrapped. Refresh the check against the team's latest roster before approving a candidate. Use the internal name check or the original rosters for people without links. Keep internal files within the team. The coordinator can use the separate internal name check to look up normalized display names. Treat a name hit as a review signal. Confirm aliases and identity against the current source records.
3. Open a numbered prompt below, download the raw Markdown and attach it to GPT or Muse. Give the tool the screening file and current claims, or have the colleague do the checks directly. Ask it to propose candidates, then research only approved reservations in groups of five until 100 pass. Each prompt contains the full workflow and the same output contract.
4. Resolve overlap by the creator's dominant subject. For a tie, use the lower matching assignment number. The coordinator approves only one owner across all aliases, channels and joint accounts. A handoff keeps the original lead ID and updates the owner. Replacements come from the same research area. A candidate on hold counts only after clearance.
5. Collect each batch's XLSX and dossier archive privately. Check the 100 approved IDs against the tracker, then combine like-named tabs by header. Review duplicates across batches by account ID, channel ID, former handles and co-hosts. Count distinct approved creator identities, including a duo only once. Sort by opportunity score descending. Keep evidence and observation dates attached.

## Starting leads

The [starter pool](starter-leads.csv) contains **280 Instagram leads** from the earlier account coverage export. Each had a recorded audience of at least 500,000 and passed an initial exact handle and name screen. The counts are historical. Verify the current size, identity, activity, Opraah fit and roster status before claiming any lead. Some will fail the checks. This is a shared search queue. The team still needs to discover candidates independently, including YouTube creators and regional talent.

## Assignments

| Prompt | Discovery focus | New creators | Excel return |
|---|---|---:|---|
| [M01](M01/prompt.md) | Women’s fashion and styling | 100 | `Opraah_Discovery_M01.xlsx` |
| [M02](M02/prompt.md) | Men’s fashion and grooming | 100 | `Opraah_Discovery_M02.xlsx` |
| [M03](M03/prompt.md) | Makeup and beauty artistry | 100 | `Opraah_Discovery_M03.xlsx` |
| [M04](M04/prompt.md) | Skincare, haircare and personal care | 100 | `Opraah_Discovery_M04.xlsx` |
| [M05](M05/prompt.md) | Daily lifestyle and personal vlogs | 100 | `Opraah_Discovery_M05.xlsx` |
| [M06](M06/prompt.md) | Family, parenting and household life | 100 | `Opraah_Discovery_M06.xlsx` |
| [M07](M07/prompt.md) | Home, décor and organisation | 100 | `Opraah_Discovery_M07.xlsx` |
| [M08](M08/prompt.md) | Recipes and home cooking | 100 | `Opraah_Discovery_M08.xlsx` |
| [M09](M09/prompt.md) | Dining, street food and restaurant discovery | 100 | `Opraah_Discovery_M09.xlsx` |
| [M10](M10/prompt.md) | Travel and outdoor experiences | 100 | `Opraah_Discovery_M10.xlsx` |
| [M11](M11/prompt.md) | Fitness and sports training | 100 | `Opraah_Discovery_M11.xlsx` |
| [M12](M12/prompt.md) | Sports commentary and fandom | 100 | `Opraah_Discovery_M12.xlsx` |
| [M13](M13/prompt.md) | Mobile gaming and esports | 100 | `Opraah_Discovery_M13.xlsx` |
| [M14](M14/prompt.md) | PC, console and gaming entertainment | 100 | `Opraah_Discovery_M14.xlsx` |
| [M15](M15/prompt.md) | Consumer technology and gadgets | 100 | `Opraah_Discovery_M15.xlsx` |
| [M16](M16/prompt.md) | AI, software and digital productivity | 100 | `Opraah_Discovery_M16.xlsx` |
| [M17](M17/prompt.md) | Automotive and mobility | 100 | `Opraah_Discovery_M17.xlsx` |
| [M18](M18/prompt.md) | Personal finance and consumer money | 100 | `Opraah_Discovery_M18.xlsx` |
| [M19](M19/prompt.md) | Business, founders and careers | 100 | `Opraah_Discovery_M19.xlsx` |
| [M20](M20/prompt.md) | Education and exam preparation | 100 | `Opraah_Discovery_M20.xlsx` |
| [M21](M21/prompt.md) | Science, experiments and maker projects | 100 | `Opraah_Discovery_M21.xlsx` |
| [M22](M22/prompt.md) | Comedy sketches and characters | 100 | `Opraah_Discovery_M22.xlsx` |
| [M23](M23/prompt.md) | Stand-up, satire and commentary | 100 | `Opraah_Discovery_M23.xlsx` |
| [M24](M24/prompt.md) | Dance and choreography | 100 | `Opraah_Discovery_M24.xlsx` |
| [M25](M25/prompt.md) | Music and independent performers | 100 | `Opraah_Discovery_M25.xlsx` |
| [M26](M26/prompt.md) | Film, TV and pop culture | 100 | `Opraah_Discovery_M26.xlsx` |
| [M27](M27/prompt.md) | Podcasts and long-form interviews | 100 | `Opraah_Discovery_M27.xlsx` |
| [M28](M28/prompt.md) | Art, crafts and visual production | 100 | `Opraah_Discovery_M28.xlsx` |
| [M29](M29/prompt.md) | Pets, wildlife and nature | 100 | `Opraah_Discovery_M29.xlsx` |
| [M30](M30/prompt.md) | Culture, heritage and local storytelling | 100 | `Opraah_Discovery_M30.xlsx` |
| **Total** | **30 assignments** | **3,000** | **30 workbooks** |

## Eligibility and scope

The starting size threshold is **500,000 Instagram followers or 500,000 YouTube subscribers on one verified account**. The coordinator can change the threshold for a future run across all prompts. Look for creator-led, active channels serving Indian audiences. Use evidence of content, language or market activity. A national audience is only one possible fit. Include regional and local voices. A profile with no visible brand work can still qualify.

Screening keys use `ig/handle`, `yt/handle`, `yt-id/ChannelID`, `yt-c/name`, `yt-user/name` and `yt-path/name`. Strip query strings, leading @ and trailing slashes. Lowercase handles and preserve channel ID case. A confirmed existing creator is excluded. A name match, a possible alias or a graph-only match requires a check. The account index alone cannot clear an identity. The December exports have 953 rows with neither platform link. Check the names and aliases of these records before approving a new creator. Use the private name check and the current roster to resolve missing accounts. Queue uncertainty for the coordinator.

Use the [exclusive dossier structure](../knowledge-graph/exclusive_knowledge_graph/creators_final/creator-001-ravi-kumar-rajan.md) for depth, the [knowledge base guide](../knowledge-graph/opraah_knowledge_base/README.md) for evidence grades and the [brand directory](../knowledge-graph/brands.csv) for sector labels. New creators need their own history. Research their career from the beginning and their recent performance through the run date. Use the full career timeline for each new creator.

## Scoring

Every prompt sets the same 100-point scale. Size contributes 20 points, typical video reach 20, engagement 15, consistency 10, disclosed brand work 15 and Opraah fit 20. Use the highest qualifying audience on one account. Rank by supported points, then evidence coverage, audience size and lead ID. A gap in the data stays visible. Proposed brands have their own four-point relevance score and a separate conflict check.

## Review a return

- Confirm the account and size evidence, latest roster check and ownership of every approved creator. Check the top ten and a sample of lower-ranked profiles against the source links.
- Reconcile dated posts, disclosures, audio credits, creator history and each score with source evidence. Keep any unverifiable birthday or family details blank. A missing public detail is a valid outcome.
- Check that every approved creator has a Markdown dossier, a matching graph record and a row in the Excel Creators tab. If fewer than 100 qualify, record the shortfall and resume from the saved queue. Only count approved, distinct identities toward 3,000.
