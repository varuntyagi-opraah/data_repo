---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 188
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_188_ritika_rawat
id: creator_188_ritika_rawat
type: creator
name: Ritika Rawat
stage_names: ["Ritika Rawat"]
handles:
  instagram: "@ritikarawat_0020"
  youtube: "UNKNOWN"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: OpenAI
  location_roster: Delhi / Haldwani
  instagram_followers_roster_2026_11_16: 49436
  youtube_subscribers_roster_2026_11_16: UNKNOWN
  management: Independent
current_metrics_checked_2026_11_28:
  instagram_followers: 50000
  instagram_bio: "Living in the moment | Malkin of @thriftbae101 | @opraahfx | ritikarawat1220@gmail.com"
confidence_policy: "Verified = roster or own post/profile. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 188 - Ritika Rawat - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_188_ritika_rawat | Verified | roster | 2026-11-16 |
| real_name | Ritika Rawat | Verified | roster | 2026-11-16 |
| stage_name | Ritika Rawat | Likely | Instagram profile / bio | 2026-11-28 |
| instagram_handle | @ritikarawat_0020 | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | UNKNOWN | Unknown | No YouTube in roster | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | OpenAI | Verified | roster | 2026-11-16 |
| current_city | Delhi / Haldwani | Likely | Bio + roster (city-level only) | 2026-11-28 |
| hometown | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| languages | UNKNOWN | Unknown | Not verified from checked sample alone | 2026-11-28 |
| primary_category | Lifestyle | Likely | Verified content + roster category | 2026-11-28 |
| secondary_categories | Fashion, Beauty, Thrift | Likely | Verified content | 2026-11-28 |
| manager | @opraahfx / @opraah.in where stated in bio, else UNKNOWN | Likely | Bio where present | 2026-11-28 |
| public_biz_email | ritikarawat1220@gmail.com | Verified | Public Instagram bio | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | Caution - PARTIAL (low) | Likely | See Section 6 - PARTIAL sample only | 2026-11-28 |
| roster_category | Beauty, Fashion, Lifestyle | Verified | roster | 2026-11-16 |
| roster_location | Delhi / Haldwani | Verified | roster | 2026-11-16 |
## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:ritika_rawat
type: Creator
name: Ritika Rawat
aliases: [Ritika Rawat]
handles:
  instagram: ritikarawat_0020
  youtube: UNKNOWN
team: OpenAI
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: ritikarawat_0020
  followers_2026_11_16: 49436
  followers_2026_11_28: 50000
- entity_id: platform:youtube
  type: Platform
  handle: UNKNOWN
  subscribers_2026_11_16: UNKNOWN
  subscribers_2026_11_28: UNKNOWN - not rechecked via public tracker in this batch
```

### 2.3 Manager / Agency Entity
```yaml
entity_id: org:opraah
type: Manager
name: Opraah
relationship: MANAGES creator where bio states Managed by @opraahfx / @opraah.in
source: Instagram bio where present
confidence: Likely
```

### 2.4 City Entity
```yaml
entity_id: place:ritika_rawat_city
type: City
name: Delhi / Haldwani
confidence: Likely
exact_address: UNKNOWN_NEVER_COLLECT
```
### 2.5 Thrift Entity
```yaml
- entity_id: org:thriftbae101
  type: Brand
  handle: thriftbae101
  relationship_to_creator: OWN_PROJECT_IN_BIO_Malkin_of - NOT a third-party brand deal
