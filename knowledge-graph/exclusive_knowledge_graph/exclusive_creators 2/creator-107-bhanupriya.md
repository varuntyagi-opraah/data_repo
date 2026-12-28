---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 107
# File format: Markdown + YAML frontmatter + Triples + JSON. Designed for RAG / chatbot ingestion.
# Rule: UNKNOWN = searched, not found, or found candidate REJECTED as different person. Never invented.
# Date checked: 2026-11-28
# Roster baseline: provided in task prompt (no roster date stated in prompt; treat as task input, not independently dated)
# Creator ID: creator_107_bhanupriya
id: creator_107_bhanupriya
type: creator
name: Bhanupriya
stage_names: UNKNOWN
handles:
  instagram: "@ieanegi [ROSTER-ONLY - LIVE VERIFICATION FAILED, see Section 7]"
  youtube: UNKNOWN
  twitter_x: UNKNOWN
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: Gaming
  location_roster: Solan
  instagram_followers_roster: 2630
  youtube_subscribers_roster: UNKNOWN
  management: UNKNOWN
  dedup_status: UNKNOWN
  dedup_checked: 2026-11-28
current_metrics_checked_2026_11_28:
  instagram_followers: UNKNOWN
  instagram_bio: UNKNOWN
  youtube_subscribers_range: UNKNOWN
  youtube_total_views_range: UNKNOWN
  youtube_videos: UNKNOWN
  youtube_category: UNKNOWN
confidence_policy: "Verified = roster or own post/profile or tracker with date. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected. Live IG verification FAILED for this creator, so roster IG facts are Roster-Verified only, NOT live-verified."
---

# Creator 107 - Bhanupriya - Knowledge Graph

> **CRITICAL READ-FIRST:** This is an EMPTY-AUDIT dossier, not a normal creator dossier. Instagram `fetch_posts` returned **0 posts** for `@ieanegi` (2024-01-01 onwards, limit 50), `fetch_profiles` returned **Instagram user not found** for `ieanegi`, web search found **0** results for `ieanegi`, and `content_search` found **0** posts by `ieanegi`. Do NOT pitch, quote follower counts, describe content, or claim brand history for this creator from this file alone. Re-verify the handle with the roster owner / creator directly before any outreach. Do NOT substitute any other person named Bhanupriya.

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_107_bhanupriya | Verified | task roster input | 2026-11-28 |
| real_name | Bhanupriya | Verified | task roster input | 2026-11-28 |
| stage_name | UNKNOWN | Unknown | No verified profile / post found | 2026-11-28 |
| instagram_handle_roster | @ieanegi | Verified | task roster input: https://www.instagram.com/ieanegi | 2026-11-28 |
| instagram_handle_live_verified | UNKNOWN | Unknown | fetch_profiles: Instagram user not found for ieanegi; fetch_posts: 0 posts | 2026-11-28 |
| youtube_handle | UNKNOWN | Unknown | Roster YT blank (); web search found no YT channel for ieanegi / Bhanupriya Solan gaming | 2026-11-28 |
| twitter_handle | UNKNOWN | Unknown | No public source found | 2026-11-28 |
| type | Exclusive | Verified | task roster input | 2026-11-28 |
| team | Gaming | Verified | task roster input | 2026-11-28 |
| current_city | Solan | Verified | task roster input: Loc roster Solan - city-level only, no address / neighbourhood collected | 2026-11-28 |
| hometown | UNKNOWN | Unknown | Hometown != roster location. No hometown stated in any verified source | 2026-11-28 |
| age_note | UNKNOWN | Unknown | No DOB / age publicly stated in any verified source | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | No DOB publicly stated in any verified source | 2026-11-28 |
| minor_status | UNKNOWN | Unknown | No age / age band publicly stated. Do NOT assume adult or minor | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator in any verified source. Do not assume | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| languages | UNKNOWN | Unknown | No verified content found to assess language | 2026-11-28 |
| primary_category | Gaming | Verified | Roster Team Gaming only - no content verified to confirm sub-category | 2026-11-28 |
| secondary_categories | UNKNOWN | Unknown | No verified content found | 2026-11-28 |
| manager | UNKNOWN | Unknown | No verified bio / profile found | 2026-11-28 |
| public_biz_email | UNKNOWN | Unknown | No verified bio / profile found | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier; no phone / vendor code / API key in this file | 2026-11-28 |
| instagram_followers_roster | 2630 | Verified | task roster input (2630) - roster figure only, NOT live-verified | 2026-11-28 |
| instagram_followers_live | UNKNOWN | Unknown | Profile not found on live check | 2026-11-28 |
| youtube_subscribers | UNKNOWN | Unknown | Roster YT blank; no channel found | 2026-11-28 |
| brand_safety | UNKNOWN - CANNOT ASSESS | Unknown | No verified posts found; no controversy found FOR THIS CREATOR (other Bhanupriyas are different people) | 2026-11-28 |

## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:bhanupriya_107
type: Creator
name: Bhanupriya
aliases: UNKNOWN
handles:
  instagram_roster: ieanegi
  instagram_live_verified: UNKNOWN
  youtube: UNKNOWN
team: Gaming
roster_type: Exclusive
roster_location_city: Solan
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle_roster: ieanegi
  followers_roster: 2630
  followers_live: UNKNOWN
  profile_status_2026_11_28: NOT_FOUND via fetch_profiles
  posts_fetched_2024_01_01_onwards: 0
- entity_id: platform:youtube
  type: Platform
  handle: UNKNOWN
  subscribers: UNKNOWN
  channel_found: false
```

### 2.3 Manager / Agency Entity
```yaml
entity_id: org:UNKNOWN
type: Manager
name: UNKNOWN
relationship: UNKNOWN
source: No verified bio / profile found
confidence: Unknown
```

### 2.4 City Entity
```yaml
entity_id: place:solan
type: City
name: Solan
confidence: Verified
evidence: [task roster input Loc roster Solan]
exact_address: UNKNOWN_NEVER_COLLECT
```

### 2.5 Game / IP Entities (Organic, NOT Paid)
```yaml
- entity_id: game:UNKNOWN
  type: GameIP
  relationship_to_creator: UNKNOWN - no verified content found, do not list any game as this creator's content
```

### 2.6 Product Entities
```yaml
- entity_id: product:UNKNOWN
  type: Product
  mention_type: UNKNOWN - no verified content found, no product may be pitched as past work
  paid: UNKNOWN
```

### 2.7 Creator-Collaborator Entities
```yaml
- entity_id: creator:UNKNOWN
  type: Creator
  collab_evidence: UNKNOWN - no verified posts / collabs found
  platform: UNKNOWN
