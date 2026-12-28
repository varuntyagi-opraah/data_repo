---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 187
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_187_saurav_narula
id: creator_187_saurav_narula
type: creator
name: Saurav Narula
stage_names: ["Saurav Narula"]
handles:
  instagram: "@_saurav27"
  youtube: "UNKNOWN"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: OpenAI
  location_roster: New Delhi
  instagram_followers_roster_2026_11_16: 11525
  youtube_subscribers_roster_2026_11_16: UNKNOWN
  management: Independent
current_metrics_checked_2026_11_28:
  instagram_followers: 12000
  instagram_bio: "Crafting Content. | Fashion | Lifestyle | DM for PR/Collaborations | Sauravnarula21@gmail.com"
confidence_policy: "Verified = roster or own post/profile. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 187 - Saurav Narula - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_187_saurav_narula | Verified | roster | 2026-11-16 |
| real_name | Saurav Narula | Verified | roster | 2026-11-16 |
| stage_name | Saurav Narula | Likely | Instagram profile / bio | 2026-11-28 |
| instagram_handle | @_saurav27 | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | UNKNOWN | Unknown | No YouTube in roster | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | OpenAI | Verified | roster | 2026-11-16 |
| current_city | New Delhi | Likely | Bio + roster (city-level only) | 2026-11-28 |
| hometown | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| languages | UNKNOWN | Unknown | Not verified from checked sample alone | 2026-11-28 |
| primary_category | Fashion | Likely | Verified content + roster category | 2026-11-28 |
| secondary_categories | Lifestyle, Beauty / Grooming | Likely | Verified content | 2026-11-28 |
| manager | @opraahfx / @opraah.in where stated in bio, else UNKNOWN | Likely | Bio where present | 2026-11-28 |
| public_biz_email | Sauravnarula21@gmail.com | Verified | Public Instagram bio | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | Caution - PARTIAL | Likely | See Section 6 - PARTIAL sample only | 2026-11-28 |
| roster_category | Fashion, Lifestyle | Verified | roster | 2026-11-16 |
## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:saurav_narula
type: Creator
name: Saurav Narula
aliases: [Saurav Narula]
handles:
  instagram: _saurav27
  youtube: UNKNOWN
