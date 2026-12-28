---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 178
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_178_kuljyoti_dhingra
id: creator_178_kuljyoti_dhingra
type: creator
name: Kuljyoti Dhingra
stage_names: ["Kuljyoti Dhingra"]
handles:
  instagram: "@kuljyoti.dhingra"
  youtube: "UNKNOWN"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: OpenAI
  location_roster: New Delhi
  instagram_followers_roster_2026_11_16: 408144
  youtube_subscribers_roster_2026_11_16: UNKNOWN
  management: Independent
current_metrics_checked_2026_11_28:
  instagram_followers: 410000
  instagram_bio: "I add humour to food - Food | Motherhood | Lifestyle"
confidence_policy: "Verified = roster or own post/profile. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 178 - Kuljyoti Dhingra - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_178_kuljyoti_dhingra | Verified | roster | 2026-11-16 |
| real_name | Kuljyoti Dhingra | Verified | roster | 2026-11-16 |
| stage_name | Kuljyoti Dhingra | Likely | Instagram profile / bio | 2026-11-28 |
| instagram_handle | @kuljyoti.dhingra | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | UNKNOWN | Unknown | No YouTube in roster | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | OpenAI | Verified | roster | 2026-11-16 |
| current_city | New Delhi | Likely | Bio + roster (city-level only) | 2026-11-28 |
| hometown | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| languages | UNKNOWN | Unknown | Not verified from checked sample alone | 2026-11-28 |
| primary_category | Food | Likely | Verified content + roster category | 2026-11-28 |
| secondary_categories | Comedy, Lifestyle, Motherhood | Likely | Verified content | 2026-11-28 |
| manager | @opraahfx / @opraah.in where stated in bio, else UNKNOWN | Likely | Bio where present | 2026-11-28 |
| public_biz_email | ON_FILE_INTERNAL_ONLY | Unknown | Roster only / not in public bio - do not publish | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | No flags in checked sample - PARTIAL | Likely | See Section 6 - PARTIAL sample only | 2026-11-28 |
| roster_category | (blank in roster) | Verified | roster | 2026-11-16 |
## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:kuljyoti_dhingra
type: Creator
name: Kuljyoti Dhingra
aliases: [Kuljyoti Dhingra]
handles:
  instagram: kuljyoti.dhingra
  youtube: UNKNOWN
team: OpenAI
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: kuljyoti.dhingra
  followers_2026_11_16: 408144
  followers_2026_11_28: 410000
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
entity_id: place:kuljyoti_dhingra_city
type: City
name: New Delhi
confidence: Likely
exact_address: UNKNOWN_NEVER_COLLECT
```
### 2.5 Content Entities
```yaml
- entity_id: topic:food_humour
  type: Topic
  relationship_to_creator: CORE_CONTENT
```
## 3. Triples - Knowledge Graph (Subject | Predicate | Object | Confidence | Source | Date)

```text
creator:kuljyoti_dhingra | HAS_INSTAGRAM | @kuljyoti.dhingra | Verified | Instagram profile | 2026-11-28
creator:kuljyoti_dhingra | BELONGS_TO_TEAM | OpenAI | Verified | Roster | 2026-11-16
creator:kuljyoti_dhingra | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:kuljyoti_dhingra | LIVES_IN_CITY | New Delhi | Likely | Bio + roster | 2026-11-28
creator:kuljyoti_dhingra | CREATES_CATEGORY | Food | Likely | Verified content | 2026-11-28
creator:kuljyoti_dhingra | HAS_BRAND_SAFETY_FLAG | No flags in checked sample - PARTIAL - PARTIAL sample, see Section 6 | Likely | Checked sample | 2026-11-28
creator:kuljyoti_dhingra | CREATES_CATEGORY | Food | Likely | Content search + bio | 2026-11-28
creator:kuljyoti_dhingra | CREATES_CATEGORY | Comedy | Likely | Bio humour to food | 2026-11-28
creator:kuljyoti_dhingra | HAS_PAID_BRAND_DEAL | NONE_VERIFIED_IN_CHECKED_SUBSET | Likely | See Section 4 | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_178_kuljyoti_dhingra",
  "name": "Kuljyoti Dhingra",
  "stage_names": ["Kuljyoti Dhingra"],
  "handles": {"instagram": "kuljyoti.dhingra", "youtube": "UNKNOWN"},
  "team": "OpenAI",
  "roster_type": "Exclusive",
  "city": {"value": "New Delhi", "confidence": "Likely"},
  "categories": ["Food", "Comedy", "Lifestyle", "Motherhood"],
  "tags": ["Food", "Humour", "Motherhood", "Lifestyle", "Recipe", "Viral Food"],
  "public_biz_email": "ON_FILE_INTERNAL_ONLY",
  "paid_brand_deals_last_30_ig_verified_A": 0,
  "likely_brand_demos_last_30_B": 0,
  "not_sponsored_last_30_C": 1,
  "brand_safety": "No flags in checked sample - PARTIAL",
  "unknown_fields": ["exact_dob", "gender_pronouns", "relationship", "rates", "audience_demographics"]
}
```

## 4. LAST 30 COLLABORATIONS - Full Audit

### 4A. Method + Counts - PARTIAL
**Method:** meta_1p.fetch_posts for the roster Instagram handle, limit 50, since 2024-01-01, plus meta_1p.content_search and browser search. Fetch returned a truncated, mixed batch across authors and included Highlights/story items. Only feed posts (URLs /reel/ or /p/) are counted below. Highlights/story URLs are NOT counted as feed posts.
**Counts (feed posts actually returned, NOT a claimed full 30):** A = 0 Verified Paid, B = 0 Likely single-brand demo (no disclosure found - do NOT call verified paid), C = 1 Not Sponsored, Total checked = 1. A + B + C = 1. Match = YES for the checked set. PARTIAL - full Last 30 NOT verified.
**A definition:** #ad / paid partnership / sponsored / use code / discount code found in caption/disclosure returned by tools. No such disclosure was returned for any post in this batch, so A = 0 for every creator in 178-193. B posts are ad-style single-brand demos where paid status is NOT proven.

**Last 30 Instagram (checked feed subset) - DATE | URL | BRAND | TYPE:**
- 2026-11-12 | https://www.instagram.com/reel/DfpPCZYqNxn/ | NONE FOUND - Uttarakhand Pahadi Mutton recipe | C
### 4B. Brand History - Last 30 + Historical
| Brand / Venue | Window | Evidence | Type |
|---|---|---|---|
| NONE FOUND | Checked subset | No disclosure found | C / B - see Section 4 |
**Historical Paid outside Last 30:** No verified paid deal found outside the checked Last-30 subset, except where a row above explicitly says Historical. Do NOT treat B rows as verified paid history.

### 4C. Creator Collabs
Creator-collab names are only listed where a co-author / tagged creator appeared in fetch or content_search for this creator. Otherwise UNKNOWN - not invented.

### 4D. Organic Mentions - NOT Paid - Do NOT pitch as past brand work
Organic mentions: viral dishes / ingredients are content, not brand deals. No product brand verified as paid.

## 5. Content DNA - For Chatbot Retrieval

- Food + humour: recipe reels, viral-food series (viral carrot halwa, persimmon jelly pudding, Egg Bharta), motherhood / family mealtime content. Bio: 'I add humour to food. Food | Motherhood | Lifestyle.'
- Content-search summaries show Hindi/Hinglish cooking, home-kitchen / balcony setting.

## 6. Brand Safety - Structured

```yaml
brand_safety: No flags in checked sample - PARTIAL
flags:
  - note: "No flags in checked sample. No hate / sexual / violent / political / alcohol / betting / piracy content found in checked summaries."
