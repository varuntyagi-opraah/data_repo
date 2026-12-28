---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 193
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_193_neha_malhotra
id: creator_193_neha_malhotra
type: creator
name: Neha Malhotra
stage_names: ["Neha Malhotra / Food Vacation Lover"]
handles:
  instagram: "@foodvacationlover"
  youtube: "UNKNOWN"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: OpenAI
  location_roster: Noida
  instagram_followers_roster_2026_11_16: 101718
  youtube_subscribers_roster_2026_11_16: UNKNOWN
  management: Independent
current_metrics_checked_2026_11_28:
  instagram_followers: 100000
  instagram_bio: "Lifestyle | Travel | Fashion | Beauty | Dog Mom @itsmecheezu | Delhi/NCR! DM for Collabs/Invites | nehamalhotrar4@gmail.com"
confidence_policy: "Verified = roster or own post/profile. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 193 - Neha Malhotra - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_193_neha_malhotra | Verified | roster | 2026-11-16 |
| real_name | Neha Malhotra | Verified | roster | 2026-11-16 |
| stage_name | Neha Malhotra / Food Vacation Lover | Likely | Instagram profile / bio | 2026-11-28 |
| instagram_handle | @foodvacationlover | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | UNKNOWN | Unknown | No YouTube in roster | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | OpenAI | Verified | roster | 2026-11-16 |
| current_city | Noida | Likely | Bio + roster (city-level only) | 2026-11-28 |
| hometown | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| languages | UNKNOWN | Unknown | Not verified from checked sample alone | 2026-11-28 |
| primary_category | Travel | Likely | Verified content + roster category | 2026-11-28 |
| secondary_categories | Food, Lifestyle, Fashion, Beauty | Likely | Verified content | 2026-11-28 |
| manager | @opraahfx / @opraah.in where stated in bio, else UNKNOWN | Likely | Bio where present | 2026-11-28 |
| public_biz_email | nehamalhotrar4@gmail.com | Verified | Public Instagram bio | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | No flags in checked sample - PARTIAL | Likely | See Section 6 - PARTIAL sample only | 2026-11-28 |
| roster_category | (blank in roster) | Verified | roster | 2026-11-16 |
## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:neha_malhotra
type: Creator
name: Neha Malhotra
aliases: [Neha Malhotra / Food Vacation Lover]
handles:
  instagram: foodvacationlover
  youtube: UNKNOWN
team: OpenAI
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: foodvacationlover
  followers_2026_11_16: 101718
  followers_2026_11_28: 100000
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
entity_id: place:neha_malhotra_city
type: City
name: Noida
confidence: Likely
exact_address: UNKNOWN_NEVER_COLLECT
```
### 2.5 Hotel Entities (Visited, NOT verified paid)
```yaml
- entity_id: venue:crowne_plaza_greater_noida
  type: Hotel
  relationship_to_creator: VISITED_CAKE_MIXING - NOT verified paid
- entity_id: venue:radisson_blu_greater_noida
  type: Hotel
  relationship_to_creator: VISITED_CAKE_MIXING - NOT verified paid
- entity_id: venue:leela_ambience_delhi
  type: Hotel
  relationship_to_creator: VISITED_CAKE_MIXING - NOT verified paid
