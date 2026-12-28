---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 182
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_182_danish_vrf
id: creator_182_danish_vrf
type: creator
name: Danish (VRF)
stage_names: ["Danish"]
handles:
  instagram: "@danxzish"
  youtube: "UNKNOWN"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: OpenAI
  location_roster: Indore
  instagram_followers_roster_2026_11_16: 16324
  youtube_subscribers_roster_2026_11_16: UNKNOWN
  management: Independent
current_metrics_checked_2026_11_28:
  instagram_followers: 16000
  instagram_bio: "6ft of plot twists & fictional character energy | Mgmt @opraahfx | Ex @redbullindia"
confidence_policy: "Verified = roster or own post/profile. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 182 - Danish (VRF) - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_182_danish_vrf | Verified | roster | 2026-11-16 |
| real_name | Danish (VRF) | Verified | roster | 2026-11-16 |
| stage_name | Danish | Likely | Instagram profile / bio | 2026-11-28 |
| instagram_handle | @danxzish | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | UNKNOWN | Unknown | No YouTube in roster | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | OpenAI | Verified | roster | 2026-11-16 |
| current_city | Indore | Likely | Bio + roster (city-level only) | 2026-11-28 |
| hometown | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| languages | UNKNOWN | Unknown | Not verified from checked sample alone | 2026-11-28 |
| primary_category | Fashion | Likely | Verified content + roster category | 2026-11-28 |
| secondary_categories | Lifestyle, Beauty | Likely | Verified content | 2026-11-28 |
| manager | @opraahfx / @opraah.in where stated in bio, else UNKNOWN | Likely | Bio where present | 2026-11-28 |
| public_biz_email | ON_FILE_INTERNAL_ONLY | Unknown | Roster only / not in public bio - do not publish | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | No flags in checked sample - PARTIAL | Likely | See Section 6 - PARTIAL sample only | 2026-11-28 |
| age_note | 22 appears in one montage on-screen text | Likely | Own post on-screen text, not a stated DOB | 2026-11-28 |
| roster_category | Fashion, Lifestyle, Beauty | Verified | roster | 2026-11-16 |
| ex_affiliation | Ex @redbullindia | Likely | Own bio - stated former affiliation, NOT a current deal | 2026-11-28 |
## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:danish_vrf
type: Creator
name: Danish (VRF)
aliases: [Danish]
handles:
  instagram: danxzish
  youtube: UNKNOWN