team: OpenAI
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: _saurav27
  followers_2026_11_16: 11525
  followers_2026_11_28: 12000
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
entity_id: place:saurav_narula_city
type: City
name: New Delhi
confidence: Likely
exact_address: UNKNOWN_NEVER_COLLECT
```

## 3. Triples - Knowledge Graph (Subject | Predicate | Object | Confidence | Source | Date)

```text
creator:saurav_narula | HAS_INSTAGRAM | @_saurav27 | Verified | Instagram profile | 2026-11-28
creator:saurav_narula | BELONGS_TO_TEAM | OpenAI | Verified | Roster | 2026-11-16
creator:saurav_narula | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:saurav_narula | LIVES_IN_CITY | New Delhi | Likely | Bio + roster | 2026-11-28
creator:saurav_narula | CREATES_CATEGORY | Fashion | Likely | Verified content | 2026-11-28
creator:saurav_narula | HAS_BRAND_SAFETY_FLAG | Caution - PARTIAL - PARTIAL sample, see Section 6 | Likely | Checked sample | 2026-11-28
creator:saurav_narula | CREATES_CATEGORY | Fashion | Likely | Bio + content | 2026-11-28
creator:saurav_narula | HAS_PUBLIC_BIZ_EMAIL | Sauravnarula21@gmail.com | Verified | Public bio | 2026-11-28
creator:saurav_narula | HAS_LIKELY_BRAND_DEMO | DENCE / Rare Rabbit / Souled Store / Lenskart / XYXX | Likely | Single-brand demos, no disclosure found | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_187_saurav_narula",
  "name": "Saurav Narula",
  "stage_names": ["Saurav Narula"],
  "handles": {"instagram": "_saurav27", "youtube": "UNKNOWN"},
  "team": "OpenAI",
  "roster_type": "Exclusive",
  "city": {"value": "New Delhi", "confidence": "Likely"},
  "categories": ["Fashion", "Lifestyle", "Beauty / Grooming"],
  "tags": ["Fashion", "Menswear", "Grooming", "Lifestyle", "GRWM", "Delhi"],
  "public_biz_email": "Sauravnarula21@gmail.com",
  "paid_brand_deals_last_30_ig_verified_A": 0,
  "likely_brand_demos_last_30_B": 5,
  "not_sponsored_last_30_C": 4,
  "brand_safety": "Caution - PARTIAL",
  "unknown_fields": ["exact_dob", "gender_pronouns", "relationship", "rates", "audience_demographics"]
}
```

## 4. LAST 30 COLLABORATIONS - Full Audit

### 4A. Method + Counts - PARTIAL
**Method:** meta_1p.fetch_posts for the roster Instagram handle, limit 50, since 2024-01-01, plus meta_1p.content_search and browser search. Fetch returned a truncated, mixed batch across authors and included Highlights/story items. Only feed posts (URLs /reel/ or /p/) are counted below. Highlights/story URLs are NOT counted as feed posts.
**Counts (feed posts actually returned, NOT a claimed full 30):** A = 0 Verified Paid, B = 5 Likely single-brand demo (no disclosure found - do NOT call verified paid), C = 4 Not Sponsored, Total checked = 9. A + B + C = 9. Match = YES for the checked set. PARTIAL - full Last 30 NOT verified.
**A definition:** #ad / paid partnership / sponsored / use code / discount code found in caption/disclosure returned by tools. No such disclosure was returned for any post in this batch, so A = 0 for every creator in 178-193. B posts are ad-style single-brand demos where paid status is NOT proven.

**Last 30 Instagram (checked feed subset) - DATE | URL | BRAND | TYPE:**
- 2026-11-27 | https://www.instagram.com/reel/DgP5QUhplNL/ | DENCE Golden Oudh Creme Body Wash | B
- 2026-11-27 | https://www.instagram.com/reel/DgPlcvDpchy/ | NONE FOUND - military crop jacket styling | C
- 2026-11-24 | https://www.instagram.com/reel/DgIE513pwTR/ | Rare Rabbit - Black Friday Sale | B
- 2026-11-23 | https://www.instagram.com/reel/DgFafXdTKdI/ | The Souled Store - Spider-Man collection | B
- 2026-11-21 | https://www.instagram.com/reel/DgAqMAnTtv0/ | NONE FOUND - denim jacket look | C
- 2026-11-18 | https://www.instagram.com/reel/Df4qFgmzwpt/ | Lenskart - eyewear store | B
- 2026-11-18 | https://www.instagram.com/reel/Df4Zqq_zgG0/ | NONE FOUND - cropped jacket | C
- 2026-11-13 | https://www.instagram.com/reel/DfrqMYcJXwH/ | XYXX - underwear testimonial | B
- 2026-11-13 | https://www.instagram.com/reel/DfrkA_qJDOc/ | Zara - bought jacket (organic mention) | C
### 4B. Brand History - Last 30 + Historical
| Brand / Venue | Window | Evidence | Type |
|---|---|---|---|
| DENCE | Checked subset 2026-11-27 | Golden Oudh body wash ad-style GRWM, Amazon CTA | B |
| Rare Rabbit | Checked subset 2026-11-24 | Black Friday Sale promo | B |
| The Souled Store | Checked subset 2026-11-23 | Spider-Man collection promo | B |
| Lenskart | Checked subset 2026-11-18 | Eyewear store promo | B |
| XYXX | Checked subset 2026-11-13 | Underwear testimonial | B |
**Historical Paid outside Last 30:** No verified paid deal found outside the checked Last-30 subset, except where a row above explicitly says Historical. Do NOT treat B rows as verified paid history.

### 4C. Creator Collabs
Creator-collab names are only listed where a co-author / tagged creator appeared in fetch or content_search for this creator. Otherwise UNKNOWN - not invented.

### 4D. Organic Mentions - NOT Paid - Do NOT pitch as past brand work
Organic mentions: Zara jacket in 2026-11-13 post is stated as bought by creator - C, organic, not a deal. Jacket styling posts without a named brand are C.

## 5. Content DNA - For Chatbot Retrieval

- Men's fashion + grooming: GRWM, jacket styling / comment for link fashion reels, grooming / body-wash ad-style reel, sale promos. Bio: Crafting Content. Fashion | Lifestyle. DM for PR/Collaborations.
- Highest B-count in this batch (5 B in 9 feed posts) - pattern is notable, but B is NOT verified paid.

## 6. Brand Safety - Structured

```yaml
brand_safety: Caution - PARTIAL
flags:
  - note: "Caution - PARTIAL: DENCE reel on 2026-11-27 shows shower / shirtless back footage in a body-wash ad-style video. Main tone flag for family / conservative brands. No hate / violent / political / alcohol / betting / piracy found. Product claims (e.g. 5% antioxidant complex) are creator content claims - verify compliance separately."
