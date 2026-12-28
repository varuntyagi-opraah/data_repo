---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 181
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_181_divyajyoti_singh_garbyal
id: creator_181_divyajyoti_singh_garbyal
type: creator
name: Divyajyoti singh garbyal
stage_names: ["Dr. Divyajyoti Singh Garbyal"]
handles:
  instagram: "@fitdrgarbyal"
  youtube: "@fitdrgarbyal"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: OpenAI
  location_roster: Noida
  instagram_followers_roster_2026_11_16: 128813
  youtube_subscribers_roster_2026_11_16: UNKNOWN
  management: Independent
current_metrics_checked_2026_11_28:
  instagram_followers: 130000
  instagram_bio: "24 - Doctor - Athlete | Noida - PI States Silver | 1:1 Fitness Coaching - DM COACH | divyajyotixwork@gmail.com | Management: @opraahfx"
confidence_policy: "Verified = roster or own post/profile. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 181 - Divyajyoti singh garbyal - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_181_divyajyoti_singh_garbyal | Verified | roster | 2026-11-16 |
| real_name | Divyajyoti singh garbyal | Verified | roster | 2026-11-16 |
| stage_name | Dr. Divyajyoti Singh Garbyal | Likely | Instagram profile / bio | 2026-11-28 |
| instagram_handle | @fitdrgarbyal | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | @fitdrgarbyal | Verified | Roster + bio link | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | OpenAI | Verified | roster | 2026-11-16 |
| current_city | Noida | Likely | Bio + roster (city-level only) | 2026-11-28 |
| hometown | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| languages | UNKNOWN | Unknown | Not verified from checked sample alone | 2026-11-28 |
| primary_category | Fitness | Likely | Verified content + roster category | 2026-11-28 |
| secondary_categories | Lifestyle, Medical / MBBS | Likely | Verified content | 2026-11-28 |
| manager | @opraahfx / @opraah.in where stated in bio, else UNKNOWN | Likely | Bio where present | 2026-11-28 |
| public_biz_email | divyajyotixwork@gmail.com | Verified | Public Instagram bio | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | Caution - PARTIAL | Likely | See Section 6 - PARTIAL sample only | 2026-11-28 |
| age_note | 24 per own bio, 2002 Pahadi Doctor in one reel | Likely | Own bio + reel on-screen text | 2026-11-28 |
| roster_category | Lifestyle, Fitness | Verified | roster | 2026-11-16 |
| roster_location | Haldwani / Delhi | Verified | roster | 2026-11-16 |
## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:divyajyoti_singh_garbyal
type: Creator
name: Divyajyoti singh garbyal
aliases: [Dr. Divyajyoti Singh Garbyal]
handles:
  instagram: fitdrgarbyal
  youtube: @fitdrgarbyal
team: OpenAI
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: fitdrgarbyal
  followers_2026_11_16: 128813
  followers_2026_11_28: 130000
- entity_id: platform:youtube
  type: Platform
  handle: @fitdrgarbyal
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
entity_id: place:divyajyoti_singh_garbyal_city
type: City
name: Noida
confidence: Likely
exact_address: UNKNOWN_NEVER_COLLECT
```
### 2.5 Venue Entities
```yaml
- entity_id: venue:kraken_fitness
  type: Gym
  relationship_to_creator: LOCATION_IN_CONTENT - NOT a verified paid deal
