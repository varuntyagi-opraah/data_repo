---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 180
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_180_hardik_nilesh_bapna
id: creator_180_hardik_nilesh_bapna
type: creator
name: Hardik Nilesh Bapna
stage_names: ["Filmy Hardik"]
handles:
  instagram: "@filmyhardik"
  youtube: "@filmyyhardik"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: OpenAI
  location_roster: Surat
  instagram_followers_roster_2026_11_16: 60960
  youtube_subscribers_roster_2026_11_16: 26400
  management: Independent
current_metrics_checked_2026_11_28:
  instagram_followers: 60000
  instagram_bio: "300 Million+ Views | Mera puttar: @hardikputtar | Repped by @opraahfx | Surat | filmyyhardik@gmail.com"
confidence_policy: "Verified = roster or own post/profile. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 180 - Hardik Nilesh Bapna - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_180_hardik_nilesh_bapna | Verified | roster | 2026-11-16 |
| real_name | Hardik Nilesh Bapna | Verified | roster | 2026-11-16 |
| stage_name | Filmy Hardik | Likely | Instagram profile / bio | 2026-11-28 |
| instagram_handle | @filmyhardik | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | @filmyyhardik | Verified | Roster + bio link | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | OpenAI | Verified | roster | 2026-11-16 |
| current_city | Surat | Likely | Bio + roster (city-level only) | 2026-11-28 |
| hometown | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| languages | UNKNOWN | Unknown | Not verified from checked sample alone | 2026-11-28 |
| primary_category | Entertainment | Likely | Verified content + roster category | 2026-11-28 |
| secondary_categories | Comedy, Family Comedy | Likely | Verified content | 2026-11-28 |
| manager | @opraahfx / @opraah.in where stated in bio, else UNKNOWN | Likely | Bio where present | 2026-11-28 |
| public_biz_email | filmyyhardik@gmail.com | Verified | Public Instagram bio | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | No flags in checked sample - PARTIAL | Likely | See Section 6 - PARTIAL sample only | 2026-11-28 |
| roster_category | Entertainment | Verified | roster | 2026-11-16 |
| youtube_roster | @filmyyhardik, 26,400 subs | Likely | Roster + bio YouTube link | 2026-11-28 |
## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:hardik_nilesh_bapna
type: Creator
name: Hardik Nilesh Bapna
aliases: [Filmy Hardik]
handles:
  instagram: filmyhardik
  youtube: @filmyyhardik
team: OpenAI
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: filmyhardik
  followers_2026_11_16: 60960
  followers_2026_11_28: 60000
- entity_id: platform:youtube
  type: Platform
  handle: @filmyyhardik
  subscribers_2026_11_16: 26400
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
entity_id: place:hardik_nilesh_bapna_city
type: City
name: Surat
confidence: Likely
exact_address: UNKNOWN_NEVER_COLLECT
```
### 2.5 Collaborator Entities
```yaml
- entity_id: creator:hardikputtar
  type: Creator
  relationship_to_creator: LINKED_IN_BIO_Mera_puttar - separate handle that also appeared in fetch
