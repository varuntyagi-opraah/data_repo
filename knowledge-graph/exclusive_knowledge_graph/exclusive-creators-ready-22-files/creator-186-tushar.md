---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 186
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_186_tushar
id: creator_186_tushar
type: creator
name: Tushar
stage_names: ["Tushar Narula"]
handles:
  instagram: "@tusharnarulaaaaa"
  youtube: "UNKNOWN"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: OpenAI
  location_roster: New Delhi
  instagram_followers_roster_2026_11_16: 17166
  youtube_subscribers_roster_2026_11_16: UNKNOWN
  management: Independent
current_metrics_checked_2026_11_28:
  instagram_followers: 18000
  instagram_bio: "walk it like you own it. | Checkout - @krimayabyshivinarula | Managed by: @opraah.in"
confidence_policy: "Verified = roster or own post/profile. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 186 - Tushar - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_186_tushar | Verified | roster | 2026-11-16 |
| real_name | Tushar | Verified | roster | 2026-11-16 |
| stage_name | Tushar Narula | Likely | Instagram profile / bio | 2026-11-28 |
| instagram_handle | @tusharnarulaaaaa | Verified | Instagram profile | 2026-11-28 |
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
| secondary_categories | Lifestyle, Wedding / Festive | Likely | Verified content | 2026-11-28 |
| manager | @opraahfx / @opraah.in where stated in bio, else UNKNOWN | Likely | Bio where present | 2026-11-28 |
| public_biz_email | ON_FILE_INTERNAL_ONLY | Unknown | Roster only / not in public bio - do not publish | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | No flags in checked sample - PARTIAL | Likely | See Section 6 - PARTIAL sample only | 2026-11-28 |
| roster_category | (blank in roster) | Verified | roster | 2026-11-16 |
## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:tushar
type: Creator
name: Tushar
aliases: [Tushar Narula]
handles:
  instagram: tusharnarulaaaaa
  youtube: UNKNOWN
team: OpenAI
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: tusharnarulaaaaa
  followers_2026_11_16: 17166
  followers_2026_11_28: 18000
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
entity_id: place:tushar_city
type: City
name: New Delhi
confidence: Likely
exact_address: UNKNOWN_NEVER_COLLECT
```
### 2.5 Linked Brand Entities (Bio-linked, NOT verified paid)
```yaml
- entity_id: org:krimayabyshivinarula
  type: Brand
  handle: krimayabyshivinarula
  relationship_to_creator: LINKED_IN_BIO_Checkout - family-linked brand in bio, NOT verified as paid deal
