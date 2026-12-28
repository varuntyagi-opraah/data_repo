# Creator and brand knowledge graph

This directory connects brands with creators through dated Instagram and YouTube posts. Start with a brand, then follow an evidence link to see the post behind the relationship.

| File | Records | Use |
| --- | ---: | --- |
| [Brands](brands.csv) | 3,203 | Brand name, sector and number of disclosed creator/post references in this snapshot |
| [Disclosed brand posts](disclosed-brand-posts.csv) | 1,351 | One distinct brand, credited creator, post date and public post URL per row |
| [Creator profiles](creator-profiles.csv) | 1,434 | Public-facing names, available Instagram handles and content categories |

## Sectors in the graph

The 3,203 brands account for 1,351 disclosed creator/post references. The source did not assign a sector to 2,031 brands. The table is ordered by the number of references.

| Sector | Brands | Disclosed references |
| --- | ---: | ---: |
| Unclassified | 2,031 | 263 |
| Skincare | 94 | 166 |
| Personal care & hygiene | 33 | 116 |
| Smartphones | 19 | 105 |
| Haircare | 42 | 71 |
| Makeup & cosmetics | 84 | 69 |
| Food & beverage | 159 | 66 |
| E-commerce & quick commerce | 22 | 60 |
| Fashion & apparel | 101 | 53 |
| AI & software | 79 | 52 |

<details>
<summary>Show the remaining 24 sectors</summary>

| Sector | Brands | Disclosed references |
| --- | ---: | ---: |
| Health & supplements | 44 | 47 |
| Gaming | 43 | 34 |
| Fintech & insurance | 31 | 31 |
| Laptops & PC | 10 | 29 |
| Travel & mobility | 140 | 27 |
| Home appliances | 18 | 25 |
| Home & furnishing | 26 | 17 |
| Education | 33 | 16 |
| Media & OTT | 15 | 16 |
| Jewellery & watches | 78 | 14 |
| Home & cleaning | 7 | 12 |
| Fragrance | 6 | 11 |
| Telecom | 7 | 8 |
| Eyewear | 1 | 8 |
| Kids & baby | 2 | 7 |
| Audio & wearables | 8 | 6 |
| Beauty services | 1 | 6 |
| Events & services | 43 | 4 |
| Dating apps | 5 | 4 |
| Footwear & bags | 9 | 3 |
| Fitness apps | 3 | 3 |
| Energy | 3 | 2 |
| Alcohol | 5 | 0 |
| Lifestyle | 1 | 0 |

</details>

## Examples from the graph

| Brand | Sector | Disclosed references | Example |
| --- | --- | ---: | --- |
| Samsung | Smartphones | 75 | [Abhilasha, October 28, 2026](https://www.instagram.com/reel/DfCGu-OqCHH/) |
| Nykaa | E-commerce & quick commerce | 10 | [Bristi, November 3, 2026](https://www.instagram.com/p/DfSTdB8t-9-/) |

## Reading and updating the files

The source is the December 11, 2026 snapshot of the cross-tier creator and brand master tables. The evidence file includes the source's grade A records with a dated public post link. It covers 684 brands and post dates from August 12, 2019 through December 1, 2026. A brand with zero disclosed references can still appear in the directory. A zero describes the evidence captured here.

Join brands to evidence on the exact brand label. The count measures distinct creator/post references, so one collaboration post can give credit to several creators. A public disclosure identifies a post and its credited relationship. Contract terms and agency involvement require separate evidence.

Creator profiles include entries with a public Instagram handle or a source-linked disclosed post. Several people can share a display name or handle. Use the platform profile and linked post to check an identity before combining records. Sector labels follow the source taxonomy, with XYXX (xyxxcrew) classified as Lifestyle per the team's December 28 correction.

For a refresh, project the same columns from the current creator and brand masters, preserve the original post dates, update the counts above, and check that every evidence row resolves to a brand.


## Source files

The folder names below mirror the local `knowledge_graphs/` directory. The top-level CSVs above are curated extracts. Open the original folders below for full dossiers, source records, and evidence.

| Collection | Browse |
| --- | --- |
| Non-exclusive | [Source profiles](nonexclusive_knowledge_graph/source/) · [Final dossiers](nonexclusive_knowledge_graph/creators_final/) · [Graph](nonexclusive_knowledge_graph/knowledge_graph/) |
| Exclusive | [Sources and enrichment stages](exclusive_knowledge_graph/) · [Final dossiers](exclusive_knowledge_graph/creators_final/) · [Graph](exclusive_knowledge_graph/knowledge_graph/) |
| Super-exclusive | [Source profiles](superexclusive_knowledge_graph/source/) · [Dossiers](superexclusive_knowledge_graph/creators/) · [Graph](superexclusive_knowledge_graph/knowledge_graph/) |
| Cross-tier knowledge base | [Creator and brand masters, indexes and reference documentation](opraah_knowledge_base/) |
| Supporting research | [Creator research](creator_research/) · [Older file versions](archive-history/) · [Archive member index](archive-members.csv) |

To find a file cited under an earlier exclusive-roster batch name, look up its old path in the [superseded file index](superseded-files.csv). Each entry gives the retained path, the content check used, and both file checksums. Paths in the index are relative to this folder.

For creator NX-001, compare the [Mister Tikku source profile](nonexclusive_knowledge_graph/source/nonexclusive-nx-001-mistertikku.md) with the [Gurpreet Singh Tikku final dossier](nonexclusive_knowledge_graph/creators_final/creator-nx-001-gurpreet-singh-tikku.md).

Archived members appear in the index with their original names, repository paths and SHA-256 checksums. Identical archived files share a repository path. One scraped video description has a credential-like string redacted in the published copy. Runtime environments, caches, execution logs, and lock files are excluded.