```
## 3. Triples - Knowledge Graph (Subject | Predicate | Object | Confidence | Source | Date)

```text
creator:hardik_nilesh_bapna | HAS_INSTAGRAM | @filmyhardik | Verified | Instagram profile | 2026-11-28
creator:hardik_nilesh_bapna | BELONGS_TO_TEAM | OpenAI | Verified | Roster | 2026-11-16
creator:hardik_nilesh_bapna | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:hardik_nilesh_bapna | LIVES_IN_CITY | Surat | Likely | Bio + roster | 2026-11-28
creator:hardik_nilesh_bapna | CREATES_CATEGORY | Entertainment | Likely | Verified content | 2026-11-28
creator:hardik_nilesh_bapna | HAS_BRAND_SAFETY_FLAG | No flags in checked sample - PARTIAL - PARTIAL sample, see Section 6 | Likely | Checked sample | 2026-11-28
creator:hardik_nilesh_bapna | CREATES_CATEGORY | Entertainment | Likely | Roster + content | 2026-11-28
creator:hardik_nilesh_bapna | HAS_PUBLIC_BIZ_EMAIL | filmyyhardik@gmail.com | Verified | Public bio | 2026-11-28
creator:hardik_nilesh_bapna | HAS_PAID_BRAND_DEAL | NONE_VERIFIED_IN_CHECKED_SUBSET | Likely | See Section 4 | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_180_hardik_nilesh_bapna",
  "name": "Hardik Nilesh Bapna",
  "stage_names": ["Filmy Hardik"],
  "handles": {"instagram": "filmyhardik", "youtube": "@filmyyhardik"},
  "team": "OpenAI",
  "roster_type": "Exclusive",
  "city": {"value": "Surat", "confidence": "Likely"},
  "categories": ["Entertainment", "Comedy", "Family Comedy"],
  "tags": ["Comedy", "Entertainment", "Family", "Sibling", "Hindi", "Surat", "Skit"],
  "public_biz_email": "filmyyhardik@gmail.com",
  "paid_brand_deals_last_30_ig_verified_A": 0,
  "likely_brand_demos_last_30_B": 0,
  "not_sponsored_last_30_C": 3,
  "brand_safety": "No flags in checked sample - PARTIAL",
  "unknown_fields": ["exact_dob", "gender_pronouns", "relationship", "rates", "audience_demographics"]
}
```

## 4. LAST 30 COLLABORATIONS - Full Audit

### 4A. Method + Counts - PARTIAL
**Method:** meta_1p.fetch_posts for the roster Instagram handle, limit 50, since 2024-01-01, plus meta_1p.content_search and browser search. Fetch returned a truncated, mixed batch across authors and included Highlights/story items. Only feed posts (URLs /reel/ or /p/) are counted below. Highlights/story URLs are NOT counted as feed posts.
**Counts (feed posts actually returned, NOT a claimed full 30):** A = 0 Verified Paid, B = 0 Likely single-brand demo (no disclosure found - do NOT call verified paid), C = 3 Not Sponsored, Total checked = 3. A + B + C = 3. Match = YES for the checked set. PARTIAL - full Last 30 NOT verified.
**A definition:** #ad / paid partnership / sponsored / use code / discount code found in caption/disclosure returned by tools. No such disclosure was returned for any post in this batch, so A = 0 for every creator in 178-193. B posts are ad-style single-brand demos where paid status is NOT proven.

**Last 30 Instagram (checked feed subset) - DATE | URL | BRAND | TYPE:**
- 2026-11-13 | https://www.instagram.com/reel/DfrIgcZtI7y/ | NONE FOUND - Wrong Answers Only Part-2 skit | C
- 2026-11-10 | https://www.instagram.com/reel/DfkbJD5g_9j/ | NONE FOUND | C
- 2026-11-09 | https://www.instagram.com/reel/Dfh6KBJzMpb/ | NONE FOUND - bhai/bahen skit | C
### 4B. Brand History - Last 30 + Historical
| Brand / Venue | Window | Evidence | Type |
|---|---|---|---|
| NONE FOUND | Checked subset | No disclosure found | C |
**Historical Paid outside Last 30:** No verified paid deal found outside the checked Last-30 subset, except where a row above explicitly says Historical. Do NOT treat B rows as verified paid history.

### 4C. Creator Collabs
Creator-collab names are only listed where a co-author / tagged creator appeared in fetch or content_search for this creator. Otherwise UNKNOWN - not invented.

### 4D. Organic Mentions - NOT Paid - Do NOT pitch as past brand work
Organic mentions: none verified as brand. Skit props/settings are not brand deals.

## 5. Content DNA - For Chatbot Retrieval

- Hindi family comedy skits: bhai/bahen office + home setups, Wrong Answers Only series, grey-curtain set. Bio claims 300 Million+ Views - claim as stated in bio, not independently verified.
- Linked handle @hardikputtar in bio (Mera puttar) - separate handle that also surfaced in fetch; its posts are NOT counted here.

## 6. Brand Safety - Structured

```yaml
brand_safety: No flags in checked sample - PARTIAL
flags:
  - note: "No flags in checked sample. Family-comedy tone; no hate / sexual / violent / political / alcohol / betting / piracy found in checked summaries."
controversies_found: NONE in checked searches - absence in search is NOT proof of zero
apologies_found: NONE found
assessment: PARTIAL - based only on the feed subset + content_search summaries checked 2026-11-28. If no content could be verified, this would be UNKNOWN - CANNOT ASSESS. Where content WAS verified, flags above apply to that sample only.
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Hardik Pandya brand deals | REJECTED | Browser search filmyhardik brand | Results were about cricketer Hardik Pandya (SG, Plix, Gatorade, Taco Bell). REJECTED - different person, same first name. Do NOT attribute those deals to this creator. |
| Brand deals for this creator | UNKNOWN - not verified | Browser + fetch | No named paid deal found for @filmyhardik. |
| Exact DOB | UNKNOWN | Bio + content_search + browser search | Not publicly stated by creator. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated by creator. Roster gender column is internal, not a public statement, and is NOT copied as fact. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated by creator. |
| Audience demographics | UNKNOWN | Comment read + profiles | No age/gender/city split in sources checked. |
| Rates / Availability | UNKNOWN | Bio + descriptions | No rate card published in checked sources. |
| TikTok / Snapchat / X handles | UNKNOWN | Bio + search | Not found in checked sources. |
| Full Last 30 IG audit | PARTIAL | fetch_posts limit 50 since 2024-01-01 | Fetch returned truncated mixed batch + Highlights; only feed subset counted above. |
| YouTube Last 30 paid audit | PARTIAL | Roster + bio + search | Full YouTube descriptions not scraped in this batch. |

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Hardik worked with any brand before? A: No verified paid brand deal in checked subset. Hardik Pandya deals found in search are a different person.
- Q: What is he best for? A: Hindi family-comedy skits, sibling humour.
- Q: Where is he based? A: Surat - Likely, bio + roster.
- Q: How to contact? A: Public biz email in bio + Repped by @opraahfx.

## 9. Audit + Counts

- Instagram fetch: PARTIAL, feed checked = 3, A = 0, B = 0, C = 3, Total = 3, Match = YES for checked set.
- Full Last 30: NOT VERIFIED - PARTIAL only, see Section 4A.
- COUNT_MISMATCH_FLAG: NONE for checked set. FLAG: fetch truncated / Highlights mixed in - do NOT claim 30.
- Roster vs live: IG 60,960 vs ~60,000 profile fetch - consistent. YT roster 26,400 subs - live YT not rechecked.
- Missing / UNKNOWN list: See Section 7.

## 10. Sources

- Roster baseline 2026-11-16.
- Instagram profile fetch 2026-11-28 - bio, ~60K followers, 670 posts, verified.
- fetch_posts PARTIAL - 3 feed posts returned for @filmyhardik.
- Browser search - only Hardik Pandya (cricketer) results - REJECTED as different person.

---
# END OF FILE - This file is the single source of truth for Creator 180 for chatbot ingestion.