```
## 3. Triples - Knowledge Graph (Subject | Predicate | Object | Confidence | Source | Date)

```text
creator:tushar | HAS_INSTAGRAM | @tusharnarulaaaaa | Verified | Instagram profile | 2026-11-28
creator:tushar | BELONGS_TO_TEAM | OpenAI | Verified | Roster | 2026-11-16
creator:tushar | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:tushar | LIVES_IN_CITY | New Delhi | Likely | Bio + roster | 2026-11-28
creator:tushar | CREATES_CATEGORY | Fashion | Likely | Verified content | 2026-11-28
creator:tushar | HAS_BRAND_SAFETY_FLAG | No flags in checked sample - PARTIAL - PARTIAL sample, see Section 6 | Likely | Checked sample | 2026-11-28
creator:tushar | CREATES_CATEGORY | Fashion | Likely | Content | 2026-11-28
creator:tushar | HAS_LIKELY_BRAND_DEMO | Headmaster / Lenskart / Denver Labs / Neeman's / Zoba / Zora | Likely | Single-brand demos, no disclosure found | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_186_tushar",
  "name": "Tushar",
  "stage_names": ["Tushar Narula"],
  "handles": {"instagram": "tusharnarulaaaaa", "youtube": "UNKNOWN"},
  "team": "OpenAI",
  "roster_type": "Exclusive",
  "city": {"value": "New Delhi", "confidence": "Likely"},
  "categories": ["Fashion", "Lifestyle", "Wedding / Festive"],
  "tags": ["Fashion", "Lifestyle", "Menswear", "Wedding", "Sherwani", "Jackets", "Delhi"],
  "public_biz_email": "ON_FILE_INTERNAL_ONLY",
  "paid_brand_deals_last_30_ig_verified_A": 0,
  "likely_brand_demos_last_30_B": 6,
  "not_sponsored_last_30_C": 14,
  "brand_safety": "No flags in checked sample - PARTIAL",
  "unknown_fields": ["exact_dob", "gender_pronouns", "relationship", "rates", "audience_demographics"]
}
```

## 4. LAST 30 COLLABORATIONS - Full Audit

### 4A. Method + Counts - PARTIAL
**Method:** meta_1p.fetch_posts for the roster Instagram handle, limit 50, since 2024-01-01, plus meta_1p.content_search and browser search. Fetch returned a truncated, mixed batch across authors and included Highlights/story items. Only feed posts (URLs /reel/ or /p/) are counted below. Highlights/story URLs are NOT counted as feed posts.
**Counts (feed posts actually returned, NOT a claimed full 30):** A = 0 Verified Paid, B = 6 Likely single-brand demo (no disclosure found - do NOT call verified paid), C = 14 Not Sponsored, Total checked = 20. A + B + C = 20. Match = YES for the checked set. PARTIAL - full Last 30 NOT verified.
**A definition:** #ad / paid partnership / sponsored / use code / discount code found in caption/disclosure returned by tools. No such disclosure was returned for any post in this batch, so A = 0 for every creator in 178-193. B posts are ad-style single-brand demos where paid status is NOT proven.

**Last 30 Instagram (checked feed subset) - DATE | URL | BRAND | TYPE:**
- 2026-11-26 | https://www.instagram.com/reel/DgNNQdGPpM9/ | NONE FOUND - hoodie lookbook | C
- 2026-11-25 | https://www.instagram.com/reel/DgKlUhKvKt4/ | NONE FOUND - sherwani | C
- 2026-11-24 | https://www.instagram.com/reel/DgIP3AGvxt_/ | ZOBA HOMME DELHI | ASSAM - garment bag / blazer | B
- 2026-11-23 | https://www.instagram.com/reel/DgExPSHPwas/ | Headmaster Anti-Dandruff Shampoo | B
- 2026-11-22 | https://www.instagram.com/reel/DgDZ5FJvYYC/ | NONE FOUND - Which one? outfits | C
- 2026-11-22 | https://www.instagram.com/reel/DgCBScOPKTr/ | NONE FOUND - night alley | C
- 2026-11-20 | https://www.instagram.com/reel/Df90InrPRr1/ | NONE FOUND - brother's wedding performance | C
- 2026-11-20 | https://www.instagram.com/reel/Df9s9ESIlIn/ | Lenskart - eyewear store visit | B
- 2026-11-19 | https://www.instagram.com/reel/Df7fQHZvDZV/ | NONE FOUND - suit | C
- 2026-11-19 | https://www.instagram.com/reel/Df7KzQRoBIw/ | Denver Labs - upcoming fragrance collection | B
- 2026-11-19 | https://www.instagram.com/reel/Df7FeyRP2Qk/ | NONE FOUND - wedding outfits | C
- 2026-11-19 | https://www.instagram.com/reel/Df6nC9Jv0M4/ | ZORA - blazer on hanger | B
- 2026-11-19 | https://www.instagram.com/reel/Df6l8skv80c/ | NONE FOUND - leather bomber | C
- 2026-11-18 | https://www.instagram.com/reel/Df4y8BkPOte/ | NONE FOUND - Indo-Western | C
- 2026-11-18 | https://www.instagram.com/reel/Df4dF8zvDiB/ | NONE FOUND - blazer | C
- 2026-11-17 | https://www.instagram.com/reel/Df1y0-RveXn/ | NONE FOUND - winter jackets | C
- 2026-11-16 | https://www.instagram.com/reel/Dfy026tP4Bn/ | NONE FOUND - bottoms / first impression | C
- 2026-11-15 | https://www.instagram.com/reel/DfvSkGZSrAr/ | NONE FOUND - jacket rotation | C
- 2026-11-15 | https://www.instagram.com/reel/DfvFGX9S6Ea/ | NONE FOUND - jacket try-on | C
- 2026-11-14 | https://www.instagram.com/reel/DfuP-bcIEj8/ | Neeman's - shoes | B
### 4B. Brand History - Last 30 + Historical
| Brand / Venue | Window | Evidence | Type |
|---|---|---|---|
| ZOBA HOMME | Checked subset 2026-11-24 | Single-brand garment-bag / blazer demo | B |
| Headmaster | Checked subset 2026-11-23 | Anti-dandruff shampoo demo | B |
| Lenskart | Checked subset 2026-11-20 | Eyewear store visit | B |
| Denver Labs | Checked subset 2026-11-19 | Fragrance collection promo | B |
| ZORA | Checked subset 2026-11-19 | Blazer demo | B |
| Neeman's | Checked subset 2026-11-14 | Shoes demo | B |
| Krimaya by Shivi Narula | Bio + content_search | Bio-linked brand promotion | B at most - NOT verified paid |
**Historical Paid outside Last 30:** No verified paid deal found outside the checked Last-30 subset, except where a row above explicitly says Historical. Do NOT treat B rows as verified paid history.

### 4C. Creator Collabs
Creator-collab names are only listed where a co-author / tagged creator appeared in fetch or content_search for this creator. Otherwise UNKNOWN - not invented.

### 4D. Organic Mentions - NOT Paid - Do NOT pitch as past brand work
Organic mentions: jacket / outfit posts without a named brand are C. No other product brand verified.

## 5. Content DNA - For Chatbot Retrieval

- Men's fashion: jacket rotation / try-on, winter outerwear, sherwani + wedding-season outfits, GRWM / lookbook reels. Bio links @krimayabyshivinarula - a linked brand in bio, not a verified paid deal.
- Single-brand demos are frequent in this subset (6 B) - that pattern is itself a signal for brands, but B is NOT verified paid.

## 6. Brand Safety - Structured

```yaml
brand_safety: No flags in checked sample - PARTIAL
flags:
  - note: "No flags in checked sample. Shampoo / fragrance claims in B reels are product claims by the creator in content summaries - brands should verify claims/compliance separately."
