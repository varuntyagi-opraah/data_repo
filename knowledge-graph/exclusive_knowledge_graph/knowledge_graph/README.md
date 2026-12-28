# Opraah Exclusive Creator Knowledge Graph

Generated 2026-11-30. Internal use: contains roster-derived team and city data.

## How an LLM should use this
1. Question about one creator: open `../creators_final/INDEX.md`, then that creator's file.
2. Question across creators: use `brands.md`, `categories.md`, `cities.md`, `teams.md`, `collaborations.md` or `safety.md`.
3. Graph tools: load `graph.json` (nodes + edges), `nodes.csv` / `edges.csv`, or `graph.graphml` (Gephi, Neo4j import).
4. Answer only from these files. State the confidence. If something is absent, say it is unknown.

## Node types

| type | count |
|---|---|
| Content | 14673 |
| Brand | 671 |
| Hashtag | 521 |
| Tag | 344 |
| ExternalAccount | 233 |
| Creator | 221 |
| YouTubeChannel2026 | 148 |
| Achievement | 135 |
| InstagramReels2026 | 130 |
| PressDeal | 79 |
| FamilyFact | 48 |
| City | 47 |
| Category | 39 |
| YouTubeTopic | 28 |
| Controversy | 14 |
| Manager | 6 |
| Team | 5 |
| StateOrRegion | 5 |
| SafetyIssue | 5 |

## Relations

| relation | count |
|---|---|
| POSTED | 14875 |
| USES_HASHTAG | 1035 |
| LIKELY_PROMOTES | 904 |
| LIKELY_PROMOTION | 702 |
| HAS_TAG | 550 |
| IN_CATEGORY | 451 |
| YOUTUBE_TOPIC | 437 |
| PROMOTES | 370 |
| DISCLOSED_PROMOTION | 310 |
| ON_TEAM | 221 |
| COLLABORATED_WITH | 202 |
| BASED_IN | 189 |
| HAS_YOUTUBE_2026_VIEWS | 149 |
| ACHIEVED | 135 |
| HAS_INSTAGRAM_2026_REEL_VIEWS | 131 |
| MANAGED_BY | 101 |
| PRESS_REPORTED_DEAL | 79 |
| TAGGED_OR_MENTIONED | 77 |
| MENTIONED_IN_VIDEO_TITLE | 59 |
| FAMILY | 48 |
| POSTED_PAID_PARTNERSHIP_REEL | 35 |
| HAS_SAFETY_KEYWORD | 25 |
| INVOLVED_IN | 14 |
| FROM_STATE_OR_REGION | 7 |
| CO_POSTED_WITH_BRAND | 3 |

Every edge has: confidence, basis, count of evidence posts, first and latest date, evidence URLs.

## Confidence
- Verified: the creator's own post or live profile.
- Likely: roster, content review, rule-based or earlier research audit.
- Unverified: keyword match not yet reviewed.

## Limits
- Roster rows 131 and 210 are one creator node. Rows 164 and 216 share an Instagram URL; the team must confirm.
- Videos were not watched; spoken sponsorships are missed.
- Audience demographics are unknown.
- A missing edge means not found in the content checked, not that it never happened.
- Earlier research audit rows were carried over and not re-verified.
