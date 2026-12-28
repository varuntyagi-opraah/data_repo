---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 192
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_192_noopur_dave
id: creator_192_noopur_dave
type: creator
name: Noopur Dave
stage_names: ["Noopur Dave"]
handles:
  instagram: "@noopur_dave_"
  youtube: "UNKNOWN"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: OpenAI
  location_roster: Ahmedabad
  instagram_followers_roster_2026_11_16: 72382
  youtube_subscribers_roster_2026_11_16: UNKNOWN
  management: Independent
current_metrics_checked_2026_11_28:
  instagram_followers: 4200
  instagram_bio: "IP & Commercial Dispute Lawyer | Legal Advisor | IP | Entertainment | Disputes | Luxury - Fashion - Media & OTT | Founder @dave_associates_ | Ahmedabad - Mumbai"
confidence_policy: "Verified = roster or own post/profile. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 192 - Noopur Dave - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_192_noopur_dave | Verified | roster | 2026-11-16 |
| real_name | Noopur Dave | Verified | roster | 2026-11-16 |
| stage_name | Noopur Dave | Likely | Instagram profile / bio | 2026-11-28 |
| instagram_handle | @noopur_dave_ | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | UNKNOWN | Unknown | No YouTube in roster | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | OpenAI | Verified | roster | 2026-11-16 |
| current_city | Ahmedabad | Likely | Bio + roster (city-level only) | 2026-11-28 |
| hometown | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| languages | UNKNOWN | Unknown | Not verified from checked sample alone | 2026-11-28 |
| primary_category | Law | Likely | Verified content + roster category | 2026-11-28 |
| secondary_categories | Legal, Entertainment Law | Likely | Verified content | 2026-11-28 |
| manager | @opraahfx / @opraah.in where stated in bio, else UNKNOWN | Likely | Bio where present | 2026-11-28 |
| public_biz_email | ON_FILE_INTERNAL_ONLY | Unknown | Roster only / not in public bio - do not publish | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | UNKNOWN - CANNOT ASSESS | Likely | See Section 6 - PARTIAL sample only | 2026-11-28 |
| roster_category | (blank in roster) | Verified | roster | 2026-11-16 |
| HANDLE_MISMATCH_FLAG | YES - SEE BELOW | Verified | Roster vs profile fetch | 2026-11-28 |
## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:noopur_dave
type: Creator
name: Noopur Dave
aliases: [Noopur Dave]
handles:
  instagram: noopur_dave_
  youtube: UNKNOWN
team: OpenAI
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: noopur_dave_
  followers_2026_11_16: 72382
  followers_2026_11_28: 4200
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
entity_id: place:noopur_dave_city
type: City
name: Ahmedabad
confidence: Likely
exact_address: UNKNOWN_NEVER_COLLECT
```
### 2.5 Legal Entity
```yaml
- entity_id: org:dave_associates
  type: LawFirm
  handle: dave_associates_
  relationship_to_creator: FOUNDER_IN_BIO - own firm, NOT a brand deal