controversies_found: NONE in checked searches - absence in search is NOT proof of zero
apologies_found: NONE found
assessment: PARTIAL - based only on the feed subset + content_search summaries checked 2026-11-28. If no content could be verified, this would be UNKNOWN - CANNOT ASSESS. Where content WAS verified, flags above apply to that sample only.
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Krimaya by Shivi Narula | PARTIAL | Bio Checkout - @krimayabyshivinarula + content_search: a reel promoting @krimayabyshivinarula | Bio-linked / family-linked brand promotion - do NOT call it a third-party paid deal without disclosure evidence. |
| Brand deals | PARTIAL | Fetch | 6 B demos, 0 A. No disclosure found. |
| Exact DOB | UNKNOWN | Bio + content_search + browser search | Not publicly stated by creator. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated by creator. Roster gender column is internal, not a public statement, and is NOT copied as fact. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated by creator. |
| Audience demographics | UNKNOWN | Comment read + profiles | No age/gender/city split in sources checked. |
| Rates / Availability | UNKNOWN | Bio + descriptions | No rate card published in checked sources. |
| TikTok / Snapchat / X handles | UNKNOWN | Bio + search | Not found in checked sources. |
| Full Last 30 IG audit | PARTIAL | fetch_posts limit 50 since 2024-01-01 | Fetch returned truncated mixed batch + Highlights; only feed subset counted above. |
| YouTube Last 30 paid audit | PARTIAL | Roster + bio + search | Full YouTube descriptions not scraped in this batch. |

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Tushar worked with any brand before? A: 6 Likely (B) single-brand demos in checked subset (Zoba, Headmaster, Lenskart, Denver Labs, Zora, Neeman's); paid status NOT verified. No Verified Paid (A).
- Q: What is he best for? A: Men's fashion / wedding-season menswear, jacket / outerwear try-ons.
- Q: Where is he based? A: New Delhi - Likely, roster. Bio gives no city.
- Q: How to contact? A: Managed by @opraah.in in bio; no public biz email in bio.

## 9. Audit + Counts

- Instagram fetch: PARTIAL, feed checked = 20, A = 0, B = 6, C = 14, Total = 20, Match = YES for checked set.
- Full Last 30: NOT VERIFIED - PARTIAL only, see Section 4A.
- COUNT_MISMATCH_FLAG: NONE for checked set. FLAG: fetch truncated / Highlights mixed in - do NOT claim 30.
- Roster vs live: IG 17,166 vs ~18,000 profile fetch - broadly consistent.
- Missing / UNKNOWN list: See Section 7.

## 10. Sources

- Roster baseline 2026-11-16.
- Instagram profile fetch 2026-11-28 - bio, ~18K followers, 220 posts.
- fetch_posts PARTIAL - 20 feed posts returned.
- content_search - Krimaya promotion reel, fashion summaries.

---
# END OF FILE - This file is the single source of truth for Creator 186 for chatbot ingestion.
