---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 190
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_190_rahul
id: creator_190_rahul
type: creator
name: Rahul
stage_names: ["Rahul Sharma / Roxy Cheeni"]
handles:
  instagram: "@roxycheeni.007"
  youtube: "@reviewreloaded"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: OpenAI
  location_roster: Greater Noida
  instagram_followers_roster_2026_11_16: 510206
  youtube_subscribers_roster_2026_11_16: 2050000
  management: Independent
current_metrics_checked_2026_11_28:
  instagram_followers: 510000
  instagram_bio: "YouTube 2M | Pet Video's | MGMT- @opraahfx | Building - @rahullab2026 | cheenuroxy@gmail.com | pet influencer | Dog Video"
confidence_policy: "Verified = roster or own post/profile. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 190 - Rahul - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_190_rahul | Verified | roster | 2026-11-16 |
| real_name | Rahul | Verified | roster | 2026-11-16 |
| stage_name | Rahul Sharma / Roxy Cheeni | Likely | Instagram profile / bio | 2026-11-28 |
| instagram_handle | @roxycheeni.007 | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | @reviewreloaded | Verified | Roster + bio link | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | OpenAI | Verified | roster | 2026-11-16 |
| current_city | Greater Noida | Likely | Bio + roster (city-level only) | 2026-11-28 |
| hometown | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| languages | UNKNOWN | Unknown | Not verified from checked sample alone | 2026-11-28 |
| primary_category | Pet | Likely | Verified content + roster category | 2026-11-28 |
| secondary_categories | Entertainment, Comedy | Likely | Verified content | 2026-11-28 |
| manager | @opraahfx / @opraah.in where stated in bio, else UNKNOWN | Likely | Bio where present | 2026-11-28 |
| public_biz_email | cheenuroxy@gmail.com | Verified | Public Instagram bio | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | Caution - PARTIAL | Likely | See Section 6 - PARTIAL sample only | 2026-11-28 |
| roster_category | Pet, Entertainment | Verified | roster | 2026-11-16 |
| youtube_roster | @reviewreloaded, 2,050,000 subs | Likely | Roster - note: YT handle differs from IG handle; bio says YouTube 2M, consistent with roster subs | 2026-11-28 |
| pet | Roxy Cheeni - Rottweiler (per content) + Huskies | Likely | Content summaries | 2026-11-28 |
## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:rahul
type: Creator
name: Rahul
aliases: [Rahul Sharma / Roxy Cheeni]
handles:
  instagram: roxycheeni.007
  youtube: @reviewreloaded
team: OpenAI
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: roxycheeni.007
  followers_2026_11_16: 510206
  followers_2026_11_28: 510000
- entity_id: platform:youtube
  type: Platform
  handle: @reviewreloaded
  subscribers_2026_11_16: 2050000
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
entity_id: place:rahul_city
type: City
name: Greater Noida
confidence: Likely
exact_address: UNKNOWN_NEVER_COLLECT
```
### 2.5 Pet Entities
```yaml
- entity_id: pet:roxy_cheeni
  type: Dog
  breed: Rottweiler - per content summaries
  relationship_to_creator: CREATOR_PET_CONTENT_SUBJECT
- entity_id: org:rahullab2026
  type: Project
  handle: rahullab2026
  relationship_to_creator: BUILDING_IN_BIO - own project