```

## 3. Triples - Knowledge Graph (Subject | Predicate | Object | Confidence | Source | Date)

```text
creator:bhanupriya_107 | HAS_NAME | Bhanupriya | Verified | Task roster input | 2026-11-28
creator:bhanupriya_107 | HAS_INSTAGRAM_ROSTER | @ieanegi | Verified | Task roster input https://www.instagram.com/ieanegi | 2026-11-28
creator:bhanupriya_107 | HAS_INSTAGRAM_LIVE_VERIFIED | UNKNOWN | Unknown | fetch_profiles: Instagram user not found; fetch_posts: 0 posts | 2026-11-28
creator:bhanupriya_107 | HAS_YOUTUBE | UNKNOWN | Unknown | Roster YT blank (); web search found no channel | 2026-11-28
creator:bhanupriya_107 | BELONGS_TO_TEAM | Gaming | Verified | Task roster input | 2026-11-28
creator:bhanupriya_107 | HAS_ROSTER_TYPE | Exclusive | Verified | Task roster input | 2026-11-28
creator:bhanupriya_107 | HAS_ROSTER_LOCATION_CITY | Solan | Verified | Task roster input | 2026-11-28
creator:bhanupriya_107 | HAS_ROSTER_INSTAGRAM_FOLLOWERS | 2630 | Verified | Task roster input (2630) - roster only, not live-verified | 2026-11-28
creator:bhanupriya_107 | CREATES_CATEGORY | Gaming | Verified | Roster Team Gaming only | 2026-11-28
creator:bhanupriya_107 | HAS_PAID_BRAND_DEAL | UNKNOWN - NONE FOUND IN SEARCH, NOT PROOF OF ZERO | Unknown | 0 verified posts audited; web search 0 hits for ieanegi #ad / sponsored | 2026-11-28
creator:bhanupriya_107 | HAS_ORGANIC_MENTION | UNKNOWN | Unknown | No verified content found | 2026-11-28
creator:bhanupriya_107 | HAS_BRAND_SAFETY_FLAG | UNKNOWN - CANNOT ASSESS | Unknown | No verified posts found | 2026-11-28
creator:bhanupriya_107 | IDEAL_FOR_CATEGORY | Gaming - SUGGESTION ONLY, NOT A FACT | Suggestion_NOT_Fact | Pitch suggestion only, based on roster Team Gaming alone | 2026-11-28
creator:bhanupriya_107 | COMPETES_WITH_BRAND | UNKNOWN | Unknown | No paid deals verified, cannot infer conflict | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_107_bhanupriya",
  "name": "Bhanupriya",
  "stage_names": [],
  "handles": {"instagram_roster": "ieanegi", "instagram_live_verified": "UNKNOWN", "youtube": "UNKNOWN", "twitter": "UNKNOWN"},
  "team": "Gaming",
  "roster_type": "Exclusive",
  "city": {"value": "Solan", "confidence": "Verified", "source": "task roster input"},
  "categories": ["Gaming"],
  "tags": ["Gaming", "Exclusive", "Solan", "Team Gaming", "Roster-Only", "Unverified Handle"],
  "manager": "UNKNOWN",
  "public_biz_email": "UNKNOWN",
  "instagram_followers_roster": 2630,
  "instagram_followers_live": "UNKNOWN",
  "paid_brand_deals_last_30_ig": 0,
  "paid_brand_deals_last_30_ig_note": "0 posts audited, NOT 30 posts audited - fetch returned 0 posts",
  "paid_brand_deals_last_30_yt": "UNKNOWN",
  "creator_collabs": [],
  "organic_mentions_not_paid": [],
  "brand_safety": "UNKNOWN - CANNOT ASSESS",
  "unknown_fields": ["exact_dob", "age_band", "gender_pronouns", "hometown", "education", "height", "relationship", "languages", "manager", "public_biz_email", "youtube_handle", "live_instagram_followers", "content_format", "audience_demographics", "rates", "creator_collabs", "paid_brand_history"]
}
```

## 4. Brand History - A / B / C Audit

**Counts:** Fetched IG = 0, Own-authored = 0, Other-authored = 0, Paid A = 0, Likely B = 0, C = 0, Total checked = 0, Match = YES (0 = 0 + 0 + 0).
**Confidence:** UNKNOWN for brand history - an empty fetch is NOT proof of zero brand deals. It proves no posts were retrievable for this handle in this window / via this tool. Manual check in Instagram app + direct creator confirmation required before any claim.

### 4A. Layer A - Verified Paid - Last 30 Instagram
**Method:** fetch_posts authors=[@ieanegi], platform INSTAGRAM, limit 50, since 2024-01-01; plus web search for ieanegi + #ad / paid partnership / sponsored.
**Result:** 0 Verified Paid posts found - because 0 posts were returned at all. No #ad / paid partnership / sponsored / use code evidence found for ieanegi in any search.
**Confidence:** Unknown / Empty audit, NOT Verified zero.

### 4B. Layer B - Likely Paid - Last 30 Instagram
**Result:** 0 Likely Paid posts - 0 posts returned, so no full-demo-no-disclosure post could be assessed.

### 4C. Layer C - Not Sponsored - Last 30 Instagram
**Result:** 0 Not Sponsored posts - 0 posts returned.

**Last 30 Instagram - DATE | URL | BRAND | TYPE:**
- NONE - 0 posts returned. Table intentionally empty. Do NOT fill with posts from any other Bhanupriya.
-  |  |  |  |
**Note on counts:** First 30 = 0 rows because fetch returned 0. A=0, B=0, C=0, Total=0, Match=YES. This is different from Creator 1/2 where 30 rows existed. Do NOT report this as "30 posts checked, 0 paid" - report as "0 posts retrievable, paid history UNKNOWN".

### 4D. Layer A - Paid Brand Collabs - YouTube - UNKNOWN
**Method:** Web search for ieanegi YouTube, ieanegi + #ad / sponsored / paid partnership, Bhanupriya Solan gaming.
**Result:** No YouTube channel found. 0 YouTube descriptions checked because no channel was identified. YT #ad = UNKNOWN, Historical Paid (outside Last 30) = UNKNOWN.
**Confidence:** Unknown, NOT full Last 30, NOT zero.

### 4E. Layer B - Creator Collabs
| Collab creator | Platform | Evidence | Date / Window | Type |
|---|---|---|---|---|
| NONE VERIFIED | - | No verified posts found | - | UNKNOWN |

**Total distinct creator collabs found:** 0 verified.

### 4F. Layer C - Organic Mentions - NOT Paid
| Mention | Where | Why NOT paid |
|---|---|---|
| NONE VERIFIED | No verified content found | Do NOT list any game / product as this creator's organic mention |

**Brand history summary for pitching:** Past PAID brand work = UNKNOWN / NONE FOUND IN RETRIEVABLE DATA. That means NO competitor conflict found, and also NO proof of prior brand work. Do NOT invent a past brand to make dossier look complete. Do NOT pitch as "fresh for first deal" as a fact - that is only true if creator confirms it directly.

## 5. Content DNA - For Chatbot Retrieval

- YouTube: UNKNOWN - no channel found.
- Instagram: UNKNOWN - no posts retrievable for @ieanegi; profile not found on live check.
- Signature formats: UNKNOWN.
- Top content / views: UNKNOWN.
- Live / streams: UNKNOWN.
- **Do NOT use content DNA from any other Bhanupriya (actress Bhanupriya, @beyourowndiva, @prieagaming / Bhanupriya Negi, @bhanu_priya0708, @arundhati_bhanu_priya, @priya_singh5580, etc.) - all REJECTED as different people, see Section 7.**

## 6. Brand Safety - Structured

```yaml
brand_safety: UNKNOWN - CANNOT ASSESS
flags: []
controversies_found: NONE FOR THIS CREATOR - searches returned only unrelated Bhanupriyas, which are NOT evidence about this creator
apologies_found: NONE FOR THIS CREATOR
risk_notes:
  - id: risk_001
    issue: Live handle verification FAILED - profile not found, 0 posts. High risk of wrong-person outreach, renamed / deleted / typo'd handle, or roster error.
    impact: Do NOT outreach / pitch until handle is re-confirmed with roster owner / creator directly
  - id: risk_002
    issue: Common name Bhanupriya - many unrelated creators / actresses share the name
    impact: Any web / social match on name alone is likely a false positive. Match ONLY on exact handle @ieanegi + Solan + Gaming, with creator confirmation
  - id: risk_003
    issue: No content auditable
    impact: Cannot assess tone, language, profanity, sexual / violent / political content, gambling, alcohol, or audience suitability
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Live IG handle / profile | UNKNOWN / NOT FOUND | fetch_profiles username ieanegi, platform instagram; fetch_posts @ieanegi INSTAGRAM limit 50 since 2024-01-01; browser search "ieanegi Instagram", '"ieanegi" Instagram', '"ieanegi" Bhanupriya Solan' | fetch_profiles: Instagram user not found. fetch_posts: 0 posts. Web: 0 results for ieanegi. Roster URL may be typo'd, renamed, deleted, or private / unavailable to tool - cannot distinguish. |
| IG followers (live) / bio | UNKNOWN | Same as above | Profile not found, so no live bio / follower count. Roster 2630 is roster-only, not live-verified. |
| YouTube channel | UNKNOWN | Browser search ieanegi YouTube Bhanupriya; ieanegi + #ad / sponsored; Bhanupriya Solan gaming | Roster YT blank (). No channel found. YouTube results were only unrelated Bhanupriya actress / music videos. REJECTED - not this creator. |
| DOB / age / age band / minor status | UNKNOWN | Posts + search - no verified profile / post | No DOB / age publicly stated by THIS creator. Do NOT infer age from name, location, or other Bhanupriyas. Minor status UNKNOWN - treat with extra caution, do NOT assume. |
| Gender / pronouns | UNKNOWN | Bio + posts - none found | Not publicly stated by creator. Do not assume. |
| Hometown / education / height / relationship | UNKNOWN | Web + roster + content - none found | No verified source. Other Bhanupriya pages are different people. REJECTED. |
| Languages / content / formats | UNKNOWN | fetch_posts + content_search + web | No verified content found. |
| Manager / biz email / rates | UNKNOWN | Bio - none found | No verified profile. |
| Audience demographics | UNKNOWN | No content / trackers | No subs/views split, no comment read for this creator. |
| Awards / TV / Film | UNKNOWN | Web search | No award / TV / film found FOR THIS CREATOR. Actress Bhanupriya filmography REJECTED - different person. Absence != proof of zero. |
| Attached images in task prompt (4 images) | NOT USED / NOT ATTRIBUTED | Prompt contained 4 images of a person, with no caption / URL / handle linking them to @ieanegi / Bhanupriya / Solan / Gaming | Do NOT use images to infer identity, age, gender, location, or content. No source linking them to this creator. If they are meant as creator photos, re-supply with a verifiable source link. |
| REJECTED - @beyourowndiva / Bhanupriya 258K | REJECTED | Browser search ieanegi Instagram Bhanupriya | Different handle, different follower count (258K vs roster 2630), no link to ieanegi / Solan / Gaming. |
| REJECTED - @prieagaming / Bhanupriya Negi 15,410 | REJECTED | Browser search Bhanupriya Solan gaming | Different handle prieagaming, 15,410 followers, no link to ieanegi. Gaming in name alone is NOT identity proof. |
| REJECTED - Actress Bhanupriya (Swarnakamalam etc.) | REJECTED | content_search + web search | Veteran film actress, decades-old filmography, different person. content_search results about her are NOT this creator's content. |
| REJECTED - @bhanu_priya0708, @arundhati_bhanu_priya, @priya_singh5580, @bhanu___priya, @bhanupriya_ss_, @vastraniii etc. | REJECTED | content_search (10 results, 29 total in index) | All different handles / people. 0 content_search results were by @ieanegi. None linked to Solan / Gaming / ieanegi. |
| Instagram full captions | NOT AVAILABLE | fetch_posts returned 0 | No captions to check. Manual Instagram-app check needed. |
| YouTube Last 30 paid audit | UNKNOWN / NOT DONE | Web search only, no channel found | Full 30 descriptions not scraped - no channel identified. Needs manual check after channel is confirmed. |

