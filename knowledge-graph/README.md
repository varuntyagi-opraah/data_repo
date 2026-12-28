# Creator and brand knowledge graph

This directory connects brands with creators through dated Instagram and YouTube posts. Start with a brand, then follow an evidence link to see the post behind the relationship.

| File | Records | Use |
| --- | ---: | --- |
| [Brands](brands.csv) | 3,203 | Brand name, sector and number of disclosed creator/post references in this snapshot |
| [Disclosed brand posts](disclosed-brand-posts.csv) | 1,351 | One distinct brand, credited creator, post date and public post URL per row |
| [Creator profiles](creator-profiles.csv) | 1,434 | Public-facing names, available Instagram handles and content categories |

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
