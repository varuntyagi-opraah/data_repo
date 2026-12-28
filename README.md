# Opraah data

## Creator research in Muse

For each collection run, give each researcher one of the [20 numbered Muse prompts](muse-research/README.md). Each prompt includes its assigned creators, links to their dossiers, workbook row references, research instructions and the required Excel sheets. Use the [ownership manifest](muse-research/assignments.csv) to find who handles a particular roster ID, creator name or account.

New Muse research runs **from December 1, 2026 at 00:00 IST through the time of the run**. The same window applies to Wrapped metrics and updates to the creator knowledge graph. Use the existing data through November as the baseline, reconcile any December overlap, and extend each creator’s last verified coverage on subsequent runs. Report each calendar month separately, with the open month labelled month-to-date.

Start with a creator's final Markdown dossier for their pitch card, category, language, source-linked account history and brand relationships. Use the Wrapped workbook for the original platform numbers and soundtrack selection. Use the post-level tables for the reel or upload behind a count. For example, a lifestyle creator's dossier can suggest a skincare focus. The Muse assignment checks recent posts for that theme, records how often it occurs, and links the posts supporting the classification.

The handoff covers 1,951 final dossiers across three tiers and assigns 34 additional Wrapped leads for identity checks. All 20 workbooks use the same evidence keys, publication windows and sheet headers so the coordinator can combine the returns and trace a summary back to a post or source cell.

## Data collections

| Dataset | Contents |
| --- | --- |
| [Wrapped 2026 master workbook](wrapped/2026/opraah_wrap_2026.xlsx) | 176 Instagram and 71 YouTube roster entries with soundtrack, artist, selection basis, platform metrics, and reported brand activity |
| [Additional 18 creators workbook](wrapped/2026/additional-18-creators/18-creators-reviewed.xlsx) | 18 soundtrack selections, reviewed Instagram evidence, song usage, and YouTube metrics with supporting videos |
| [Wrapped app profile metrics](wrapped/2026/app-profile-metrics.csv) | 265 profile records with the app's assigned song and artist, followers, views, and available engagement counts |
| [Post-level evidence](wrapped/2026/evidence/README.md) | 36,314 unique Instagram reels and 16,681 unique YouTube uploads, including observation dates and available reel song credits |
| [Creator and brand knowledge graph](knowledge-graph/README.md) | Creator profiles, brand sectors, and dated creator–brand relationships with public evidence links |
| [Original creator research](knowledge-graph/README.md#source-files) | Source Markdown, final dossiers, graph tables and research history from the local knowledge graph |
| [CS-TM WhatsApp dataset](whatsapp/cs-tm/) | Merged transcript, passages, attachments index, source-line map, manifest and searchable SQLite database |

## Which song and view fields to use

Use **Wrapped soundtrack** for the track selected for the creator's story. **Requested song** records the main roster's original selection. Reel song credits and the supplemental **Observed song usage** sheet describe music identified in specific posts. A reused library track can differ from the song on a creator's most-viewed reel.

The main workbook is a public export of the supplied `opraah_wrap_2026.xlsx`. Its source tabs are `Instagram` and `YouTube (2)`. The December 28 source file has SHA-256 `03e35917798d7344cc4bf742bc9200d71276fe9f0b6f72296de167c9bc25575c`. It keeps the public performance fields and joins soundtrack metadata by vendor code and roster platform. The app CSV identifies each assigned track by matching its manifest fingerprint to the labeled soundtrack catalog. Profile summaries, post observations and engagement totals can have different coverage. Use one measurement basis for each comparison.

The supplemental workbook preserves Instagram identity holds and partial-coverage labels. Its **Prior** sheets come from the reviewed December 24 workbook. For YouTube, use the **Creators and soundtracks** and **Verified YouTube videos** sheets for the subsequent collection of 1,456 public videos across 13 channels. The publication window runs from January 1 through December 11, 2026. Eight creators had no YouTube channel confirmed by the roster owner. Empty metrics represent missing or inapplicable observations.

## Updating a release

Keep corrected files at the same path and record the source and observation date in the commit. Create a year folder for a new Wrapped edition. Keep supplemental cohorts under their year. Update graph joins and evidence links together.

Prepare refreshed exports in the source workspace, then commit the data files here.

The [Wrapped application](https://github.com/Opraah/internal-fe/tree/main/apps/op-wrapped-2026) maintains its own release process.
