---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 184
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_184_yashika_malhotra
id: creator_184_yashika_malhotra
type: creator
name: Yashika malhotra
stage_names: ["Yashika Malhotra"]
handles:
  instagram: "@yashikamalhotra_"
  youtube: "UNKNOWN"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: OpenAI
  location_roster: Delhi
  instagram_followers_roster_2026_11_16: 26215
  youtube_subscribers_roster_2026_11_16: UNKNOWN
  management: Independent
current_metrics_checked_2026_11_28:
  instagram_followers: 26000
  instagram_bio: "God's child | Delhi | snap: m-yashika | Management: @opraahfx"
confidence_policy: "Verified = roster or own post/profile. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 184 - Yashika malhotra - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_184_yashika_malhotra | Verified | roster | 2026-11-16 |
| real_name | Yashika malhotra | Verified | roster | 2026-11-16 |
| stage_name | Yashika Malhotra | Likely | Instagram profile / bio | 2026-11-28 |
| instagram_handle | @yashikamalhotra_ | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | UNKNOWN | Unknown | No YouTube in roster | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | OpenAI | Verified | roster | 2026-11-16 |
| current_city | Delhi | Likely | Bio + roster (city-level only) | 2026-11-28 |
| hometown | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| languages | UNKNOWN | Unknown | Not verified from checked sample alone | 2026-11-28 |
| primary_category | Lifestyle | Likely | Verified content + roster category | 2026-11-28 |
| secondary_categories | Fashion, Wedding / Festive | Likely | Verified content | 2026-11-28 |
| manager | @opraahfx / @opraah.in where stated in bio, else UNKNOWN | Likely | Bio where present | 2026-11-28 |
| public_biz_email | ON_FILE_INTERNAL_ONLY | Unknown | Roster only / not in public bio - do not publish | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | No flags in checked sample - PARTIAL | Likely | See Section 6 - PARTIAL sample only | 2026-11-28 |
| roster_category | (blank in roster) | Verified | roster | 2026-11-16 |
## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:yashika_malhotra
type: Creator
name: Yashika malhotra
aliases: [Yashika Malhotra]
handles:
  instagram: yashikamalhotra_
  youtube: UNKNOWN
