---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 185
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_185_vani_behl
id: creator_185_vani_behl
type: creator
name: Vani Behl
stage_names: ["Vani Behl"]
handles:
  instagram: "@vani.behl"
  youtube: "UNKNOWN"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: OpenAI
  location_roster: UNKNOWN
  instagram_followers_roster_2026_11_16: 36869
  youtube_subscribers_roster_2026_11_16: UNKNOWN
  management: Independent
current_metrics_checked_2026_11_28:
  instagram_followers: 38000
  instagram_bio: "sourire | @vanii_behl | vanibehl27@gmail.com | DM/mail for collaborations/ugc/shoots"
confidence_policy: "Verified = roster or own post/profile. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 185 - Vani Behl - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_185_vani_behl | Verified | roster | 2026-11-16 |
| real_name | Vani Behl | Verified | roster | 2026-11-16 |
| stage_name | Vani Behl | Likely | Instagram profile / bio | 2026-11-28 |
| instagram_handle | @vani.behl | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | UNKNOWN | Unknown | No YouTube in roster | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | OpenAI | Verified | roster | 2026-11-16 |
| current_city | UNKNOWN | Likely | Bio + roster (city-level only) | 2026-11-28 |
| hometown | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| languages | UNKNOWN | Unknown | Not verified from checked sample alone | 2026-11-28 |
| primary_category | Fashion | Likely | Verified content + roster category | 2026-11-28 |
| secondary_categories | Lifestyle, Beauty, Dance | Likely | Verified content | 2026-11-28 |
| manager | @opraahfx / @opraah.in where stated in bio, else UNKNOWN | Likely | Bio where present | 2026-11-28 |
| public_biz_email | vanibehl27@gmail.com | Verified | Public Instagram bio | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | No flags in checked sample - PARTIAL | Likely | See Section 6 - PARTIAL sample only | 2026-11-28 |
| roster_category | (blank in roster) | Verified | roster | 2026-11-16 |
| roster_location | (blank) | Verified | roster | 2026-11-16 |
## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:vani_behl
type: Creator
name: Vani Behl
aliases: [Vani Behl]
handles:
  instagram: vani.behl
  youtube: UNKNOWN
