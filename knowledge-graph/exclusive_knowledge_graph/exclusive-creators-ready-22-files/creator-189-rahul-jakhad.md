---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 189
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_189_rahul_jakhad
id: creator_189_rahul_jakhad
type: creator
name: Rahul Jakhad
stage_names: ["Rahul Jakhad"]
handles:
  instagram: "@rahul_jakhad18"
  youtube: "@rahul_jakhad18"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: OpenAI
  location_roster: Delhi / Gurugram
  instagram_followers_roster_2026_11_16: 219341
  youtube_subscribers_roster_2026_11_16: 84600
  management: Independent
current_metrics_checked_2026_11_28:
  instagram_followers: 220000
  instagram_bio: "Fashion | Lifestyle | Skincare | Delhi - Gurgaon | rahuljakhad88797@gmail.com"
confidence_policy: "Verified = roster or own post/profile. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 189 - Rahul Jakhad - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_189_rahul_jakhad | Verified | roster | 2026-11-16 |
| real_name | Rahul Jakhad | Verified | roster | 2026-11-16 |
| stage_name | Rahul Jakhad | Likely | Instagram profile / bio | 2026-11-28 |
| instagram_handle | @rahul_jakhad18 | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | @rahul_jakhad18 | Verified | Roster + bio link | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | OpenAI | Verified | roster | 2026-11-16 |
| current_city | Delhi / Gurugram | Likely | Bio + roster (city-level only) | 2026-11-28 |
| hometown | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| languages | UNKNOWN | Unknown | Not verified from checked sample alone | 2026-11-28 |
| primary_category | Fashion | Likely | Verified content + roster category | 2026-11-28 |
| secondary_categories | Lifestyle, Skincare, Fragrance | Likely | Verified content | 2026-11-28 |
| manager | @opraahfx / @opraah.in where stated in bio, else UNKNOWN | Likely | Bio where present | 2026-11-28 |
| public_biz_email | rahuljakhad88797@gmail.com | Verified | Public Instagram bio | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | Caution - PARTIAL | Likely | See Section 6 - PARTIAL sample only | 2026-11-28 |
| roster_category | (blank in roster) | Verified | roster | 2026-11-16 |
| youtube_roster | @rahul_jakhad18, 84,600 subs | Likely | Roster + bio link | 2026-11-28 |
## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:rahul_jakhad
type: Creator
name: Rahul Jakhad
aliases: [Rahul Jakhad]
handles:
  instagram: rahul_jakhad18
  youtube: @rahul_jakhad18
team: OpenAI
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: rahul_jakhad18
  followers_2026_11_16: 219341
  followers_2026_11_28: 220000
