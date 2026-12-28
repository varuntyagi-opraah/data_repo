---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 183
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_183_ameha_vrf
id: creator_183_ameha_vrf
type: creator
name: Ameha (VRF)
stage_names: ["Ameha Gurung"]
handles:
  instagram: "@luvameha"
  youtube: "@luvameha"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: OpenAI
  location_roster: Goa
  instagram_followers_roster_2026_11_16: 78248
  youtube_subscribers_roster_2026_11_16: 34600
  management: Independent
current_metrics_checked_2026_11_28:
  instagram_followers: 77000
  instagram_bio: "Create Meditate Spiral (occasionally) | Goa | Yoga @activewithameha | Managed by @opraahfx | YouTube"
confidence_policy: "Verified = roster or own post/profile. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 183 - Ameha (VRF) - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_183_ameha_vrf | Verified | roster | 2026-11-16 |
| real_name | Ameha (VRF) | Verified | roster | 2026-11-16 |
| stage_name | Ameha Gurung | Likely | Instagram profile / bio | 2026-11-28 |
| instagram_handle | @luvameha | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | @luvameha | Verified | Roster + bio link | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | OpenAI | Verified | roster | 2026-11-16 |
| current_city | Goa | Likely | Bio + roster (city-level only) | 2026-11-28 |
| hometown | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| languages | UNKNOWN | Unknown | Not verified from checked sample alone | 2026-11-28 |
| primary_category | Wellness | Likely | Verified content + roster category | 2026-11-28 |
| secondary_categories | Yoga, Fashion, Lifestyle, Beauty | Likely | Verified content | 2026-11-28 |
| manager | @opraahfx / @opraah.in where stated in bio, else UNKNOWN | Likely | Bio where present | 2026-11-28 |
| public_biz_email | ON_FILE_INTERNAL_ONLY | Unknown | Roster only / not in public bio - do not publish | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | No flags in checked sample - PARTIAL | Likely | See Section 6 - PARTIAL sample only | 2026-11-28 |
| roster_category | Fashion, Lifestyle, Beauty, Wellness | Verified | roster | 2026-11-16 |
| roster_location | Delhi | Verified | roster | 2026-11-16 |
| youtube_roster | @luvameha, 34,600 subs | Likely | Roster + bio YouTube | 2026-11-28 |
## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:ameha_vrf
type: Creator
name: Ameha (VRF)
aliases: [Ameha Gurung]
handles:
  instagram: luvameha
  youtube: @luvameha
team: OpenAI
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: luvameha
  followers_2026_11_16: 78248
  followers_2026_11_28: 77000
- entity_id: platform:youtube
  type: Platform
  handle: @luvameha
  subscribers_2026_11_16: 34600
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
entity_id: place:ameha_vrf_city
type: City
name: Goa
confidence: Likely
exact_address: UNKNOWN_NEVER_COLLECT
```
### 2.5 Yoga Entity
```yaml
- entity_id: org:activewithameha
  type: YogaBrand
  handle: activewithameha
  relationship_to_creator: OWN_PROJECT_IN_BIO - NOT a third-party brand deal
```
## 3. Triples - Knowledge Graph (Subject | Predicate | Object | Confidence | Source | Date)

```text
creator:ameha_vrf | HAS_INSTAGRAM | @luvameha | Verified | Instagram profile | 2026-11-28
creator:ameha_vrf | BELONGS_TO_TEAM | OpenAI | Verified | Roster | 2026-11-16
creator:ameha_vrf | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:ameha_vrf | LIVES_IN_CITY | Goa | Likely | Bio + roster | 2026-11-28
creator:ameha_vrf | CREATES_CATEGORY | Wellness | Likely | Verified content | 2026-11-28
creator:ameha_vrf | HAS_BRAND_SAFETY_FLAG | No flags in checked sample - PARTIAL - PARTIAL sample, see Section 6 | Likely | Checked sample | 2026-11-28
creator:ameha_vrf | CREATES_CATEGORY | Wellness | Likely | Bio + yoga content | 2026-11-28
creator:ameha_vrf | CREATES_CATEGORY | Yoga | Likely | Bio + content | 2026-11-28
creator:ameha_vrf | HAS_PAID_BRAND_DEAL | NONE_VERIFIED_IN_CHECKED_SUBSET | Likely | See Section 4 | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_183_ameha_vrf",
  "name": "Ameha (VRF)",
  "stage_names": ["Ameha Gurung"],
  "handles": {"instagram": "luvameha", "youtube": "@luvameha"},
  "team": "OpenAI",
  "roster_type": "Exclusive",
  "city": {"value": "Goa", "confidence": "Likely"},
  "categories": ["Wellness", "Yoga", "Fashion", "Lifestyle", "Beauty"],
  "tags": ["Yoga", "Wellness", "Meditation", "Goa", "Fashion", "Lifestyle", "Beauty"],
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
- 2026-11-12 | https://www.instagram.com/reel/DfodHMQuAvi/ | NONE FOUND - advanced yoga | C
### 4B. Brand History - Last 30 + Historical
| Brand / Venue | Window | Evidence | Type |
|---|---|---|---|
| NONE FOUND | Checked subset | No disclosure found | C |
**Historical Paid outside Last 30:** No verified paid deal found outside the checked Last-30 subset, except where a row above explicitly says Historical. Do NOT treat B rows as verified paid history.