team: OpenAI
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: yashikamalhotra_
  followers_2026_11_16: 26215
  followers_2026_11_28: 26000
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
entity_id: place:yashika_malhotra_city
type: City
name: Delhi
confidence: Likely
exact_address: UNKNOWN_NEVER_COLLECT
```

## 3. Triples - Knowledge Graph (Subject | Predicate | Object | Confidence | Source | Date)

```text
creator:yashika_malhotra | HAS_INSTAGRAM | @yashikamalhotra_ | Verified | Instagram profile | 2026-11-28
creator:yashika_malhotra | BELONGS_TO_TEAM | OpenAI | Verified | Roster | 2026-11-16
creator:yashika_malhotra | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:yashika_malhotra | LIVES_IN_CITY | Delhi | Likely | Bio + roster | 2026-11-28
creator:yashika_malhotra | CREATES_CATEGORY | Lifestyle | Likely | Verified content | 2026-11-28
creator:yashika_malhotra | HAS_BRAND_SAFETY_FLAG | No flags in checked sample - PARTIAL - PARTIAL sample, see Section 6 | Likely | Checked sample | 2026-11-28
creator:yashika_malhotra | CREATES_CATEGORY | Lifestyle | Likely | Content | 2026-11-28
creator:yashika_malhotra | CREATES_CATEGORY | Fashion | Likely | Festive fashion content | 2026-11-28
creator:yashika_malhotra | HAS_PAID_BRAND_DEAL | NONE_VERIFIED_IN_CHECKED_SUBSET | Likely | See Section 4 | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_184_yashika_malhotra",
  "name": "Yashika malhotra",
  "stage_names": ["Yashika Malhotra"],
  "handles": {"instagram": "yashikamalhotra_", "youtube": "UNKNOWN"},
  "team": "OpenAI",
  "roster_type": "Exclusive",
  "city": {"value": "Delhi", "confidence": "Likely"},
  "categories": ["Lifestyle", "Fashion", "Wedding / Festive"],
  "tags": ["Lifestyle", "Fashion", "Festive", "Wedding", "Lehenga", "Delhi", "Dance"],
  "public_biz_email": "ON_FILE_INTERNAL_ONLY",
  "paid_brand_deals_last_30_ig_verified_A": 0,
  "likely_brand_demos_last_30_B": 0,
  "not_sponsored_last_30_C": 10,
  "brand_safety": "No flags in checked sample - PARTIAL",
  "unknown_fields": ["exact_dob", "gender_pronouns", "relationship", "rates", "audience_demographics"]
}
```

## 4. LAST 30 COLLABORATIONS - Full Audit

### 4A. Method + Counts - PARTIAL
**Method:** meta_1p.fetch_posts for the roster Instagram handle, limit 50, since 2024-01-01, plus meta_1p.content_search and browser search. Fetch returned a truncated, mixed batch across authors and included Highlights/story items. Only feed posts (URLs /reel/ or /p/) are counted below. Highlights/story URLs are NOT counted as feed posts.
**Counts (feed posts actually returned, NOT a claimed full 30):** A = 0 Verified Paid, B = 0 Likely single-brand demo (no disclosure found - do NOT call verified paid), C = 10 Not Sponsored, Total checked = 10. A + B + C = 10. Match = YES for the checked set. PARTIAL - full Last 30 NOT verified.
**A definition:** #ad / paid partnership / sponsored / use code / discount code found in caption/disclosure returned by tools. No such disclosure was returned for any post in this batch, so A = 0 for every creator in 178-193. B posts are ad-style single-brand demos where paid status is NOT proven.

**Last 30 Instagram (checked feed subset) - DATE | URL | BRAND | TYPE:**
- 2026-11-28 | https://www.instagram.com/p/DgR39xREf4V/ | NONE FOUND - festive lehenga carousel | C
- 2026-11-27 | https://www.instagram.com/reel/DgPla3cNHr6/ | NONE FOUND - group dance | C
- 2026-11-25 | https://www.instagram.com/reel/DgKtZN-N_nR/ | NONE FOUND - hillside | C
- 2026-11-23 | https://www.instagram.com/reel/DgFDce5xz0c/ | NONE FOUND - transformation | C
- 2026-11-22 | https://www.instagram.com/reel/DgDXYR8txWu/ | NONE FOUND - couple dance at party | C
- 2026-11-21 | https://www.instagram.com/p/DgAD4e-mA31/ | NONE FOUND - festive fashion carousel | C
- 2026-11-19 | https://www.instagram.com/reel/Df5P7FNtpCW/ | NONE FOUND - hillside / ocean | C
- 2026-11-17 | https://www.instagram.com/p/Df1zGEDGJPD/ | NONE FOUND - evening gown carousel | C
- 2026-11-13 | https://www.instagram.com/reel/DfrX7hwNEzK/ | NONE FOUND - blouse | C
- 2026-11-07 | https://www.instagram.com/p/DfcHKltmGa4/ | NONE FOUND - pink traditional ensemble | C
### 4B. Brand History - Last 30 + Historical
| Brand / Venue | Window | Evidence | Type |
|---|---|---|---|
| NONE FOUND | Checked subset | No disclosure found | C |
**Historical Paid outside Last 30:** No verified paid deal found outside the checked Last-30 subset, except where a row above explicitly says Historical. Do NOT treat B rows as verified paid history.

### 4C. Creator Collabs
Creator-collab names are only listed where a co-author / tagged creator appeared in fetch or content_search for this creator. Otherwise UNKNOWN - not invented.

### 4D. Organic Mentions - NOT Paid - Do NOT pitch as past brand work
Organic mentions: clothing in festive posts is not a brand deal. No product brand verified.

## 5. Content DNA - For Chatbot Retrieval

- Lifestyle / festive fashion: lehenga + evening-gown carousels, wedding / sangeet dance reels, transformation / GRWM-style reels, scenic travel clips. Co-authored dance reel with @lakshay_gaurr and @unnatitomarrr on 2026-11-27 in fetch.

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
| Brand deals | UNKNOWN - not verified | Browser + fetch + content_search | No named paid deal found. |
| Snapchat | PARTIAL | Bio lists snap: m-yashika | Snapchat handle as stated in bio only; no Snapchat content verified here. |
| Exact DOB | UNKNOWN | Bio + content_search + browser search | Not publicly stated by creator. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated by creator. Roster gender column is internal, not a public statement, and is NOT copied as fact. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated by creator. |
| Audience demographics | UNKNOWN | Comment read + profiles | No age/gender/city split in sources checked. |
| Rates / Availability | UNKNOWN | Bio + descriptions | No rate card published in checked sources. |
| TikTok / Snapchat / X handles | UNKNOWN | Bio + search | Not found in checked sources. |
| Full Last 30 IG audit | PARTIAL | fetch_posts limit 50 since 2024-01-01 | Fetch returned truncated mixed batch + Highlights; only feed subset counted above. |
| YouTube Last 30 paid audit | PARTIAL | Roster + bio + search | Full YouTube descriptions not scraped in this batch. |

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Yashika worked with any brand before? A: No verified paid brand deal in checked subset.
- Q: What is she best for? A: Festive / wedding fashion, lifestyle + dance reels.
- Q: Where is she based? A: Delhi - Likely, bio + roster.
- Q: How to contact? A: Management @opraahfx in bio; no public biz email in bio.

## 9. Audit + Counts

- Instagram fetch: PARTIAL, feed checked = 10, A = 0, B = 0, C = 10, Total = 10, Match = YES for checked set.
- Full Last 30: NOT VERIFIED - PARTIAL only, see Section 4A.
- COUNT_MISMATCH_FLAG: NONE for checked set. FLAG: fetch truncated / Highlights mixed in - do NOT claim 30.
- Roster vs live: IG 26,215 vs ~26,000 profile fetch - consistent.
- Missing / UNKNOWN list: See Section 7.

## 10. Sources

- Roster baseline 2026-11-16.
- Instagram profile fetch 2026-11-28 - bio, ~26K followers, 140 posts.
- fetch_posts PARTIAL - 10 feed posts returned.

---
# END OF FILE - This file is the single source of truth for Creator 184 for chatbot ingestion.