- entity_id: platform:youtube
  type: Platform
  handle: @rahul_jakhad18
  subscribers_2026_11_16: 84600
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
entity_id: place:rahul_jakhad_city
type: City
name: Delhi / Gurugram
confidence: Likely
exact_address: UNKNOWN_NEVER_COLLECT
```

## 3. Triples - Knowledge Graph (Subject | Predicate | Object | Confidence | Source | Date)

```text
creator:rahul_jakhad | HAS_INSTAGRAM | @rahul_jakhad18 | Verified | Instagram profile | 2026-11-28
creator:rahul_jakhad | BELONGS_TO_TEAM | OpenAI | Verified | Roster | 2026-11-16
creator:rahul_jakhad | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:rahul_jakhad | LIVES_IN_CITY | Delhi / Gurugram | Likely | Bio + roster | 2026-11-28
creator:rahul_jakhad | CREATES_CATEGORY | Fashion | Likely | Verified content | 2026-11-28
creator:rahul_jakhad | HAS_BRAND_SAFETY_FLAG | Caution - PARTIAL - PARTIAL sample, see Section 6 | Likely | Checked sample | 2026-11-28
creator:rahul_jakhad | CREATES_CATEGORY | Fashion | Likely | Bio + content | 2026-11-28
creator:rahul_jakhad | HAS_PUBLIC_BIZ_EMAIL | rahuljakhad88797@gmail.com | Verified | Public bio | 2026-11-28
creator:rahul_jakhad | HAS_LIKELY_BRAND_DEMO | The Man Company / Axe | Likely | Highlight ads + feed fragrance demos, no disclosure found | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_189_rahul_jakhad",
  "name": "Rahul Jakhad",
  "stage_names": ["Rahul Jakhad"],
  "handles": {"instagram": "rahul_jakhad18", "youtube": "@rahul_jakhad18"},
  "team": "OpenAI",
  "roster_type": "Exclusive",
  "city": {"value": "Delhi / Gurugram", "confidence": "Likely"},
  "categories": ["Fashion", "Lifestyle", "Skincare", "Fragrance"],
  "tags": ["Fashion", "Lifestyle", "Skincare", "Fragrance", "Perfume", "Grooming", "Delhi", "Gurgaon"],
  "public_biz_email": "rahuljakhad88797@gmail.com",
  "paid_brand_deals_last_30_ig_verified_A": 0,
  "likely_brand_demos_last_30_B": 2,
  "not_sponsored_last_30_C": 1,
  "brand_safety": "Caution - PARTIAL",
  "unknown_fields": ["exact_dob", "gender_pronouns", "relationship", "rates", "audience_demographics"]
}
```

## 4. LAST 30 COLLABORATIONS - Full Audit

### 4A. Method + Counts - PARTIAL
**Method:** meta_1p.fetch_posts for the roster Instagram handle, limit 50, since 2024-01-01, plus meta_1p.content_search and browser search. Fetch returned a truncated, mixed batch across authors and included Highlights/story items. Only feed posts (URLs /reel/ or /p/) are counted below. Highlights/story URLs are NOT counted as feed posts.
**Counts (feed posts actually returned, NOT a claimed full 30):** A = 0 Verified Paid, B = 2 Likely single-brand demo (no disclosure found - do NOT call verified paid), C = 1 Not Sponsored, Total checked = 3. A + B + C = 3. Match = YES for the checked set. PARTIAL - full Last 30 NOT verified.
**A definition:** #ad / paid partnership / sponsored / use code / discount code found in caption/disclosure returned by tools. No such disclosure was returned for any post in this batch, so A = 0 for every creator in 178-193. B posts are ad-style single-brand demos where paid status is NOT proven.

**Last 30 Instagram (checked feed subset) - DATE | URL | BRAND | TYPE:**
- 2026-11-24 | https://www.instagram.com/reel/DgHvf1WyGgm/ | Men's fragrance - brand not named in feed narrative (see Highlights: Man Company / Axe) | B
- 2026-11-23 | https://www.instagram.com/reel/DgFYGGGynzn/ | Men's fragrance - brand not named in feed narrative | B
- 2026-11-23 | https://www.instagram.com/reel/DgEso8_y0jM/ | NONE FOUND - mall walk | C
### 4B. Brand History - Last 30 + Historical
| Brand / Venue | Window | Evidence | Type |
|---|---|---|---|
| The Man Company | Highlight 2026-11-25 (not feed) | Black Eau de Toilette ad-style | B |
| Axe | Highlight 2026-11-24 (not feed) | Midnight Oak Eau de Parfum ad-style | B |
| Men's fragrance (feed) | Feed 2026-11-24 + 2026-11-23 | Fragrance ad-style reels, brand not named in narrative | B |
**Historical Paid outside Last 30:** No verified paid deal found outside the checked Last-30 subset, except where a row above explicitly says Historical. Do NOT treat B rows as verified paid history.

### 4C. Creator Collabs
Creator-collab names are only listed where a co-author / tagged creator appeared in fetch or content_search for this creator. Otherwise UNKNOWN - not invented.

### 4D. Organic Mentions - NOT Paid - Do NOT pitch as past brand work
Organic mentions: mall / lifestyle clips without a named brand are C. No other product brand verified.

## 5. Content DNA - For Chatbot Retrieval

- Fashion / lifestyle / skincare / fragrance: men's fragrance ad-style reels, mall / lifestyle clips. Bio: Fashion | Lifestyle | Skincare, Delhi - Gurgaon.
- Highlights (NOT counted in feed audit) contain two fragrance ads: The Man Company Black Eau de Toilette (2026-11-25 Highlight) and Axe Midnight Oak Eau de Parfum (2026-11-24 Highlight) - strongest brand evidence, but Highlights are not feed posts and no disclosure was returned, so they remain B, not A.

## 6. Brand Safety - Structured

```yaml
brand_safety: Caution - PARTIAL
flags:
  - note: "Caution - PARTIAL: 2026-11-23 feed reel narrative describes walking through a mall frequently turning to look at women - gaze / objectification tone flag for brands. No hate / violent / political / alcohol / betting / piracy found in checked summaries."