```
## 3. Triples - Knowledge Graph (Subject | Predicate | Object | Confidence | Source | Date)

```text
creator:neha_malhotra | HAS_INSTAGRAM | @foodvacationlover | Verified | Instagram profile | 2026-11-28
creator:neha_malhotra | BELONGS_TO_TEAM | OpenAI | Verified | Roster | 2026-11-16
creator:neha_malhotra | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:neha_malhotra | LIVES_IN_CITY | Noida | Likely | Bio + roster | 2026-11-28
creator:neha_malhotra | CREATES_CATEGORY | Travel | Likely | Verified content | 2026-11-28
creator:neha_malhotra | HAS_BRAND_SAFETY_FLAG | No flags in checked sample - PARTIAL - PARTIAL sample, see Section 6 | Likely | Checked sample | 2026-11-28
creator:neha_malhotra | CREATES_CATEGORY | Travel | Likely | Bio + content | 2026-11-28
creator:neha_malhotra | HAS_PUBLIC_BIZ_EMAIL | nehamalhotrar4@gmail.com | Verified | Public bio | 2026-11-28
creator:neha_malhotra | HAS_LIKELY_BRAND_DEMO | Crowne Plaza / Radisson / Leela | Likely | Hotel cake-mixing visit carousels, no disclosure found | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_193_neha_malhotra",
  "name": "Neha Malhotra",
  "stage_names": ["Neha Malhotra / Food Vacation Lover"],
  "handles": {"instagram": "foodvacationlover", "youtube": "UNKNOWN"},
  "team": "OpenAI",
  "roster_type": "Exclusive",
  "city": {"value": "Noida", "confidence": "Likely"},
  "categories": ["Travel", "Food", "Lifestyle", "Fashion", "Beauty"],
  "tags": ["Travel", "Food", "Hotel", "Lifestyle", "Fashion", "Beauty", "Delhi NCR", "Noida", "Pet-Friendly", "Dog Mom"],
  "public_biz_email": "nehamalhotrar4@gmail.com",
  "paid_brand_deals_last_30_ig_verified_A": 0,
  "likely_brand_demos_last_30_B": 5,
  "not_sponsored_last_30_C": 2,
  "brand_safety": "No flags in checked sample - PARTIAL",
  "unknown_fields": ["exact_dob", "gender_pronouns", "relationship", "rates", "audience_demographics"]
}
```

## 4. LAST 30 COLLABORATIONS - Full Audit

### 4A. Method + Counts - PARTIAL
**Method:** meta_1p.fetch_posts for the roster Instagram handle, limit 50, since 2024-01-01, plus meta_1p.content_search and browser search. Fetch returned a truncated, mixed batch across authors and included Highlights/story items. Only feed posts (URLs /reel/ or /p/) are counted below. Highlights/story URLs are NOT counted as feed posts.
**Counts (feed posts actually returned, NOT a claimed full 30):** A = 0 Verified Paid, B = 5 Likely single-brand demo (no disclosure found - do NOT call verified paid), C = 2 Not Sponsored, Total checked = 7. A + B + C = 7. Match = YES for the checked set. PARTIAL - full Last 30 NOT verified.
**A definition:** #ad / paid partnership / sponsored / use code / discount code found in caption/disclosure returned by tools. No such disclosure was returned for any post in this batch, so A = 0 for every creator in 178-193. B posts are ad-style single-brand demos where paid status is NOT proven.

**Last 30 Instagram (checked feed subset) - DATE | URL | BRAND | TYPE:**
- 2026-11-27 | https://www.instagram.com/p/DgQEvqKD35J/ | Crowne Plaza Greater Noida - Christmas Cake Mixing | B
- 2026-11-27 | https://www.instagram.com/p/DgN-TD1AZAH/ | NONE FOUND - luxury hotel fashion dump | C
- 2026-11-26 | https://www.instagram.com/p/DgNs3RwD4hM/ | Radisson Blu Greater Noida - Christmas Cake Mixing | B
- 2026-11-26 | https://www.instagram.com/p/DgNTzFwkbzJ/ | The Leela Ambience Delhi - Christmas Cake Mixing | B
- 2026-11-26 | https://www.instagram.com/p/DgMUZYtEShi/ | NONE FOUND - hotel Thanksgiving pose | C
- 2026-11-25 | https://www.instagram.com/reel/DgKhnryvaDV/ | The Leela Ambience Gurugram - Christmas celebration | B
- 2026-11-23 | https://www.instagram.com/p/DgFyhwfDzH1/ | Radisson Blu Towers Kaushambi - Christmas Cake Mixing | B
### 4B. Brand History - Last 30 + Historical
| Brand / Venue | Window | Evidence | Type |
|---|---|---|---|
| Crowne Plaza Greater Noida | Checked subset 2026-11-27 | Christmas Cake Mixing Ceremony carousel | B |
| Radisson Blu Greater Noida | Checked subset 2026-11-26 | Christmas Cake Mixing Ceremony carousel | B |
| The Leela Ambience Delhi | Checked subset 2026-11-26 | Christmas Cake Mixing Ceremony carousel | B |
| The Leela Ambience Gurugram | Checked subset 2026-11-25 | Christmas celebration reel | B |
| Radisson Blu Towers Kaushambi | Checked subset 2026-11-23 | Christmas Cake Mixing Ceremony carousel | B |
| Levi's / H&M | Highlight only | Here for Highlight, stay tuned | B at most - NOT verified paid |
**Historical Paid outside Last 30:** No verified paid deal found outside the checked Last-30 subset, except where a row above explicitly says Historical. Do NOT treat B rows as verified paid history.

### 4C. Creator Collabs
Creator-collab names are only listed where a co-author / tagged creator appeared in fetch or content_search for this creator. Otherwise UNKNOWN - not invented.

### 4D. Organic Mentions - NOT Paid - Do NOT pitch as past brand work
Organic mentions: hotel fashion dumps without a named hotel are C. Mastiff Select / Thanksgiving Highlight is a giveaway tag in a Highlight - NOT feed, NOT verified paid.

## 5. Content DNA - For Chatbot Retrieval

- Lifestyle / travel / food: hotel Christmas Cake Mixing Ceremony carousels across multiple hotels in Nov 2026, luxury-hotel fashion dumps, pet-friendly travel angle (Dog Mom @itsmecheezu), fashion + beauty. Bio: Delhi/NCR! DM for Collabs/Invites.
- The Nov 2026 pattern is a hotel-event series, not a single isolated visit - that pattern is the main brand signal, but each visit is B (no disclosure found), not A.

## 6. Brand Safety - Structured

```yaml
brand_safety: No flags in checked sample - PARTIAL
flags:
  - note: "No flags in checked sample, with one note: carousels show drinks at hotel events - alcohol is present as event context in one carousel summary (holding drinks), not as a promotion. Alcohol-sensitive brands should review."