```
## 3. Triples - Knowledge Graph (Subject | Predicate | Object | Confidence | Source | Date)

```text
creator:ritika_rawat | HAS_INSTAGRAM | @ritikarawat_0020 | Verified | Instagram profile | 2026-11-28
creator:ritika_rawat | BELONGS_TO_TEAM | OpenAI | Verified | Roster | 2026-11-16
creator:ritika_rawat | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:ritika_rawat | LIVES_IN_CITY | Delhi / Haldwani | Likely | Bio + roster | 2026-11-28
creator:ritika_rawat | CREATES_CATEGORY | Lifestyle | Likely | Verified content | 2026-11-28
creator:ritika_rawat | HAS_BRAND_SAFETY_FLAG | Caution - PARTIAL (low) - PARTIAL sample, see Section 6 | Likely | Checked sample | 2026-11-28
creator:ritika_rawat | CREATES_CATEGORY | Lifestyle | Likely | Content | 2026-11-28
creator:ritika_rawat | HAS_PUBLIC_BIZ_EMAIL | ritikarawat1220@gmail.com | Verified | Public bio | 2026-11-28
creator:ritika_rawat | HAS_PAID_BRAND_DEAL | NONE_VERIFIED_IN_CHECKED_SUBSET | Likely | See Section 4 | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_188_ritika_rawat",
  "name": "Ritika Rawat",
  "stage_names": ["Ritika Rawat"],
  "handles": {"instagram": "ritikarawat_0020", "youtube": "UNKNOWN"},
  "team": "OpenAI",
  "roster_type": "Exclusive",
  "city": {"value": "Delhi / Haldwani", "confidence": "Likely"},
  "categories": ["Lifestyle", "Fashion", "Beauty", "Thrift"],
  "tags": ["Lifestyle", "Fashion", "Dance", "Thrift", "Beauty", "Delhi", "Haldwani"],
  "public_biz_email": "ritikarawat1220@gmail.com",
  "paid_brand_deals_last_30_ig_verified_A": 0,
  "likely_brand_demos_last_30_B": 0,
  "not_sponsored_last_30_C": 13,
  "brand_safety": "Caution - PARTIAL (low)",
  "unknown_fields": ["exact_dob", "gender_pronouns", "relationship", "rates", "audience_demographics"]
}
```

## 4. LAST 30 COLLABORATIONS - Full Audit

### 4A. Method + Counts - PARTIAL
**Method:** meta_1p.fetch_posts for the roster Instagram handle, limit 50, since 2024-01-01, plus meta_1p.content_search and browser search. Fetch returned a truncated, mixed batch across authors and included Highlights/story items. Only feed posts (URLs /reel/ or /p/) are counted below. Highlights/story URLs are NOT counted as feed posts.
**Counts (feed posts actually returned, NOT a claimed full 30):** A = 0 Verified Paid, B = 0 Likely single-brand demo (no disclosure found - do NOT call verified paid), C = 13 Not Sponsored, Total checked = 13. A + B + C = 13. Match = YES for the checked set. PARTIAL - full Last 30 NOT verified.
**A definition:** #ad / paid partnership / sponsored / use code / discount code found in caption/disclosure returned by tools. No such disclosure was returned for any post in this batch, so A = 0 for every creator in 178-193. B posts are ad-style single-brand demos where paid status is NOT proven.

**Last 30 Instagram (checked feed subset) - DATE | URL | BRAND | TYPE:**
- 2026-11-27 | https://www.instagram.com/reel/DgPxXv7hhv7/ | NONE FOUND - bedroom dance | C
- 2026-11-26 | https://www.instagram.com/reel/DgNL08_BY6T/ | NONE FOUND - transition | C
- 2026-11-25 | https://www.instagram.com/reel/DgJ9IlPhnyV/ | NONE FOUND - park dance | C
- 2026-11-24 | https://www.instagram.com/reel/DgIfwvNTE34/ | NONE FOUND - park dance | C
- 2026-11-24 | https://www.instagram.com/reel/DgIDIyfBOjR/ | NONE FOUND - park dance | C
- 2026-11-23 | https://www.instagram.com/reel/DgFrcXDhWRu/ | NONE FOUND - selfie | C
- 2026-11-23 | https://www.instagram.com/reel/DgFKrKEhxUq/ | NONE FOUND - selfie | C
- 2026-11-22 | https://www.instagram.com/reel/DgB5Ozrh4JM/ | NONE FOUND - office cubicle | C
- 2026-11-20 | https://www.instagram.com/reel/Df9gPdJhR67/ | NONE FOUND - mirror selfie | C
- 2026-11-20 | https://www.instagram.com/reel/Df9ea3LBLdv/ | NONE FOUND - bedroom | C
- 2026-11-16 | https://www.instagram.com/p/Dfzh8GjmvuJ/ | NONE FOUND - restaurant carousel | C
- 2026-11-12 | https://www.instagram.com/reel/DfpJ94NijB1/ | Real Madrid / Emirates Fly Better - jersey visible, organic | C
- 2026-11-11 | https://www.instagram.com/reel/DfmNghEiUJL/ | Adidas - track jacket visible, organic | C
### 4B. Brand History - Last 30 + Historical
| Brand / Venue | Window | Evidence | Type |
|---|---|---|---|
| NONE FOUND | Checked subset | No disclosure found | C |
**Historical Paid outside Last 30:** No verified paid deal found outside the checked Last-30 subset, except where a row above explicitly says Historical. Do NOT treat B rows as verified paid history.

### 4C. Creator Collabs
Creator-collab names are only listed where a co-author / tagged creator appeared in fetch or content_search for this creator. Otherwise UNKNOWN - not invented.

### 4D. Organic Mentions - NOT Paid - Do NOT pitch as past brand work
Organic mentions: Real Madrid jersey (Emirates Fly Better print) and Adidas track jacket are clothing visible in dance reels - C, organic, not deals.

## 5. Content DNA - For Chatbot Retrieval

- Lifestyle / dance / transition reels: bedroom + park dance, selfie / transition, office-cubicle clips, restaurant carousel. Bio: Malkin of @thriftbae101 - her own thrift project in bio.
- No single-brand demo in checked feed subset.

## 6. Brand Safety - Structured

```yaml
brand_safety: Caution - PARTIAL (low)
flags:
  - note: "Caution - PARTIAL (low): dance reels emphasise torso / movement in casual bedroom settings (per content summaries). No hate / sexual / violent / political / alcohol / betting / piracy found. Conservative brands should review dance tone themselves; no explicit content found in summaries."