**Rule:** If a fact is UNKNOWN, list what search was done and what false candidate was rejected. UNKNOWN without search log is not allowed.

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Bhanupriya worked with any brand before? A: UNKNOWN - 0 posts were retrievable for @ieanegi, and no #ad / sponsored evidence was found for ieanegi in web search. That is NOT proof of zero deals. Ask creator directly.
- Q: Who has she collabed with? A: UNKNOWN - 0 verified collabs found.
- Q: What is her best content for a gaming brand? A: UNKNOWN - no verified Gaming content found for @ieanegi. Roster says Team Gaming only.
- Q: Is she safe for a family brand? A: UNKNOWN - CANNOT ASSESS. No content auditable. Do NOT pitch for family / sensitive categories until content is verified.
- Q: Where is she based? A: Solan - Verified from roster only (city-level). No live profile to confirm.
- Q: How to contact? A: UNKNOWN - no verified public biz email / manager found. Use roster-internal contact only (internal, NOT in this file). Do NOT use contact details of any other Bhanupriya.
- Q: What is her Instagram? A: Roster lists @ieanegi (https://www.instagram.com/ieanegi, roster followers 2630), but live check on 2026-11-28 returned profile not found / 0 posts. Re-confirm handle before outreach.
- Q: What is her YouTube? A: UNKNOWN - roster YT blank, no channel found.
- Q: Is she the actress Bhanupriya / @beyourowndiva / @prieagaming? A: NO - those are REJECTED different people. Do NOT merge them.

## 9. Audit + Counts

- Instagram fetch: Fetched = 0, Own = 0, Other = 0, Paid A = 0, Paid B = 0, C = 0, Total checked = 0, Match = YES.
- First 30 IG: A = 0, B = 0, C = 0, Total = 0, Match = YES. **NOT 30 posts checked.**
- YouTube paid sample: Checked = 0 descriptions, Paid = UNKNOWN, Confidence = Unknown - no channel found.
- Creator collabs distinct: 0 verified.
- Organic mentions distinct: 0 verified.
- COUNT_MISMATCH_FLAG: NONE - counts are internally consistent (0 = 0 + 0 + 0). FLAG for completeness: audit is EMPTY, not a 30-post audit.
- Changed counts: NONE - single run, no overwrite.
- Missing / UNKNOWN list: See Section 7.
- MISSING_URL_TO_VERIFY: Live Instagram profile for @ieanegi, YouTube channel (if any), direct creator confirmation of handle / name / Solan / Gaming.

## 10. Sources

- Roster baseline - task prompt input: Creator 107 | Bhanupriya | Team Gaming | Loc roster Solan | IG https://www.instagram.com/ieanegi (2630) | YT ().
- Instagram fetch_profiles 2026-11-28 - username ieanegi: Instagram user not found.
- Instagram fetch_posts 2026-11-28 - authors [@ieanegi], INSTAGRAM, limit 50, since 2024-01-01: returned 0 posts.
- content_search 2026-11-28 - semantic queries ieanegi / Bhanupriya ieanegi gaming Solan: 10 results shown, 29 total in index, 0 by @ieanegi, all other Bhanupriyas rejected.
- Browser search 2026-11-28 - 7 searches: ieanegi Instagram Bhanupriya; Bhanupriya Solan gaming Instagram; ieanegi YouTube Bhanupriya; "ieanegi" Instagram; "ieanegi" Bhanupriya Solan; Bhanupriya Team Gaming creator Solan; ieanegi ad sponsored paid partnership - 0 relevant results for ieanegi / this creator.
- No vendor code / phone / API key in this file. No exact address collected.

---
# END OF FILE - This file is the single source of truth for Creator 107 for chatbot ingestion.
# Next creator: Do NOT copy this file. Create new file with same structure. Do NOT merge other Bhanupriyas into this creator.