```
## 3. Triples - Knowledge Graph (Subject | Predicate | Object | Confidence | Source | Date)

```text
creator:noopur_dave | HAS_INSTAGRAM | @noopur_dave_ | Verified | Instagram profile | 2026-11-28
creator:noopur_dave | BELONGS_TO_TEAM | OpenAI | Verified | Roster | 2026-11-16
creator:noopur_dave | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:noopur_dave | LIVES_IN_CITY | Ahmedabad | Likely | Bio + roster | 2026-11-28
creator:noopur_dave | CREATES_CATEGORY | Law | Likely | Verified content | 2026-11-28
creator:noopur_dave | HAS_BRAND_SAFETY_FLAG | UNKNOWN - CANNOT ASSESS - PARTIAL sample, see Section 6 | Likely | Checked sample | 2026-11-28
creator:noopur_dave | HAS_FOLLOWER_MISMATCH | Roster 72382 vs live 4200 | Verified | Roster vs profile fetch | 2026-11-28
creator:noopur_dave | CREATES_CATEGORY | Law | Likely | Bio - lawyer, NOT a typical creator category | 2026-11-28
creator:noopur_dave | HAS_PAID_BRAND_DEAL | UNKNOWN - CANNOT ASSESS | Unknown | No feed posts returned | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_192_noopur_dave",
  "name": "Noopur Dave",
  "stage_names": ["Noopur Dave"],
  "handles": {"instagram": "noopur_dave_", "youtube": "UNKNOWN"},
  "team": "OpenAI",
  "roster_type": "Exclusive",
  "city": {"value": "Ahmedabad", "confidence": "Likely"},
  "categories": ["Law", "Legal", "Entertainment Law"],
  "tags": ["Law", "IP Law", "Entertainment Law", "Legal Advisor", "Ahmedabad", "Mumbai", "Luxury"],
  "public_biz_email": "ON_FILE_INTERNAL_ONLY",
  "paid_brand_deals_last_30_ig_verified_A": 0,
  "likely_brand_demos_last_30_B": 0,
  "not_sponsored_last_30_C": 0,
  "brand_safety": "UNKNOWN - CANNOT ASSESS",
  "unknown_fields": ["exact_dob", "gender_pronouns", "relationship", "rates", "audience_demographics"]
}
```

## 4. LAST 30 COLLABORATIONS - Full Audit

### 4A. Method + Counts - PARTIAL
**Method:** meta_1p.fetch_posts for the roster Instagram handle, limit 50, since 2024-01-01, plus meta_1p.content_search and browser search. Fetch returned a truncated, mixed batch across authors and included Highlights/story items. Only feed posts (URLs /reel/ or /p/) are counted below. Highlights/story URLs are NOT counted as feed posts.
**Counts (feed posts actually returned, NOT a claimed full 30):** A = 0 Verified Paid, B = 0 Likely single-brand demo (no disclosure found - do NOT call verified paid), C = 0 Not Sponsored, Total checked = 0. A + B + C = 0. Match = YES for the checked set. PARTIAL - full Last 30 NOT verified.
**A definition:** #ad / paid partnership / sponsored / use code / discount code found in caption/disclosure returned by tools. No such disclosure was returned for any post in this batch, so A = 0 for every creator in 178-193. B posts are ad-style single-brand demos where paid status is NOT proven.

**Last 30 Instagram (checked feed subset) - DATE | URL | BRAND | TYPE:**
- No feed posts returned.
### 4B. Brand History - Last 30 + Historical
| Brand / Venue | Window | Evidence | Type |
|---|---|---|---|
| NONE FOUND | No feed posts returned | No evidence | UNKNOWN |
**Historical Paid outside Last 30:** No verified paid deal found outside the checked Last-30 subset, except where a row above explicitly says Historical. Do NOT treat B rows as verified paid history.

### 4C. Creator Collabs
Creator-collab names are only listed where a co-author / tagged creator appeared in fetch or content_search for this creator. Otherwise UNKNOWN - not invented.

### 4D. Organic Mentions - NOT Paid - Do NOT pitch as past brand work
Organic mentions: none verified. @dave_associates_ is her own firm in bio, not a brand deal.

## 5. Content DNA - For Chatbot Retrieval

- HANDLE / FOLLOWER MISMATCH - READ FIRST: Roster says @noopur_dave_, 72,382 followers, Ahmedabad, creator. Live profile fetch for that exact handle on 2026-11-28 says: Noopur Dave | IP & Commercial Dispute Lawyer | Legal Advisor, 4,200 followers, 300 posts, Ahmedabad - Mumbai, Founder @dave_associates_. Name matches, handle matches, city matches - but follower count is ~17x lower and niche is law, not creator content.
- Possible explanations (NOT verified): roster follower count is wrong / stale, account changed niche, or roster row conflates two people. Do NOT claim 72K followers as verified. Do NOT attribute other Noopur creators' content to this handle.
- No feed posts were returned by fetch_posts for this handle, so Content DNA is based on bio only.

## 6. Brand Safety - Structured

```yaml
brand_safety: UNKNOWN - CANNOT ASSESS
flags:
  - note: "UNKNOWN - CANNOT ASSESS: No feed posts returned, so brand safety cannot be assessed from content. Do NOT say safe. Bio is a professional law-firm bio with no flags visible in bio text."