team: OpenAI
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: danxzish
  followers_2026_11_16: 16324
  followers_2026_11_28: 16000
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
entity_id: place:danish_vrf_city
type: City
name: Indore
confidence: Likely
exact_address: UNKNOWN_NEVER_COLLECT
```

## 3. Triples - Knowledge Graph (Subject | Predicate | Object | Confidence | Source | Date)

```text
creator:danish_vrf | HAS_INSTAGRAM | @danxzish | Verified | Instagram profile | 2026-11-28
creator:danish_vrf | BELONGS_TO_TEAM | OpenAI | Verified | Roster | 2026-11-16
creator:danish_vrf | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:danish_vrf | LIVES_IN_CITY | Indore | Likely | Bio + roster | 2026-11-28
creator:danish_vrf | CREATES_CATEGORY | Fashion | Likely | Verified content | 2026-11-28
creator:danish_vrf | HAS_BRAND_SAFETY_FLAG | No flags in checked sample - PARTIAL - PARTIAL sample, see Section 6 | Likely | Checked sample | 2026-11-28
creator:danish_vrf | CREATES_CATEGORY | Fashion | Likely | Bio + content | 2026-11-28
creator:danish_vrf | HAS_FORMER_AFFILIATION | Red Bull India | Likely | Own bio Ex @redbullindia - NOT verified employment, NOT a current deal | 2026-11-28
creator:danish_vrf | HAS_PAID_BRAND_DEAL | NONE_VERIFIED_IN_CHECKED_SUBSET | Likely | See Section 4 | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_182_danish_vrf",
  "name": "Danish (VRF)",
  "stage_names": ["Danish"],
  "handles": {"instagram": "danxzish", "youtube": "UNKNOWN"},
  "team": "OpenAI",
  "roster_type": "Exclusive",
  "city": {"value": "Indore", "confidence": "Likely"},
  "categories": ["Fashion", "Lifestyle", "Beauty"],
  "tags": ["Fashion", "Lifestyle", "Glow-up", "GRWM", "Selfie", "Indore"],
  "public_biz_email": "ON_FILE_INTERNAL_ONLY",
  "paid_brand_deals_last_30_ig_verified_A": 0,
  "likely_brand_demos_last_30_B": 0,
  "not_sponsored_last_30_C": 15,
  "brand_safety": "No flags in checked sample - PARTIAL",
  "unknown_fields": ["exact_dob", "gender_pronouns", "relationship", "rates", "audience_demographics"]
}
```

## 4. LAST 30 COLLABORATIONS - Full Audit

### 4A. Method + Counts - PARTIAL
**Method:** meta_1p.fetch_posts for the roster Instagram handle, limit 50, since 2024-01-01, plus meta_1p.content_search and browser search. Fetch returned a truncated, mixed batch across authors and included Highlights/story items. Only feed posts (URLs /reel/ or /p/) are counted below. Highlights/story URLs are NOT counted as feed posts.
**Counts (feed posts actually returned, NOT a claimed full 30):** A = 0 Verified Paid, B = 0 Likely single-brand demo (no disclosure found - do NOT call verified paid), C = 15 Not Sponsored, Total checked = 15. A + B + C = 15. Match = YES for the checked set. PARTIAL - full Last 30 NOT verified.
**A definition:** #ad / paid partnership / sponsored / use code / discount code found in caption/disclosure returned by tools. No such disclosure was returned for any post in this batch, so A = 0 for every creator in 178-193. B posts are ad-style single-brand demos where paid status is NOT proven.

**Last 30 Instagram (checked feed subset) - DATE | URL | BRAND | TYPE:**
- 2026-11-27 | https://www.instagram.com/reel/DgPd8MZoO9a/ | NONE FOUND - glow-up POV | C
- 2026-11-27 | https://www.instagram.com/reel/DgPb6qAoB5O/ | NONE FOUND - glow-up | C
- 2026-11-26 | https://www.instagram.com/p/DgM-Md3Edvt/ | NONE FOUND - car self-portraits | C
- 2026-11-23 | https://www.instagram.com/reel/DgE-EuToceK/ | NONE FOUND | C
- 2026-11-22 | https://www.instagram.com/reel/DgCYMOJIkgk/ | NONE FOUND | C
- 2026-11-22 | https://www.instagram.com/reel/DgCS3YbI-8q/ | NONE FOUND | C
- 2026-11-22 | https://www.instagram.com/reel/DgCNRfhoGBj/ | NONE FOUND | C
- 2026-11-22 | https://www.instagram.com/reel/DgCJc3VIkq4/ | NONE FOUND - GRWM | C
- 2026-11-10 | https://www.instagram.com/reel/DfkBx-1ImHo/ | NONE FOUND | C
- 2026-11-10 | https://www.instagram.com/reel/Dfj4vlBoyrA/ | NONE FOUND | C
- 2026-11-09 | https://www.instagram.com/reel/DfhcpUrI2St/ | NONE FOUND | C
- 2026-11-09 | https://www.instagram.com/reel/Dfhb6_aodQ8/ | NONE FOUND | C
- 2026-11-09 | https://www.instagram.com/p/DfhKHw1CMV6/ | NONE FOUND - fashion carousel | C
- 2026-11-07 | https://www.instagram.com/reel/DfcUEHuxvmT/ | NONE FOUND - photo montage | C
- 2026-11-07 | https://www.instagram.com/reel/DfaQq0Uxa0t/ | NONE FOUND - montage, 22 on screen | C
### 4B. Brand History - Last 30 + Historical
| Brand / Venue | Window | Evidence | Type |
|---|---|---|---|
| NONE FOUND | Checked subset | No disclosure found | C |
**Historical Paid outside Last 30:** No verified paid deal found outside the checked Last-30 subset, except where a row above explicitly says Historical. Do NOT treat B rows as verified paid history.

### 4C. Creator Collabs
Creator-collab names are only listed where a co-author / tagged creator appeared in fetch or content_search for this creator. Otherwise UNKNOWN - not invented.

### 4D. Organic Mentions - NOT Paid - Do NOT pitch as past brand work
Organic mentions: Red Bull appears only as Ex in bio - NOT a current deal. No product brand verified.

## 5. Content DNA - For Chatbot Retrieval

- Fashion / lifestyle selfie + GRWM + glow-up transformation content, car / night-out photo sets, short POV reels. Bio line: 6ft of plot twists & fictional character energy - height claim as stated in bio, not independently measured.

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
| Red Bull | NOT a current deal | Bio says Ex @redbullindia | Do NOT pitch Red Bull as a current partnership. Former affiliation as stated by creator only; employment not independently verified. |
| Danish Zehen / Danish Shaikh | REJECTED | Browser search | Results about Danish Zehen (deceased creator) and Danish Shaikh (singer) - REJECTED, different people. |
| Brand deals | UNKNOWN - not verified | Browser + fetch | No named paid deal found for @danxzish. |
| Exact DOB | UNKNOWN | Bio + content_search + browser search | Not publicly stated by creator. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated by creator. Roster gender column is internal, not a public statement, and is NOT copied as fact. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated by creator. |
| Audience demographics | UNKNOWN | Comment read + profiles | No age/gender/city split in sources checked. |
| Rates / Availability | UNKNOWN | Bio + descriptions | No rate card published in checked sources. |
| TikTok / Snapchat / X handles | UNKNOWN | Bio + search | Not found in checked sources. |
| Full Last 30 IG audit | PARTIAL | fetch_posts limit 50 since 2024-01-01 | Fetch returned truncated mixed batch + Highlights; only feed subset counted above. |
| YouTube Last 30 paid audit | PARTIAL | Roster + bio + search | Full YouTube descriptions not scraped in this batch. |

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Danish worked with any brand before? A: No verified paid brand deal in checked subset. Ex @redbullindia is a former affiliation in bio, not a current deal.
- Q: What is he best for? A: Fashion / GRWM / glow-up lifestyle content.
- Q: Where is he based? A: Indore - Likely, roster. Bio gives no city.
- Q: How to contact? A: Mgmt @opraahfx in bio; no public biz email in bio.

## 9. Audit + Counts

- Instagram fetch: PARTIAL, feed checked = 15, A = 0, B = 0, C = 15, Total = 15, Match = YES for checked set.
- Full Last 30: NOT VERIFIED - PARTIAL only, see Section 4A.
- COUNT_MISMATCH_FLAG: NONE for checked set. FLAG: fetch truncated / Highlights mixed in - do NOT claim 30.
- Roster vs live: IG 16,324 vs ~16,000 profile fetch - consistent.
- Missing / UNKNOWN list: See Section 7.

## 10. Sources

- Roster baseline 2026-11-16.
- Instagram profile fetch 2026-11-28 - bio, ~16K followers, 74 posts.
- fetch_posts PARTIAL - 15 feed posts returned.
- Browser search - Danish Zehen / Shaikh results rejected as different people; no deal for this creator.

---
# END OF FILE - This file is the single source of truth for Creator 182 for chatbot ingestion.