### 4C. Creator Collabs
Creator-collab names are only listed where a co-author / tagged creator appeared in fetch or content_search for this creator. Otherwise UNKNOWN - not invented.

### 4D. Organic Mentions - NOT Paid - Do NOT pitch as past brand work
Organic mentions: @activewithameha is her own yoga project in bio, not a third-party deal. @shivayoga.goa appears in a Highlight - location/tag only.

## 5. Content DNA - For Chatbot Retrieval

- Yoga / wellness: advanced yoga practice, art of slowing down, meditation, fashion + lifestyle. Bio lists Yoga @activewithameha as her own project.
- Location in live bio is Goa, not roster Delhi - use Goa as current_city Likely.

## 6. Brand Safety - Structured

```yaml
brand_safety: No flags in checked sample - PARTIAL
flags:
  - note: "No flags in checked sample. No hate / sexual / violent / political / alcohol / betting / piracy found in checked summaries."
controversies_found: NONE in checked searches - absence in search is NOT proof of zero
apologies_found: NONE found
assessment: PARTIAL - based only on the feed subset + content_search summaries checked 2026-11-28. If no content could be verified, this would be UNKNOWN - CANNOT ASSESS. Where content WAS verified, flags above apply to that sample only.
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Brand deals | UNKNOWN - not verified | Browser + fetch + content_search | A biography site claims collaborated with multiple reputed brands but names NONE - REJECTED as unverified generic claim. Do NOT pitch it as brand history. |
| Location conflict | PARTIAL | Roster Delhi vs bio Goa | Live bio Goa used as current_city Likely; hometown UNKNOWN. |
| Shiva Yoga Goa | UNKNOWN | Highlight caption @shivayoga.goa | Appears as a tagged yoga location in a Highlight - NOT counted as feed, NOT verified as paid. |
| Exact DOB | UNKNOWN | Bio + content_search + browser search | Not publicly stated by creator. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated by creator. Roster gender column is internal, not a public statement, and is NOT copied as fact. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated by creator. |
| Audience demographics | UNKNOWN | Comment read + profiles | No age/gender/city split in sources checked. |
| Rates / Availability | UNKNOWN | Bio + descriptions | No rate card published in checked sources. |
| TikTok / Snapchat / X handles | UNKNOWN | Bio + search | Not found in checked sources. |
| Full Last 30 IG audit | PARTIAL | fetch_posts limit 50 since 2024-01-01 | Fetch returned truncated mixed batch + Highlights; only feed subset counted above. |
| YouTube Last 30 paid audit | PARTIAL | Roster + bio + search | Full YouTube descriptions not scraped in this batch. |

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Ameha worked with any brand before? A: No named verified paid deal in checked sources. A generic multiple brands claim with no names is not evidence.
- Q: What is she best for? A: Yoga / wellness, fashion-lifestyle, Goa setting.
- Q: Where is she based? A: Goa - Likely, own bio. Roster said Delhi.
- Q: How to contact? A: Managed by @opraahfx in bio; no public biz email in bio.

## 9. Audit + Counts

- Instagram fetch: PARTIAL, feed checked = 1, A = 0, B = 0, C = 1, Total = 1, Match = YES for checked set.
- Full Last 30: NOT VERIFIED - PARTIAL only, see Section 4A.
- COUNT_MISMATCH_FLAG: NONE for checked set. FLAG: fetch truncated / Highlights mixed in - do NOT claim 30.
- Roster vs live: IG 78,248 vs ~77,000 profile fetch - consistent. YT roster 34,600 - live not rechecked.
- Missing / UNKNOWN list: See Section 7.

## 10. Sources

- Roster baseline 2026-11-16.
- Instagram profile fetch 2026-11-28 - bio, ~77K followers, 300 posts. Profile name: Ameha Gurung.
- fetch_posts PARTIAL - 1 feed reel + Highlights returned.
- Browser search - generic brand-collab claim with no names - rejected as unverified.

---
# END OF FILE - This file is the single source of truth for Creator 183 for chatbot ingestion.