controversies_found: NONE in checked searches - absence in search is NOT proof of zero
apologies_found: NONE found
assessment: PARTIAL - based only on the feed subset + content_search summaries checked 2026-11-28. If no content could be verified, this would be UNKNOWN - CANNOT ASSESS. Where content WAS verified, flags above apply to that sample only.
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| KL Rahul / Metaman | REJECTED | Browser search rahul_jakhad18 fragrance | Results about cricketer KL Rahul investing in Metaman - REJECTED, different Rahul. Do NOT attribute. |
| Socialveins akki_choudhary known as rahul_jakhad18 | REJECTED | Browser search | That listing conflates two handles - REJECTED as unreliable for this creator. |
| Man Company / Axe | PARTIAL | Highlight narratives | Ad-style fragrance promos in Highlights, no disclosure returned - B, not A. Exact feed-to-brand mapping NOT confirmed from feed captions. |
| Exact DOB | UNKNOWN | Bio + content_search + browser search | Not publicly stated by creator. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated by creator. Roster gender column is internal, not a public statement, and is NOT copied as fact. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated by creator. |
| Audience demographics | UNKNOWN | Comment read + profiles | No age/gender/city split in sources checked. |
| Rates / Availability | UNKNOWN | Bio + descriptions | No rate card published in checked sources. |
| TikTok / Snapchat / X handles | UNKNOWN | Bio + search | Not found in checked sources. |
| Full Last 30 IG audit | PARTIAL | fetch_posts limit 50 since 2024-01-01 | Fetch returned truncated mixed batch + Highlights; only feed subset counted above. |
| YouTube Last 30 paid audit | PARTIAL | Roster + bio + search | Full YouTube descriptions not scraped in this batch. |

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Rahul Jakhad worked with any brand before? A: 2 Likely (B) fragrance demos in feed subset + 2 fragrance ads in Highlights (Man Company, Axe); paid status NOT verified. No Verified Paid (A).
- Q: What is he best for? A: Men's fragrance / grooming, fashion-lifestyle.
- Q: Where is he based? A: Delhi / Gurgaon - Likely, bio + roster (Gurugram).
- Q: How to contact? A: Public biz email in bio (rahuljakhad88797@gmail.com - note this differs from roster email; bio version is the public one).

## 9. Audit + Counts

- Instagram fetch: PARTIAL, feed checked = 3, A = 0, B = 2, C = 1, Total = 3, Match = YES for checked set.
- Full Last 30: NOT VERIFIED - PARTIAL only, see Section 4A.
- COUNT_MISMATCH_FLAG: NONE for checked set. FLAG: fetch truncated / Highlights mixed in - do NOT claim 30.
- Roster vs live: IG 219,341 vs ~220,000 profile fetch - consistent. YT roster 84,600 - live not rechecked.
- Missing / UNKNOWN list: See Section 7.

## 10. Sources

- Roster baseline 2026-11-16.
- Instagram profile fetch 2026-11-28 - bio, ~220K followers, 320 posts, verified.
- fetch_posts PARTIAL - 3 feed posts + 2 Highlight ads returned.
- Browser search - KL Rahul / Metaman results rejected as different person.

---
# END OF FILE - This file is the single source of truth for Creator 189 for chatbot ingestion.