```
## 3. Triples - Knowledge Graph (Subject | Predicate | Object | Confidence | Source | Date)

```text
creator:rahul | HAS_INSTAGRAM | @roxycheeni.007 | Verified | Instagram profile | 2026-11-28
creator:rahul | BELONGS_TO_TEAM | OpenAI | Verified | Roster | 2026-11-16
creator:rahul | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:rahul | LIVES_IN_CITY | Greater Noida | Likely | Bio + roster | 2026-11-28
creator:rahul | CREATES_CATEGORY | Pet | Likely | Verified content | 2026-11-28
creator:rahul | HAS_BRAND_SAFETY_FLAG | Caution - PARTIAL - PARTIAL sample, see Section 6 | Likely | Checked sample | 2026-11-28
creator:rahul | CREATES_CATEGORY | Pet | Likely | Bio + content | 2026-11-28
creator:rahul | HAS_PUBLIC_BIZ_EMAIL | cheenuroxy@gmail.com | Verified | Public bio | 2026-11-28
creator:rahul | HAS_LIKELY_BRAND_MENTION | Royal Canin | Likely | Pet Fed booth visit, Dec 2025 - Historical, no disclosure found | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_190_rahul",
  "name": "Rahul",
  "stage_names": ["Rahul Sharma / Roxy Cheeni"],
  "handles": {"instagram": "roxycheeni.007", "youtube": "@reviewreloaded"},
  "team": "OpenAI",
  "roster_type": "Exclusive",
  "city": {"value": "Greater Noida", "confidence": "Likely"},
  "categories": ["Pet", "Entertainment", "Comedy"],
  "tags": ["Pet", "Dog", "Comedy", "Rottweiler", "Husky", "Pet Comedy", "Greater Noida"],
  "public_biz_email": "cheenuroxy@gmail.com",
  "paid_brand_deals_last_30_ig_verified_A": 0,
  "likely_brand_demos_last_30_B": 0,
  "not_sponsored_last_30_C": 6,
  "brand_safety": "Caution - PARTIAL",
  "unknown_fields": ["exact_dob", "gender_pronouns", "relationship", "rates", "audience_demographics"]
}
```

## 4. LAST 30 COLLABORATIONS - Full Audit

### 4A. Method + Counts - PARTIAL
**Method:** meta_1p.fetch_posts for the roster Instagram handle, limit 50, since 2024-01-01, plus meta_1p.content_search and browser search. Fetch returned a truncated, mixed batch across authors and included Highlights/story items. Only feed posts (URLs /reel/ or /p/) are counted below. Highlights/story URLs are NOT counted as feed posts.
**Counts (feed posts actually returned, NOT a claimed full 30):** A = 0 Verified Paid, B = 0 Likely single-brand demo (no disclosure found - do NOT call verified paid), C = 6 Not Sponsored, Total checked = 6. A + B + C = 6. Match = YES for the checked set. PARTIAL - full Last 30 NOT verified.
**A definition:** #ad / paid partnership / sponsored / use code / discount code found in caption/disclosure returned by tools. No such disclosure was returned for any post in this batch, so A = 0 for every creator in 178-193. B posts are ad-style single-brand demos where paid status is NOT proven.

**Last 30 Instagram (checked feed subset) - DATE | URL | BRAND | TYPE:**
- 2026-11-28 | https://www.instagram.com/reel/DgR0M9ZyBhv/ | NONE FOUND - husky + animated cat | C
- 2026-11-28 | https://www.instagram.com/reel/DgRpPT8PR7r/ | NONE FOUND - egg teasing dogs | C
- 2026-11-27 | https://www.instagram.com/reel/DgO32xpyAGG/ | NONE FOUND - ice cream / puppies | C
- 2026-11-27 | https://www.instagram.com/reel/DgO0Mh5SJnw/ | NONE FOUND - pet at 4 AM | C
- 2026-11-25 | https://www.instagram.com/reel/DgJqbAgS6Cm/ | NONE FOUND - cream roll / husky | C
- 2026-11-24 | https://www.instagram.com/reel/DgHK_iPy_Ib/ | NONE FOUND - home / pets | C
### 4B. Brand History - Last 30 + Historical
| Brand / Venue | Window | Evidence | Type |
|---|---|---|---|
| Royal Canin | Historical Dec 2025 (outside Last-30 feed) | Pet Fed Delhi booth visit | B - Historical, NOT verified paid |
**Historical Paid outside Last 30:** No verified paid deal found outside the checked Last-30 subset, except where a row above explicitly says Historical. Do NOT treat B rows as verified paid history.

### 4C. Creator Collabs
Creator-collab names are only listed where a co-author / tagged creator appeared in fetch or content_search for this creator. Otherwise UNKNOWN - not invented.

### 4D. Organic Mentions - NOT Paid - Do NOT pitch as past brand work
Organic mentions: pet food / treats in teasing reels are content, not brand deals, except Royal Canin booth visit above.

## 5. Content DNA - For Chatbot Retrieval

- Pet comedy: Rottweiler Roxy Cheeni + Huskies, egg / ice-cream / cream-roll teasing, My Pet at 4 AM, animated overlays, Hindi text humour. Bio: YouTube 2M | Pet Video's, MGMT @opraahfx, Building @rahullab2026, pet influencer | Dog Video.
- YouTube handle in roster (@reviewreloaded) differs from Instagram handle - both listed in roster; bio's YouTube 2M is consistent with roster YT subs (2.05M), but YT channel identity was NOT independently rechecked.

## 6. Brand Safety - Structured

```yaml
brand_safety: Caution - PARTIAL
flags:
  - note: "Caution - PARTIAL: 2026-11-28 reel (content_search, not in feed subset) shows a husky with an animated black cat holding an axe over the dog's groin, with Hindi text joking about castration - dark / sexual innuendo flag for family / pet brands. No hate / violent / political / alcohol / betting / piracy found in other checked summaries. Pet-teasing format is a separate tone check for animal-welfare-sensitive brands."