controversies_found: NONE in checked searches - absence in search is NOT proof of zero
apologies_found: NONE found
assessment: PARTIAL - based only on the feed subset + content_search summaries checked 2026-11-28. If no content could be verified, this would be UNKNOWN - CANNOT ASSESS. Where content WAS verified, flags above apply to that sample only.
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Brand deals | PARTIAL | Fetch + view_posts | 5 B demos, 0 A. DENCE reel viewed directly - ad-style, CTA Grab yours NOW on Amazon, but no #ad / paid-partnership caption was returned by tools, so B not A. |
| Lenskart / John Jacobs / Meller | PARTIAL | Highlight captions | Highlights tagged @lenskart @johnjacobseyewear @meller - Highlights are NOT counted in feed audit, and tagging alone is not paid proof. |
| Exact DOB | UNKNOWN | Bio + content_search + browser search | Not publicly stated by creator. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated by creator. Roster gender column is internal, not a public statement, and is NOT copied as fact. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated by creator. |
| Audience demographics | UNKNOWN | Comment read + profiles | No age/gender/city split in sources checked. |
| Rates / Availability | UNKNOWN | Bio + descriptions | No rate card published in checked sources. |
| TikTok / Snapchat / X handles | UNKNOWN | Bio + search | Not found in checked sources. |
| Full Last 30 IG audit | PARTIAL | fetch_posts limit 50 since 2024-01-01 | Fetch returned truncated mixed batch + Highlights; only feed subset counted above. |
| YouTube Last 30 paid audit | PARTIAL | Roster + bio + search | Full YouTube descriptions not scraped in this batch. |

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Saurav worked with any brand before? A: 5 Likely (B) demos in checked subset (DENCE, Rare Rabbit, Souled Store, Lenskart, XYXX); paid status NOT verified. No Verified Paid (A).
- Q: What is he best for? A: Men's fashion / grooming GRWM + sale / product-demo reels.
- Q: Where is he based? A: New Delhi - Likely, roster. Bio gives no city.
- Q: How to contact? A: Public biz email in bio + DM for PR/Collabs.

## 9. Audit + Counts

- Instagram fetch: PARTIAL, feed checked = 9, A = 0, B = 5, C = 4, Total = 9, Match = YES for checked set.
- Full Last 30: NOT VERIFIED - PARTIAL only, see Section 4A.
- COUNT_MISMATCH_FLAG: NONE for checked set. FLAG: fetch truncated / Highlights mixed in - do NOT claim 30.
- Roster vs live: IG 11,525 vs ~12,000 profile fetch - consistent.
- Missing / UNKNOWN list: See Section 7.

## 10. Sources

- Roster baseline 2026-11-16.
- Instagram profile fetch 2026-11-28 - bio, ~12K followers, 440 posts, verified.
- fetch_posts PARTIAL - 9 feed posts + Highlights returned.
- view_posts 2026-11-28 - DENCE reel viewed, ad-style, no disclosure returned.

---
# END OF FILE - This file is the single source of truth for Creator 187 for chatbot ingestion.