controversies_found: NONE in checked searches - absence in search is NOT proof of zero
apologies_found: NONE found
assessment: PARTIAL - based only on the feed subset + content_search summaries checked 2026-11-28. If no content could be verified, this would be UNKNOWN - CANNOT ASSESS. Where content WAS verified, flags above apply to that sample only.
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Follower count | MISMATCH | Roster 72,382 vs live 4,200 | Roster number is NOT verified by live profile. Use live 4,200 with mismatch flag, or UNKNOWN. |
| Other Noopur creators | REJECTED | Browser search | @noopurofficial_11 (actress), noopur.rr (Pune lifestyle), beingcreativenoopur (Mumbai), nupurdave2, Noopur Dave folk singer (Festival of Tabla) - ALL REJECTED, different people. Do NOT attribute their content/followers. |
| Brand deals / content | UNKNOWN | fetch_posts returned 0 posts | No Last-30 audit possible. |
| Creator category | UNKNOWN | Bio is law | Do NOT invent a creator category (food/lifestyle etc.) for this handle. |
| Exact DOB | UNKNOWN | Bio + content_search + browser search | Not publicly stated by creator. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated by creator. Roster gender column is internal, not a public statement, and is NOT copied as fact. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated by creator. |
| Audience demographics | UNKNOWN | Comment read + profiles | No age/gender/city split in sources checked. |
| Rates / Availability | UNKNOWN | Bio + descriptions | No rate card published in checked sources. |
| TikTok / Snapchat / X handles | UNKNOWN | Bio + search | Not found in checked sources. |
| Full Last 30 IG audit | PARTIAL | fetch_posts limit 50 since 2024-01-01 | Fetch returned truncated mixed batch + Highlights; only feed subset counted above. |
| YouTube Last 30 paid audit | PARTIAL | Roster + bio + search | Full YouTube descriptions not scraped in this batch. |

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Noopur worked with any brand before? A: UNKNOWN - no feed posts returned, no brand evidence for this handle.
- Q: What is she best for? A: UNKNOWN as a creator - live bio is a law practice. Do NOT pitch as a lifestyle/food creator on this evidence.
- Q: Where is she based? A: Ahmedabad / Mumbai - Likely, own bio. Roster said Ahmedabad.
- Q: How to contact? A: No public biz email in bio; internal contact ON_FILE_INTERNAL_ONLY. Bio says Collabs via DM - as stated in bio, not a verified deal pipeline.
- Q: Is the roster follower count right? A: NOT verified - live profile shows 4,200, roster shows 72,382. Flagged as mismatch.

## 9. Audit + Counts

- Instagram fetch: PARTIAL, feed checked = 0, A = 0, B = 0, C = 0, Total = 0, Match = YES for checked set.
- Full Last 30: NOT VERIFIED - PARTIAL only, see Section 4A.
- COUNT_MISMATCH_FLAG: NONE for checked set. FLAG: fetch truncated / Highlights mixed in - do NOT claim 30.
- Roster vs live: IG 72,382 (roster) vs 4,200 (profile fetch) - MISMATCH, see above. This is the only creator in 178-193 with a material follower mismatch.
- Missing / UNKNOWN list: See Section 7.

## 10. Sources

- Roster baseline 2026-11-16.
- Instagram profile fetch 2026-11-28 - bio, 4.2K followers, 300 posts, verified. Law bio.
- fetch_posts 2026-11-28 - 0 posts returned for this handle.
- Browser search - other Noopur accounts rejected as different people.

---
# END OF FILE - This file is the single source of truth for Creator 192 for chatbot ingestion.
