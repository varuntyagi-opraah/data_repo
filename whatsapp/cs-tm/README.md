# CS-TM WhatsApp dataset

This folder mirrors the six files in the local `whatsapp/llm/dataset/` directory. The merged iOS and Android history contains 17,619 entries through December 21, 2026. Group metadata starts in April 2022 and conversation messages start in August 2023.

| File | Use |
| --- | --- |
| [messages.jsonl](messages.jsonl) | Merged chronological messages with stable IDs and source references |
| [passages.jsonl](passages.jsonl) | Search passages and indexed attachment text |
| [attachments.jsonl](attachments.jsonl) | Attachment references and extraction status |
| [android_source_map.jsonl](android_source_map.jsonl) | Links from the Android export to canonical message IDs |
| [manifest.json](manifest.json) | Source fingerprints, date bounds and merge counts |
| [search.sqlite](search.sqlite) | SQLite database with the full-text search index |

Download the raw file when GitHub cannot render the preview. The attachment index refers to the original device exports, which are stored separately from this dataset.