controversies_found: NONE in checked searches - absence in search is NOT proof of zero
apologies_found: NONE found
assessment: PARTIAL - based only on the feed subset + content_search summaries checked 2026-11-28. If no content could be verified, this would be UNKNOWN - CANNOT ASSESS. Where content WAS verified, flags above apply to that sample only.
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Brand deals | UNKNOWN - not verified | Browser + content_search | ET FoodXP 2026 panel: Kuljyoti discussed authenticity + brand collaborations in general - an industry panel, NOT a named paid deal. Socialveins automated promotional-frequency 0% is an automated signal, not proof. |
| YouTube | UNKNOWN | Bio website is an appopener link, no YT handle in roster | Do NOT attribute a YouTube channel from a similar name. |
| Exact DOB | UNKNOWN | Bio + content_search + browser search | Not publicly stated by creator. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated by creator. Roster gender column is internal, not a public statement, and is NOT copied as fact. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated by creator. |
| Audience demographics | UNKNOWN | Comment read + profiles | No age/gender/city split in sources checked. |
| Rates / Availability | UNKNOWN | Bio + descriptions | No rate card published in checked sources. |
| TikTok / Snapchat / X handles | UNKNOWN | Bio + search | Not found in checked sources. |
| Full Last 30 IG audit | PARTIAL | fetch_posts limit 50 since 2024-01-01 | Fetch returned truncated mixed batch + Highlights; only feed subset counted above. |
| YouTube Last 30 paid audit | PARTIAL | Roster + bio + search | Full YouTube descriptions not scraped in this batch. |

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Kuljyoti worked with any brand before? A: No verified paid brand deal in the checked subset. ET FoodXP panel is not a brand deal.
- Q: What is her best content for a food brand? A: Humour-led recipe / viral-food try-out reels, per bio + content search.
- Q: Where is she based? A: New Delhi - Likely, roster + bio context.
- Q: How to contact? A: No public biz email in bio found; internal contact is ON_FILE_INTERNAL_ONLY.

## 9. Audit + Counts

- Instagram fetch: PARTIAL, feed checked = 1, A = 0, B = 0, C = 1, Total = 1, Match = YES for checked set.
- Full Last 30: NOT VERIFIED - PARTIAL only, see Section 4A.
- COUNT_MISMATCH_FLAG: NONE for checked set. FLAG: fetch truncated / Highlights mixed in - do NOT claim 30.
- Roster vs live: IG 408,144 (roster 2026-11-16) vs ~410,000 (profile fetch 2026-11-28) - broadly consistent.
- Missing / UNKNOWN list: See Section 7.

## 10. Sources

- Roster baseline 2026-11-16 - internal file.
- Instagram profile fetch 2026-11-28 - bio, ~410K followers, 3.6K posts, verified.
- content_search 2026-11-28 - food/humour reels.
- Browser search 2026-11-28 - ET FoodXP 2026 panel, no named paid deal.
- fetch_posts 2026-11-28 - PARTIAL, 1 feed post returned for this handle in the truncated batch.

---
# END OF FILE - This file is the single source of truth for Creator 178 for chatbot ingestion.