controversies_found: NONE in checked searches - absence in search is NOT proof of zero
apologies_found: NONE found
assessment: PARTIAL - based only on the feed subset + content_search summaries checked 2026-11-28. If no content could be verified, this would be UNKNOWN - CANNOT ASSESS. Where content WAS verified, flags above apply to that sample only.
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Brand deals | PARTIAL | Fetch | 5 B hotel visits, 0 A. No disclosure found. Invite vs paid status UNKNOWN. |
| Levi's / H&M | PARTIAL | Highlight caption | Highlight says Here for @levis_in @levis @hnsmallofficial Stay tuned - Highlight, NOT feed, NOT verified paid. Do NOT list as a confirmed deal. |
| Pricing claims | REJECTED as unverified | Browser search | A third-party site claims $1K-$3K package pricing - REJECTED as unverified third-party pricing, do NOT quote as her rate card. |
| Exact DOB | UNKNOWN | Bio + content_search + browser search | Not publicly stated by creator. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated by creator. Roster gender column is internal, not a public statement, and is NOT copied as fact. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated by creator. |
| Audience demographics | UNKNOWN | Comment read + profiles | No age/gender/city split in sources checked. |
| Rates / Availability | UNKNOWN | Bio + descriptions | No rate card published in checked sources. |
| TikTok / Snapchat / X handles | UNKNOWN | Bio + search | Not found in checked sources. |
| Full Last 30 IG audit | PARTIAL | fetch_posts limit 50 since 2024-01-01 | Fetch returned truncated mixed batch + Highlights; only feed subset counted above. |
| YouTube Last 30 paid audit | PARTIAL | Roster + bio + search | Full YouTube descriptions not scraped in this batch. |

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Neha worked with any brand before? A: 5 Likely (B) hotel-visit carousels in checked subset (Crowne, Radisson x2, Leela x2); paid/invite status NOT verified. No Verified Paid (A).
- Q: What is she best for? A: Hotel / hospitality event coverage, travel + food, Delhi-NCR lifestyle, pet-friendly angle.
- Q: Where is she based? A: Noida / Delhi-NCR - Likely, roster Noida + bio Delhi/NCR.
- Q: How to contact? A: Public biz email in bio + DM for Collabs/Invites.

## 9. Audit + Counts

- Instagram fetch: PARTIAL, feed checked = 7, A = 0, B = 5, C = 2, Total = 7, Match = YES for checked set.
- Full Last 30: NOT VERIFIED - PARTIAL only, see Section 4A.
- COUNT_MISMATCH_FLAG: NONE for checked set. FLAG: fetch truncated / Highlights mixed in - do NOT claim 30.
- Roster vs live: IG 101,718 vs ~100,000 profile fetch - consistent.
- Missing / UNKNOWN list: See Section 7.

## 10. Sources

- Roster baseline 2026-11-16.
- Instagram profile fetch 2026-11-28 - bio, ~100K followers, 1.3K posts, verified. Profile name: Neha Mallhotra (spelling as in profile).
- fetch_posts PARTIAL - 7 feed posts + many Highlights returned.
- Browser search - third-party pricing rejected as unverified.

---
# END OF FILE - This file is the single source of truth for Creator 193 for chatbot ingestion.