```
## 3. Triples - Knowledge Graph (Subject | Predicate | Object | Confidence | Source | Date)

```text
creator:divyajyoti_singh_garbyal | HAS_INSTAGRAM | @fitdrgarbyal | Verified | Instagram profile | 2026-11-28
creator:divyajyoti_singh_garbyal | BELONGS_TO_TEAM | OpenAI | Verified | Roster | 2026-11-16
creator:divyajyoti_singh_garbyal | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:divyajyoti_singh_garbyal | LIVES_IN_CITY | Noida | Likely | Bio + roster | 2026-11-28
creator:divyajyoti_singh_garbyal | CREATES_CATEGORY | Fitness | Likely | Verified content | 2026-11-28
creator:divyajyoti_singh_garbyal | HAS_BRAND_SAFETY_FLAG | Caution - PARTIAL - PARTIAL sample, see Section 6 | Likely | Checked sample | 2026-11-28
creator:divyajyoti_singh_garbyal | CREATES_CATEGORY | Fitness | Likely | Bio + gym content | 2026-11-28
creator:divyajyoti_singh_garbyal | HAS_PUBLIC_BIZ_EMAIL | divyajyotixwork@gmail.com | Verified | Public bio | 2026-11-28
creator:divyajyoti_singh_garbyal | HAS_PAID_BRAND_DEAL | NONE_VERIFIED_IN_CHECKED_SUBSET | Likely | See Section 4 | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_181_divyajyoti_singh_garbyal",
  "name": "Divyajyoti singh garbyal",
  "stage_names": ["Dr. Divyajyoti Singh Garbyal"],
  "handles": {"instagram": "fitdrgarbyal", "youtube": "@fitdrgarbyal"},
  "team": "OpenAI",
  "roster_type": "Exclusive",
  "city": {"value": "Noida", "confidence": "Likely"},
  "categories": ["Fitness", "Lifestyle", "Medical / MBBS"],
  "tags": ["Fitness", "Doctor", "MBBS", "Athlete", "Powerlifting", "Gym", "Coaching", "Noida"],
  "public_biz_email": "divyajyotixwork@gmail.com",
  "paid_brand_deals_last_30_ig_verified_A": 0,
  "likely_brand_demos_last_30_B": 0,
  "not_sponsored_last_30_C": 5,
  "brand_safety": "Caution - PARTIAL",
  "unknown_fields": ["exact_dob", "gender_pronouns", "relationship", "rates", "audience_demographics"]
}
```

## 4. LAST 30 COLLABORATIONS - Full Audit

### 4A. Method + Counts - PARTIAL
**Method:** meta_1p.fetch_posts for the roster Instagram handle, limit 50, since 2024-01-01, plus meta_1p.content_search and browser search. Fetch returned a truncated, mixed batch across authors and included Highlights/story items. Only feed posts (URLs /reel/ or /p/) are counted below. Highlights/story URLs are NOT counted as feed posts.
**Counts (feed posts actually returned, NOT a claimed full 30):** A = 0 Verified Paid, B = 0 Likely single-brand demo (no disclosure found - do NOT call verified paid), C = 5 Not Sponsored, Total checked = 5. A + B + C = 5. Match = YES for the checked set. PARTIAL - full Last 30 NOT verified.
**A definition:** #ad / paid partnership / sponsored / use code / discount code found in caption/disclosure returned by tools. No such disclosure was returned for any post in this batch, so A = 0 for every creator in 178-193. B posts are ad-style single-brand demos where paid status is NOT proven.

**Last 30 Instagram (checked feed subset) - DATE | URL | BRAND | TYPE:**
- 2026-11-24 | https://www.instagram.com/reel/DgH66eKSNk2/ | NONE FOUND - MBBS maternity posting vlog | C
- 2026-11-21 | https://www.instagram.com/reel/DgAZkn6PfnB/ | NONE FOUND | C
- 2026-11-19 | https://www.instagram.com/reel/Df69AHRuZ61/ | NONE FOUND - doctor x athlete | C
- 2026-11-17 | https://www.instagram.com/reel/Df2A2pPSJpU/ | NONE FOUND - doctor athlete | C
- 2026-11-14 | https://www.instagram.com/reel/DfuJcmhyqoJ/ | NONE FOUND - 2002 Pahadi Doctor | C
### 4B. Brand History - Last 30 + Historical
| Brand / Venue | Window | Evidence | Type |
|---|---|---|---|
| NONE FOUND | Checked subset | No disclosure found | C |
**Historical Paid outside Last 30:** No verified paid deal found outside the checked Last-30 subset, except where a row above explicitly says Historical. Do NOT treat B rows as verified paid history.

### 4C. Creator Collabs
Creator-collab names are only listed where a co-author / tagged creator appeared in fetch or content_search for this creator. Otherwise UNKNOWN - not invented.

### 4D. Organic Mentions - NOT Paid - Do NOT pitch as past brand work
Organic mentions: Kraken Fitness (gym location), PI States Silver (stated achievement, not a brand deal).

## 5. Content DNA - For Chatbot Retrieval

- Fitness tutorials (cable work, weighted pull-ups, bench/squat), MBBS / doctor-athlete day vlogs, 1:1 fitness coaching offer in bio (DM COACH).
- Gym setting is a recurring location; coaching is a service offer, not a brand deal.

## 6. Brand Safety - Structured

```yaml
brand_safety: Caution - PARTIAL
flags:
  - note: "Caution - PARTIAL: shirtless / gym physique content is a normal fitness format, but family / conservative brands should review tone. No hate / sexual / violent / political / alcohol / betting / piracy found. Medical content is lifestyle vlog, not verified medical advice - health/supplement brands need separate compliance review."