controversies_found: NONE in checked searches - absence in search is NOT proof of zero
apologies_found: NONE found
assessment: PARTIAL - based only on the feed subset + content_search summaries checked 2026-11-28. If no content could be verified, this would be UNKNOWN - CANNOT ASSESS. Where content WAS verified, flags above apply to that sample only.
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Royal Canin | PARTIAL - Historical | content_search Dec 2025 | Pet Fed Delhi visit, Royal Canin booth visited - single-brand venue mention, no disclosure found. Do NOT call it a paid Royal Canin deal. Royal Canin agency-mandate news (22feet) is about the brand's agency, NOT about this creator - do NOT attribute. |
| Brand deals | UNKNOWN - not verified | Fetch + search | No verified paid deal in checked feed subset. |
| Exact DOB | UNKNOWN | Bio + content_search + browser search | Not publicly stated by creator. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated by creator. Roster gender column is internal, not a public statement, and is NOT copied as fact. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated by creator. |
| Audience demographics | UNKNOWN | Comment read + profiles | No age/gender/city split in sources checked. |
| Rates / Availability | UNKNOWN | Bio + descriptions | No rate card published in checked sources. |
| TikTok / Snapchat / X handles | UNKNOWN | Bio + search | Not found in checked sources. |
| Full Last 30 IG audit | PARTIAL | fetch_posts limit 50 since 2024-01-01 | Fetch returned truncated mixed batch + Highlights; only feed subset counted above. |
| YouTube Last 30 paid audit | PARTIAL | Roster + bio + search | Full YouTube descriptions not scraped in this batch. |

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Rahul worked with any brand before? A: No verified paid deal in checked feed subset. Historical Royal Canin booth visit at Pet Fed (Dec 2025) is a B/Historical mention, not verified paid.
- Q: What is he best for? A: Pet-comedy reels, dog-owner audience, Rottweiler/Husky content.
- Q: Where is he based? A: Greater Noida - Likely, roster. Content also mentions Delhi / Greater Noida.
- Q: How to contact? A: Public biz email in bio + MGMT @opraahfx.

## 9. Audit + Counts

- Instagram fetch: PARTIAL, feed checked = 6, A = 0, B = 0, C = 6, Total = 6, Match = YES for checked set.
- Full Last 30: NOT VERIFIED - PARTIAL only, see Section 4A.
- COUNT_MISMATCH_FLAG: NONE for checked set. FLAG: fetch truncated / Highlights mixed in - do NOT claim 30.
- Roster vs live: IG 510,206 vs ~510,000 profile fetch - consistent. YT roster 2,050,000 - bio says YouTube 2M, consistent, live not rechecked.
- Missing / UNKNOWN list: See Section 7.

## 10. Sources

- Roster baseline 2026-11-16.
- Instagram profile fetch 2026-11-28 - bio, ~510K followers, 1.4K posts, verified. Profile name: Rahul Sharma | Pet Comedy.
- fetch_posts PARTIAL - 6 feed posts returned.
- content_search - Pet Fed / Royal Canin Dec 2025, axe/castration reel Nov 2026.

---
# END OF FILE - This file is the single source of truth for Creator 190 for chatbot ingestion.
