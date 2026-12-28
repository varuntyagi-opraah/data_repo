---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 179
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_179_kartik_modi_up
id: creator_179_kartik_modi_up
type: creator
name: Kartik Modi UP
stage_names: ["Kartik Modi"]
handles:
  instagram: "@karrrtiiikkk"
  youtube: "UNKNOWN"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: OpenAI
  location_roster: Swansea, UK
  instagram_followers_roster_2026_11_16: 98391
  youtube_subscribers_roster_2026_11_16: UNKNOWN
  management: Independent
current_metrics_checked_2026_11_28:
  instagram_followers: 98000
  instagram_bio: "SDE 2 @amazon, ex @microsoft & @uber | Travel, Filmmaking & Lifestyle | Swansea, UK | NIT Kurukshetra 21"
confidence_policy: "Verified = roster or own post/profile. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 179 - Kartik Modi UP - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_179_kartik_modi_up | Verified | roster | 2026-11-16 |
| real_name | Kartik Modi UP | Verified | roster | 2026-11-16 |
| stage_name | Kartik Modi | Likely | Instagram profile / bio | 2026-11-28 |
| instagram_handle | @karrrtiiikkk | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | UNKNOWN | Unknown | No YouTube in roster | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | OpenAI | Verified | roster | 2026-11-16 |
| current_city | Swansea, UK | Likely | Bio + roster (city-level only) | 2026-11-28 |
| hometown | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| languages | UNKNOWN | Unknown | Not verified from checked sample alone | 2026-11-28 |
| primary_category | Lifestyle | Likely | Verified content + roster category | 2026-11-28 |
| secondary_categories | Travel, Tech, Filmmaking | Likely | Verified content | 2026-11-28 |
| manager | @opraahfx / @opraah.in where stated in bio, else UNKNOWN | Likely | Bio where present | 2026-11-28 |
| public_biz_email | ON_FILE_INTERNAL_ONLY | Unknown | Roster only / not in public bio - do not publish | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | No flags in checked sample - PARTIAL | Likely | See Section 6 - PARTIAL sample only | 2026-11-28 |
| roster_category | Lifestyle, Travel | Verified | roster | 2026-11-16 |
| employment_public | SDE 2 @amazon, ex @microsoft & @uber | Likely | Own bio + news reports of his posts | 2026-11-28 |
## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:kartik_modi_up
type: Creator
name: Kartik Modi UP
aliases: [Kartik Modi]
handles:
  instagram: karrrtiiikkk
  youtube: UNKNOWN
team: OpenAI
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: karrrtiiikkk
  followers_2026_11_16: 98391
  followers_2026_11_28: 98000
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
entity_id: place:kartik_modi_up_city
type: City
name: Swansea, UK
confidence: Likely
exact_address: UNKNOWN_NEVER_COLLECT
```
### 2.5 Employment Entities
```yaml
- entity_id: org:amazon
  type: Employer
  relationship_to_creator: STATED_IN_BIO_SDE2 - NOT a brand deal
- entity_id: org:microsoft
  type: Employer
  relationship_to_creator: STATED_EX_EMPLOYER - NOT a brand deal