controversies_found: NONE in checked searches - absence in search is NOT proof of zero
apologies_found: NONE found
assessment: PARTIAL - based only on the feed subset + content_search summaries checked 2026-11-28. If no content could be verified, this would be UNKNOWN - CANNOT ASSESS. Where content WAS verified, flags above apply to that sample only.
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Brand deals | UNKNOWN - not verified | Browser + fetch | Search returned unrelated luxury menswear / athlete deals - REJECTED as not this creator. No named paid deal found. |
| Location conflict | PARTIAL | Bio says Noida; roster says Haldwani/Delhi | Both in Fact Sheet; live bio (Noida) used as current_city Likely. Hometown UNKNOWN. |
| Gym brand | UNKNOWN | Content | Kraken Fitness appears as a location - NOT verified as paid. |
| Exact DOB | UNKNOWN | Bio + content_search + browser search | Not publicly stated by creator. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated by creator. Roster gender column is internal, not a public statement, and is NOT copied as fact. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated by creator. |
| Audience demographics | UNKNOWN | Comment read + profiles | No age/gender/city split in sources checked. |
| Rates / Availability | UNKNOWN | Bio + descriptions | No rate card published in checked sources. |
| TikTok / Snapchat / X handles | UNKNOWN | Bio + search | Not found in checked sources. |
| Full Last 30 IG audit | PARTIAL | fetch_posts limit 50 since 2024-01-01 | Fetch returned truncated mixed batch + Highlights; only feed subset counted above. |
| YouTube Last 30 paid audit | PARTIAL | Roster + bio + search | Full YouTube descriptions not scraped in this batch. |

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Divyajyoti worked with any brand before? A: No verified paid brand deal in checked subset. Gym location is not a deal.
- Q: What is he best for? A: Fitness tutorials + doctor-athlete lifestyle, coaching funnel.
- Q: Where is he based? A: Noida - Likely, own bio. Roster said Haldwani/Delhi.
- Q: How to contact? A: Public biz email in bio + Management @opraahfx + DM COACH.

## 9. Audit + Counts

- Instagram fetch: PARTIAL, feed checked = 5, A = 0, B = 0, C = 5, Total = 5, Match = YES for checked set.
- Full Last 30: NOT VERIFIED - PARTIAL only, see Section 4A.
- COUNT_MISMATCH_FLAG: NONE for checked set. FLAG: fetch truncated / Highlights mixed in - do NOT claim 30.
- Roster vs live: IG 128,813 vs ~130,000 profile fetch - consistent.
- Missing / UNKNOWN list: See Section 7.

## 10. Sources

- Roster baseline 2026-11-16.
- Instagram profile fetch 2026-11-28 - bio, ~130K followers, 91 posts, verified.
- fetch_posts PARTIAL - 5 feed posts + many Highlights gym clips returned; only feed counted.
- Browser search - no named deal for this creator; unrelated results rejected.

---
# END OF FILE - This file is the single source of truth for Creator 181 for chatbot ingestion.