team: OpenAI
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: vani.behl
  followers_2026_11_16: 36869
  followers_2026_11_28: 38000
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
entity_id: place:vani_behl_city
type: City
name: UNKNOWN
confidence: Likely
exact_address: UNKNOWN_NEVER_COLLECT
```

## 3. Triples - Knowledge Graph (Subject | Predicate | Object | Confidence | Source | Date)

```text
creator:vani_behl | HAS_INSTAGRAM | @vani.behl | Verified | Instagram profile | 2026-11-28
creator:vani_behl | BELONGS_TO_TEAM | OpenAI | Verified | Roster | 2026-11-16
creator:vani_behl | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:vani_behl | LIVES_IN_CITY | UNKNOWN | Likely | Bio + roster | 2026-11-28
creator:vani_behl | CREATES_CATEGORY | Fashion | Likely | Verified content | 2026-11-28
creator:vani_behl | HAS_BRAND_SAFETY_FLAG | No flags in checked sample - PARTIAL - PARTIAL sample, see Section 6 | Likely | Checked sample | 2026-11-28
creator:vani_behl | CREATES_CATEGORY | Fashion | Likely | Content | 2026-11-28
creator:vani_behl | CREATES_CATEGORY | Dance | Likely | Dance reels | 2026-11-28
creator:vani_behl | HAS_PUBLIC_BIZ_EMAIL | vanibehl27@gmail.com | Verified | Public bio | 2026-11-28
creator:vani_behl | HAS_LIKELY_BRAND_DEMO | Aqualogica | Likely | Single-brand demo, no disclosure found | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_185_vani_behl",
  "name": "Vani Behl",
  "stage_names": ["Vani Behl"],
  "handles": {"instagram": "vani.behl", "youtube": "UNKNOWN"},
  "team": "OpenAI",
  "roster_type": "Exclusive",
  "city": {"value": "UNKNOWN", "confidence": "Likely"},
  "categories": ["Fashion", "Lifestyle", "Beauty", "Dance"],
  "tags": ["Fashion", "Lifestyle", "Dance", "Beauty", "Festive", "Lehenga", "UGC"],
  "public_biz_email": "vanibehl27@gmail.com",
  "paid_brand_deals_last_30_ig_verified_A": 0,
  "likely_brand_demos_last_30_B": 1,
  "not_sponsored_last_30_C": 18,
  "brand_safety": "No flags in checked sample - PARTIAL",
  "unknown_fields": ["exact_dob", "gender_pronouns", "relationship", "rates", "audience_demographics"]
}
```

## 4. LAST 30 COLLABORATIONS - Full Audit

### 4A. Method + Counts - PARTIAL
**Method:** meta_1p.fetch_posts for the roster Instagram handle, limit 50, since 2024-01-01, plus meta_1p.content_search and browser search. Fetch returned a truncated, mixed batch across authors and included Highlights/story items. Only feed posts (URLs /reel/ or /p/) are counted below. Highlights/story URLs are NOT counted as feed posts.
**Counts (feed posts actually returned, NOT a claimed full 30):** A = 0 Verified Paid, B = 1 Likely single-brand demo (no disclosure found - do NOT call verified paid), C = 18 Not Sponsored, Total checked = 19. A + B + C = 19. Match = YES for the checked set. PARTIAL - full Last 30 NOT verified.
**A definition:** #ad / paid partnership / sponsored / use code / discount code found in caption/disclosure returned by tools. No such disclosure was returned for any post in this batch, so A = 0 for every creator in 178-193. B posts are ad-style single-brand demos where paid status is NOT proven.

**Last 30 Instagram (checked feed subset) - DATE | URL | BRAND | TYPE:**
- 2026-11-27 | https://www.instagram.com/reel/DgP-x2QKlIS/ | NONE FOUND - gold lehenga | C
- 2026-11-25 | https://www.instagram.com/reel/DgK5WK0Kj3O/ | NONE FOUND - dance | C
- 2026-11-24 | https://www.instagram.com/reel/DgIdUHiKRXA/ | NONE FOUND - tic-tac-toe | C
- 2026-11-21 | https://www.instagram.com/reel/Df_oqdKqapD/ | NONE FOUND - gold traditional | C
- 2026-11-20 | https://www.instagram.com/reel/Df9Lz9QKHTG/ | NONE FOUND - dance | C
- 2026-11-20 | https://www.instagram.com/reel/Df7vFDNqjv3/ | NONE FOUND - dance | C
- 2026-11-18 | https://www.instagram.com/reel/Df4ls7SqHvq/ | NONE FOUND - travel montage | C
- 2026-11-17 | https://www.instagram.com/reel/Df2cf8PxSQD/ | Aqualogica - Refresh perfume body mists (3) | B
- 2026-11-16 | https://www.instagram.com/reel/Dfy80c3qoo3/ | NONE FOUND - gold traditional | C
- 2026-11-16 | https://www.instagram.com/reel/DfxhRmGyBz8/ | NONE FOUND - gold traditional | C
- 2026-11-14 | https://www.instagram.com/reel/Dfurnb6qiFI/ | NONE FOUND - selfie with friend | C
- 2026-11-14 | https://www.instagram.com/reel/Dft37-Uq23V/ | NONE FOUND - gold traditional | C
- 2026-11-12 | https://www.instagram.com/reel/DfpcrWIqoHa/ | NONE FOUND - salon | C
- 2026-11-12 | https://www.instagram.com/reel/DfoXsLpKYRA/ | NONE FOUND - salon hair | C
- 2026-11-10 | https://www.instagram.com/reel/Dfj8NpKKABB/ | NONE FOUND - saree | C
- 2026-11-10 | https://www.instagram.com/reel/DfjZjAQKpct/ | NONE FOUND - bridal wear | C
- 2026-11-08 | https://www.instagram.com/p/DffMHRYGpB-/ | NONE FOUND - fashion carousel | C
- 2026-11-08 | https://www.instagram.com/reel/DfeaPxTI22g/ | NONE FOUND - traditional outfit | C
- 2026-11-07 | https://www.instagram.com/reel/DfbfOJRKuzK/ | NONE FOUND - selfie | C
### 4B. Brand History - Last 30 + Historical
| Brand / Venue | Window | Evidence | Type |
|---|---|---|---|
| Aqualogica | Checked subset (2026-11-17) | Single-brand demo of 3 Refresh perfume body mists, no disclosure found | B - Likely, NOT verified paid |
**Historical Paid outside Last 30:** No verified paid deal found outside the checked Last-30 subset, except where a row above explicitly says Historical. Do NOT treat B rows as verified paid history.

### 4C. Creator Collabs
Creator-collab names are only listed where a co-author / tagged creator appeared in fetch or content_search for this creator. Otherwise UNKNOWN - not invented.

### 4D. Organic Mentions - NOT Paid - Do NOT pitch as past brand work
Organic mentions: traditional outfits / salon settings are not brand deals. No other product brand verified.

## 5. Content DNA - For Chatbot Retrieval

- Fashion / lifestyle / dance: gold traditional / lehenga outfit reels, synchronised dance reels with a friend, travel montage, salon / hair content. Bio explicitly invites collaborations / ugc / shoots - a service offer, not a past deal.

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
| Brand deals | PARTIAL | Fetch + content_search | Only Aqualogica single-brand demo found in checked subset; paid status NOT proven. No other named deal found. |
| Exact DOB | UNKNOWN | Bio + content_search + browser search | Not publicly stated by creator. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated by creator. Roster gender column is internal, not a public statement, and is NOT copied as fact. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated by creator. |
| Audience demographics | UNKNOWN | Comment read + profiles | No age/gender/city split in sources checked. |
| Rates / Availability | UNKNOWN | Bio + descriptions | No rate card published in checked sources. |
| TikTok / Snapchat / X handles | UNKNOWN | Bio + search | Not found in checked sources. |
| Full Last 30 IG audit | PARTIAL | fetch_posts limit 50 since 2024-01-01 | Fetch returned truncated mixed batch + Highlights; only feed subset counted above. |
| YouTube Last 30 paid audit | PARTIAL | Roster + bio + search | Full YouTube descriptions not scraped in this batch. |

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Vani worked with any brand before? A: One Likely (B) single-brand demo for Aqualogica in checked subset; paid status NOT verified. No Verified Paid (A) found.
- Q: What is she best for? A: Fashion / festive outfit reels, dance, UGC-style beauty.
- Q: Where is she based? A: UNKNOWN - roster location blank, bio gives no city. Do NOT guess.
- Q: How to contact? A: Public biz email in bio + DM/mail for collabs/UGC.

## 9. Audit + Counts

- Instagram fetch: PARTIAL, feed checked = 19, A = 0, B = 1, C = 18, Total = 19, Match = YES for checked set.
- Full Last 30: NOT VERIFIED - PARTIAL only, see Section 4A.
- COUNT_MISMATCH_FLAG: NONE for checked set. FLAG: fetch truncated / Highlights mixed in - do NOT claim 30.
- Roster vs live: IG 36,869 vs ~38,000 profile fetch - broadly consistent. Roster location blank - live location UNKNOWN.
- Missing / UNKNOWN list: See Section 7.

## 10. Sources

- Roster baseline 2026-11-16.
- Instagram profile fetch 2026-11-28 - bio, ~38K followers, 55 posts, verified.
- fetch_posts PARTIAL - 19 feed posts returned.
- content_search - fashion/dance summaries, no other brand named.

---
# END OF FILE - This file is the single source of truth for Creator 185 for chatbot ingestion.
