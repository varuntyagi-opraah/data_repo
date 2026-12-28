# Opraah data directory

This repository documents how the team organizes its data. The workbooks, creator records, and chat archive are held separately in the internal collection.

| Area | What belongs there in the internal collection |
| --- | --- |
| [Wrapped 2026](wrapped/2026/) | The master workbook for the year. Each supplemental cohort has its own folder for its reviewed workbook, review notes, and platform evidence. |
| [Knowledge graph](knowledge-graph/) | Cross-tier creator and brand indexes. Each roster tier has folders for dossiers, graph nodes and edges, and supporting web evidence. |
| [WhatsApp](whatsapp/) | One folder per group for the merged transcript, source references, attachment index, and export manifest. |
| [Tools](tools/) | Validation utilities for checking updates to the internal collection. |

## Updating the collection

1. Use the existing path for a correction or refresh. Add a new year under `wrapped/`, a new cohort within its year, or a new group under `whatsapp/` when the scope changes.
2. Keep one canonical copy of each dataset. Compare checksums for identical downloads. When two versions differ, use the review notes to identify the authoritative version and record its source and observation date.
3. Update related files together. Check that graph edges resolve to nodes, index rows point to the right dossiers, and chat references resolve to message IDs.
4. Commit the data in the internal collection. Update this public guide when the directory structure changes.