controversies_found: NONE in checked searches - absence in search is NOT proof of zero
apologies_found: NONE found
assessment: PARTIAL - based only on the feed subset + content_search summaries checked 2026-11-28. If no content could be verified, this would be UNKNOWN - CANNOT ASSESS. Where content WAS verified, flags above apply to that sample only.
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Brand deals | UNKNOWN - not verified | Fetch + search | No named paid deal found. |
| ThriftBae101 | PARTIAL | Bio | Own project, not a third-party deal. |
| Exact DOB | UNKNOWN | Bio + content_search + browser search | Not publicly stated by creator. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated by creator. Roster gender column is internal, not a public statement, and is NOT copied as fact. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated by creator. |
| Audience demographics | UNKNOWN | Comment read + profiles | No age/gender/city split in sources checked. |
| Rates / Availability | UNKNOWN | Bio + descriptions | No rate card published in checked sources. |
| TikTok / Snapchat / X handles | UNKNOWN | Bio + search | Not found in checked sources. |
| Full Last 30 IG audit | PARTIAL | fetch_posts limit 50 since 2024-01-01 | Fetch returned truncated mixed batch + Highlights; only feed subset counted above. |
| YouTube Last 30 paid audit | PARTIAL | Roster + bio + search | Full YouTube descriptions not scraped in this batch. |

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Ritika worked with any brand before? A: No verified paid brand deal in checked subset.
- Q: What is she best for? A: Lifestyle dance / transition reels, thrift fashion angle via @thriftbae101.
- Q: Where is she based? A: Delhi / Haldwani - Likely, roster. Bio gives no city.
- Q: How to contact? A: Public biz email in bio + @opraahfx.

## 9. Audit + Counts

- Instagram fetch: PARTIAL, feed checked = 13, A = 0, B = 0, C = 13, Total = 13, Match = YES for checked set.
- Full Last 30: NOT VERIFIED - PARTIAL only, see Section 4A.
- COUNT_MISMATCH_FLAG: NONE for checked set. FLAG: fetch truncated / Highlights mixed in - do NOT claim 30.
- Roster vs live: IG 49,436 vs ~50,000 profile fetch - consistent.
- Missing / UNKNOWN list: See Section 7.

## 10. Sources

- Roster baseline 2026-11-16.
- Instagram profile fetch 2026-11-28 - bio, ~50K followers, 68 posts, verified.
- fetch_posts PARTIAL - 13 feed posts returned.

---
# END OF FILE - This file is the single source of truth for Creator 188 for chatbot ingestion.