```
## 3. Triples - Knowledge Graph (Subject | Predicate | Object | Confidence | Source | Date)

```text
creator:kartik_modi_up | HAS_INSTAGRAM | @karrrtiiikkk | Verified | Instagram profile | 2026-11-28
creator:kartik_modi_up | BELONGS_TO_TEAM | OpenAI | Verified | Roster | 2026-11-16
creator:kartik_modi_up | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:kartik_modi_up | LIVES_IN_CITY | Swansea, UK | Likely | Bio + roster | 2026-11-28
creator:kartik_modi_up | CREATES_CATEGORY | Lifestyle | Likely | Verified content | 2026-11-28
creator:kartik_modi_up | HAS_BRAND_SAFETY_FLAG | No flags in checked sample - PARTIAL - PARTIAL sample, see Section 6 | Likely | Checked sample | 2026-11-28
creator:kartik_modi_up | CREATES_CATEGORY | Travel | Likely | Bio + content | 2026-11-28
creator:kartik_modi_up | HAS_EMPLOYER | Amazon SDE2 | Likely | Bio + news | 2026-11-28
creator:kartik_modi_up | HAS_PAID_BRAND_DEAL | NONE_VERIFIED_IN_CHECKED_SUBSET | Likely | See Section 4 | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_179_kartik_modi_up",
  "name": "Kartik Modi UP",
  "stage_names": ["Kartik Modi"],
  "handles": {"instagram": "karrrtiiikkk", "youtube": "UNKNOWN"},
  "team": "OpenAI",
  "roster_type": "Exclusive",
  "city": {"value": "Swansea, UK", "confidence": "Likely"},
  "categories": ["Lifestyle", "Travel", "Tech", "Filmmaking"],
  "tags": ["Tech", "SDE", "Amazon", "Travel", "Filmmaking", "Lifestyle", "Swansea", "UK"],
  "public_biz_email": "ON_FILE_INTERNAL_ONLY",
  "paid_brand_deals_last_30_ig_verified_A": 0,
  "likely_brand_demos_last_30_B": 0,
  "not_sponsored_last_30_C": 4,
  "brand_safety": "No flags in checked sample - PARTIAL",
  "unknown_fields": ["exact_dob", "gender_pronouns", "relationship", "rates", "audience_demographics"]
}
```

## 4. LAST 30 COLLABORATIONS - Full Audit

### 4A. Method + Counts - PARTIAL
**Method:** meta_1p.fetch_posts for the roster Instagram handle, limit 50, since 2024-01-01, plus meta_1p.content_search and browser search. Fetch returned a truncated, mixed batch across authors and included Highlights/story items. Only feed posts (URLs /reel/ or /p/) are counted below. Highlights/story URLs are NOT counted as feed posts.
**Counts (feed posts actually returned, NOT a claimed full 30):** A = 0 Verified Paid, B = 0 Likely single-brand demo (no disclosure found - do NOT call verified paid), C = 4 Not Sponsored, Total checked = 4. A + B + C = 4. Match = YES for the checked set. PARTIAL - full Last 30 NOT verified.
**A definition:** #ad / paid partnership / sponsored / use code / discount code found in caption/disclosure returned by tools. No such disclosure was returned for any post in this batch, so A = 0 for every creator in 178-193. B posts are ad-style single-brand demos where paid status is NOT proven.

**Last 30 Instagram (checked feed subset) - DATE | URL | BRAND | TYPE:**
- 2026-11-16 | https://www.instagram.com/reel/Dfxm7FXod66/ | NONE FOUND | C
- 2026-11-13 | https://www.instagram.com/reel/DfpuwuiIIzc/ | NONE FOUND | C
- 2026-11-08 | https://www.instagram.com/reel/Dfc-WiGSXH8/ | NONE FOUND - travel montage | C
- 2026-11-07 | https://www.instagram.com/reel/Dfae3FNBH_3/ | NONE FOUND | C
### 4B. Brand History - Last 30 + Historical
| Brand / Venue | Window | Evidence | Type |
|---|---|---|---|
| NONE FOUND | Checked subset | No disclosure found | C |
**Historical Paid outside Last 30:** No verified paid deal found outside the checked Last-30 subset, except where a row above explicitly says Historical. Do NOT treat B rows as verified paid history.

### 4C. Creator Collabs
Creator-collab names are only listed where a co-author / tagged creator appeared in fetch or content_search for this creator. Otherwise UNKNOWN - not invented.

### 4D. Organic Mentions - NOT Paid - Do NOT pitch as past brand work
Organic mentions: Amazon/Microsoft/Uber are stated employers, not paid endorsements. Blinkit/Zomato appear only in a quoted post about food quality - NOT a brand deal.

## 5. Content DNA - For Chatbot Retrieval

- Tech-career + travel + filmmaking. Bio: SDE 2 @amazon, ex @microsoft & @uber, Travel / Filmmaking / Lifestyle, Swansea UK, NIT Kurukshetra 21.
- News coverage of his own posts: landing a Rs 1.8 crore international offer remotely, work-life balance / beach after 5pm in UK. Salary/offer figures are as reported by news outlets, not independently verified here.

## 6. Brand Safety - Structured

```yaml
brand_safety: No flags in checked sample - PARTIAL
flags:
  - note: "No flags in checked sample. His viral post mentioned Blinkit / Zomato in a quote about adulterated goods - a quoted opinion in news coverage, not a brand deal, flagged only so a brand can review tone."
controversies_found: NONE in checked searches - absence in search is NOT proof of zero
apologies_found: NONE found
assessment: PARTIAL - based only on the feed subset + content_search summaries checked 2026-11-28. If no content could be verified, this would be UNKNOWN - CANNOT ASSESS. Where content WAS verified, flags above apply to that sample only.
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Brand deals | UNKNOWN - not verified | Browser + content_search + fetch | No named paid brand deal found. |
| Roster name Kartik Modi UP | PARTIAL | Bio says Swansea, UK | UP in roster name is not treated as location proof; live bio says Swansea, UK. |
| Roster location | (blank) | Verified | roster | 2026-11-16 |
| Exact DOB | UNKNOWN | Bio + content_search + browser search | Not publicly stated by creator. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated by creator. Roster gender column is internal, not a public statement, and is NOT copied as fact. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated by creator. |
| Audience demographics | UNKNOWN | Comment read + profiles | No age/gender/city split in sources checked. |
| Rates / Availability | UNKNOWN | Bio + descriptions | No rate card published in checked sources. |
| TikTok / Snapchat / X handles | UNKNOWN | Bio + search | Not found in checked sources. |
| Full Last 30 IG audit | PARTIAL | fetch_posts limit 50 since 2024-01-01 | Fetch returned truncated mixed batch + Highlights; only feed subset counted above. |
| YouTube Last 30 paid audit | PARTIAL | Roster + bio + search | Full YouTube descriptions not scraped in this batch. |

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Kartik worked with any brand before? A: No verified paid brand deal in checked subset. Amazon/Microsoft/Uber are stated employers, NOT brand deals.
- Q: What is he best for? A: Tech-career storytelling + travel/filmmaking, UK-based Indian tech audience.
- Q: Where is he based? A: Swansea, UK - Likely, own bio. Roster location was blank.
- Q: How to contact? A: No public biz email in bio; LinkedIn link in bio. Internal contact ON_FILE_INTERNAL_ONLY.

## 9. Audit + Counts

- Instagram fetch: PARTIAL, feed checked = 4, A = 0, B = 0, C = 4, Total = 4, Match = YES for checked set.
- Full Last 30: NOT VERIFIED - PARTIAL only, see Section 4A.
- COUNT_MISMATCH_FLAG: NONE for checked set. FLAG: fetch truncated / Highlights mixed in - do NOT claim 30.
- Roster vs live: IG 98,391 (roster) vs ~98,000 (profile fetch) - broadly consistent.
- Missing / UNKNOWN list: See Section 7.

## 10. Sources

- Roster baseline 2026-11-16.
- Instagram profile fetch 2026-11-28 - bio, ~98K followers, 520 posts.
- fetch_posts PARTIAL - 4 feed posts returned.
- Browser search - Moneycontrol / Firstpost / NDTV reports on his viral career posts; no brand deal named.

---
# END OF FILE - This file is the single source of truth for Creator 179 for chatbot ingestion.
