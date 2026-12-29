# Opraah data

## Discover new creators with GPT Pro and Muse

The [85 category prompts](muse-research/README.md) give each researcher a distinct subject, covering all 26 Team Side labels and additional specialist fields. Each colleague searches independently for 100 to 500 Indian creators for potential exclusive representation. The team target is 27,900 distinct prospects.

Use the [Team Side category index](muse-research/README.md#team-side-category-index) for direct links to Tech, AI, Coding, Wellness, Nutrition and the other fields. Each prompt includes a multilingual search plan with flexible regional targets. Each researcher audits posts from January 1, 2026 through the research date. The 31-sheet workbook includes post-level views, plays, likes, comments, shares and saves, platform and monthly summaries, brand rankings, languages, public business contacts, scores and available Muse insights and demographics. The Attempts sheet records what was checked, what was found, access limits and remaining work. Muse finds the creators and completes the platform data knowledge graph and workbook first. Upload the entire Muse workbook to GPT Pro for fresh research on every listed creator. Both tools return their own workbook, Markdown dossiers and JSON graphs using the same creator IDs. Varun Tyagi reviews the two packages and combines the evidence into one graph and workbook per category. Use the [account index](muse-research/screening-accounts.csv), current rosters and [previous prospects](muse-research/round-01.csv) for screening. Keep research returns and business contacts private.

The existing dossiers illustrate the profile depth, including career history, public background, content audits, highlights, brand work and dated sources. The data collections below support identity checks and give researchers examples of how to document evidence.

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
