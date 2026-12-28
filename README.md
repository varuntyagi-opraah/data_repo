# Opraah data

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

The main workbook uses the Instagram sheet and the richer second YouTube sheet from the supplied master. It keeps the public performance fields and joins soundtrack metadata by vendor code and roster platform. The app CSV identifies each assigned track by matching its manifest fingerprint to the labeled soundtrack catalog. Profile summaries, post observations and engagement totals can have different coverage. Use one measurement basis for each comparison.

The supplemental workbook preserves Instagram identity holds and partial-coverage labels. Its **Prior** sheets come from the reviewed December 24 workbook. For YouTube, use the **Creators and soundtracks** and **Verified YouTube videos** sheets for the subsequent collection of 1,456 public videos across 13 channels. The publication window runs from January 1 through December 11, 2026. Eight creators had no YouTube channel confirmed by the roster owner. Empty metrics represent missing or inapplicable observations.

## Updating a release

Keep corrected files at the same path and record the source and observation date in the commit. Create a year folder for a new Wrapped edition. Keep supplemental cohorts under their year. Update graph joins and evidence links together.

The workbook builder uses Python 3 and openpyxl. It takes the local Opraah workspace and Downloads directory as arguments. It reads the internal source workbooks, soundtrack metadata, confirmed YouTube collection, and the local Wrapped app checkout. It writes the published workbooks and app CSV in this repository. These workbook exports omit signed media links, agreements and private contact fields. The separate CS-TM directory contains the original merged chat files.

```sh
python3 tools/build_wrapped.py /path/to/Opraah /path/to/Downloads
python3 tools/build_graph_and_post_metrics.py --workspace /path/to/Opraah
```

The [Wrapped application](https://github.com/Opraah/internal-fe/tree/main/apps/op-wrapped-2026) maintains its own release process.
