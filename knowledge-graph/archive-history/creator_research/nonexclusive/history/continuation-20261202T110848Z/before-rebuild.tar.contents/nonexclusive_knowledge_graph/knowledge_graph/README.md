# Opraah Non-Exclusive / Agency Creator Knowledge Graph

Generated 2026-12-02. Internal use: contains roster-derived team and city data.

## How an LLM should use this
1. Question about one creator: open `../creators_final/INDEX.md`, then that creator's file.
2. Question across creators: use `brands.md`, `categories.md`, `cities.md`, `teams.md`, `collaborations.md` or `safety.md`.
3. Graph tools: load `graph.json` (nodes + edges), `nodes.csv` / `edges.csv`, or `graph.graphml` (Gephi, Neo4j import).
4. Answer only from these files. State the confidence. If something is absent, say it is unknown.

## Node types

| type | count |
|---|---|
| Content | 68136 |
| Brand | 3135 |
| Hashtag | 2134 |
| Tag | 1752 |
| Creator | 1715 |
| ExternalAccount | 1351 |
| City | 93 |
| Achievement | 93 |
| Manager | 66 |
| PressDeal | 38 |
| FamilyFact | 32 |
| Controversy | 32 |
| YouTubeTopic | 28 |
| Category | 24 |
| StateOrRegion | 22 |
| Team | 9 |
| SafetyIssue | 4 |

## Relations

| relation | count |
|---|---|
| POSTED | 69015 |
| USES_HASHTAG | 5747 |
| LIKELY_PROMOTES | 4695 |
| HAS_TAG | 4168 |
| LIKELY_PROMOTION | 3993 |
| IN_CATEGORY | 3412 |
| COLLABORATED_WITH | 1751 |
| BASED_IN | 1154 |
| PROMOTES | 1076 |
| DISCLOSED_PROMOTION | 994 |
| YOUTUBE_TOPIC | 766 |
| TAGGED_OR_MENTIONED | 370 |
| FROM_STATE_OR_REGION | 243 |
| ON_TEAM | 238 |
| MANAGED_BY | 136 |
| ACHIEVED | 93 |
| MENTIONED_IN_VIDEO_TITLE | 91 |
| HAS_SAFETY_KEYWORD | 58 |
| PRESS_REPORTED_DEAL | 38 |
| FAMILY | 32 |
| INVOLVED_IN | 32 |
| CO_POSTED_WITH_BRAND | 24 |

Every edge has: confidence, basis, count of evidence posts, first and latest date, evidence URLs.

## Confidence
- Verified: the creator's own post or live profile.
- Likely: roster, content review, rule-based or earlier research audit.
- Unverified: keyword match not yet reviewed.

## Limits
- Covers only the 1715 creators whose batch files have been received.
- Categories come from keyword rules and new Instagram captions are not hand-reviewed.
- Videos were not watched; spoken sponsorships are missed.
- Audience demographics are unknown.
- A missing edge means not found in the content checked, not that it never happened.
- Earlier research audit rows were carried over and not re-verified.
