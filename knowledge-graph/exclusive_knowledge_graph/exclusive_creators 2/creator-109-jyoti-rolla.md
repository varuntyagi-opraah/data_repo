---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 109
# File format: Markdown + YAML frontmatter + Triples + JSON. Designed for RAG / chatbot ingestion.
# Rule: UNKNOWN = searched, not found, or found candidate REJECTED as different person. Never invented.
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_109_jyoti_rolla
id: creator_109_jyoti_rolla
type: creator
name: Jyoti Rolla
stage_names: ["Jyoti Rolla", "Jyotirolla"]
handles:
  instagram: "@jyotirolla"
  youtube: "@JyotiRolla"
  facebook: "@jyotirollafa"
  snapchat: "@jyotirolla1"
  tiktok: UNKNOWN
  pinterest: UNKNOWN
roster:
  type: Exclusive
  team: CAP
  location_roster: Navi Mumbai
  instagram_followers_roster_2026_11_16: 62355
  youtube_subscribers_roster_2026_11_16: 3700
  management: UNKNOWN
  dedup_status: UNKNOWN
  dedup_checked: 2026-11-28
current_metrics_checked_2026_11_28:
  instagram_followers: 62000
  instagram_posts: 1300
  instagram_bio: "Fashion | Beauty | Lifestyle | Mumbai, India | Snapchat 141000 | Youtube 5400"
  youtube_subscribers_roster: 3700
  youtube_subscribers_bio_claim: 5400
  youtube_subscribers_conflict: "Roster 3700 vs IG bio 5400 - CONFLICT, neither Verified as current"
confidence_policy: "Verified = roster or own post/profile or tracker with date. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 109 - Jyoti Rolla - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_109_jyoti_rolla | Verified | roster | 2026-11-16 |
| real_name | Jyoti Rolla | Verified | roster + Instagram profile | 2026-11-28 |
| stage_name | Jyoti Rolla / Jyotirolla | Verified | Instagram profile + YouTube | 2026-11-28 |
| instagram_handle | @jyotirolla | Verified | Instagram profile fetch | 2026-11-28 |
| youtube_handle | @JyotiRolla | Verified | roster + YouTube search results | 2026-11-28 |
| facebook_handle | @jyotirollafa | Likely | YouTube video descriptions list Facebook /jyotirollafa | 2026-11-28 |
| snapchat_handle | @jyotirolla1 | Likely | Snapchat search result lists @jyotirolla1, Mumbai, jyotirolla.com | 2026-11-28 |
| tiktok_handle | UNKNOWN | Unknown | No verified TikTok found in searches | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | CAP | Verified | roster | 2026-11-16 |
| current_city | CONFLICT - Roster Navi Mumbai vs IG bio Mumbai, India | Conflict | See Section 7 | 2026-11-28 |
| hometown | UNKNOWN | Unknown | City-level only; hometown not publicly stated | 2026-11-28 |
| age_note | UNKNOWN | Unknown | DOB / age not publicly stated by creator | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | Not publicly stated | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator; do not assume | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| height | UNKNOWN | Unknown | No public source found | 2026-11-28 |
| education | UNKNOWN | Unknown | No public source found | 2026-11-28 |
| languages | Hindi + English + Hinglish | Verified | Content narratives: Hindi + English dialogue / captions | 2026-11-28 |
| primary_category | Fashion | Verified | IG bio Fashion + roster Team CAP + content | 2026-11-28 |
| secondary_categories | Beauty, Lifestyle, Travel | Verified | IG bio + content | 2026-11-28 |
| manager | UNKNOWN | Unknown | No manager in IG bio fetched; no verified manager found | 2026-11-28 |
| public_pr_email | rolla.jyoti@gmail.com | Likely | Public PR / business email in YouTube video descriptions | 2026-11-28 |
| website | https://jyotirolla.com/ | Likely | Listed in YouTube descriptions + Snapchat result | 2026-11-28 |
| brand_safety | Caution | Likely | See Section 6 | 2026-11-28 |

## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:jyoti_rolla
type: Creator
name: Jyoti Rolla
aliases: [Jyotirolla, JYOTI ROLLA]
handles:
  instagram: jyotirolla
  youtube: JyotiRolla
  facebook: jyotirollafa
  snapchat: jyotirolla1
team: CAP
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: jyotirolla
  followers_roster_2026_11_16: 62355
  followers_2026_11_28: 62000
  posts_2026_11_28: 1300
  bio: "Fashion | Beauty | Lifestyle | Mumbai, India"
- entity_id: platform:youtube
  type: Platform
  handle: JyotiRolla
  subscribers_roster_2026_11_16: 3700
  subscribers_bio_claim: 5400
  subscribers_confidence: Conflict
- entity_id: platform:facebook
  type: Platform
  handle: jyotirollafa
  confidence: Likely
- entity_id: platform:snapchat
  type: Platform
  handle: jyotirolla1
  confidence: Likely
```

### 2.3 City Entity - CONFLICT
```yaml
entity_id: place:mumbai_navi_mumbai
type: CityConflict
roster_value: Navi Mumbai
bio_value: Mumbai, India
content_value: Navi Mumbai in Ganesh Chaturthi post 2026-09-14; Navi Mumbai salon tag 2026-08-14; older web content calls her Navi Mumbai blogger
confidence: Conflict
action: Use city-level Mumbai metro only for planning; do not use either as Verified for shoot planning
exact_address: UNKNOWN_NEVER_COLLECT
```

### 2.4 Brand Entities - LIKELY (B) - NO VERIFIED PAID (A) IN LAST 30
```yaml
- entity_id: brand:aife_r1_smart_ring
  type: Brand
  collab_type: LIKELY_INTEGRATION_VERIFY
  evidence: Full-day demo, app metrics shown, co-authored @aife_global, no #ad / paid partnership text retrieved
  platform: Instagram
  date: 2026-10-26
  confidence: Likely, not Verified paid
- entity_id: brand:ledvance
  type: Brand
  product: LEDVANCE Aero Master Supreme BLDC fan
  collab_type: LIKELY_INTEGRATION_VERIFY
  evidence: Full demo, feature list, CTA Buy from Flipkart or Amazon, brand end card, co-authored @ledvance.india, no #ad text retrieved
  platform: Instagram
  date: 2026-10-09
  confidence: Likely, not Verified paid
- entity_id: brand:libas
  type: Brand
  product: Libas saree
  collab_type: LIKELY_INTEGRATION_VERIFY
  evidence: Tool narrative calls it a sponsored reel; no literal #ad / paid partnership / use code text retrieved from caption, so counted as B not A pending caption check
  platform: Instagram
  date: 2026-07-22
  confidence: Likely, not Verified paid
- entity_id: brand:bblunt
  type: Brand
  product: BBLUNT Hair Fall Control Shampoo + Conditioner
  collab_type: LIKELY_INTEGRATION_VERIFY
  evidence: Tool narrative calls it a sponsored ad; testimonial + before/after + discount CTA; no literal #ad / use code text retrieved, so counted as B not A
  platform: Instagram
  date: 2026-07-13
  confidence: Likely, not Verified paid
- entity_id: brand:parachute_advanced
  type: Brand
  product: Parachute Advanced Pro Hair 30-Day Growth Serum
  collab_type: LIKELY_INTEGRATION_VERIFY
  evidence: 30-day demo, Day 1/15/30, before/after, comment-for-link CTA, no #ad text retrieved
  platform: Instagram
  date: 2026-07-01
  confidence: Likely, not Verified paid
- entity_id: brand:aceaura
  type: Brand
  collab_type: LIKELY_INTEGRATION_VERIFY
  evidence: 4-piece haul, full try-on, shop CTA aceaura.in, co-authored @theaceaura, no #ad text retrieved
  platform: Instagram
  date: 2026-07-05
  confidence: Likely, not Verified paid
- entity_id: brand:crd_jewellers
  type: Brand
  collab_type: LIKELY_INTEGRATION_VERIFY
  evidence: Full earring demo, branded boxes, co-authored @crdjewellers.online, no #ad text retrieved
  platform: Instagram
  date: 2026-09-02
  confidence: Likely, not Verified paid
- entity_id: brand:myntra
  type: PlatformProgram_Brand
  collab_type: LIKELY_INTEGRATION_VERIFY
  evidence: Myntra Creator School / Big Fashion Festival event vlog, affiliate commission promo, no #ad text retrieved
  platform: Instagram
  date: 2026-09-28
  confidence: Likely, not Verified paid
```

### 2.5 Venue / Salon / Resort Entities - LIKELY (B) / Event (C) - NOT Verified Paid
```yaml
- entity_id: venue:the_mountain_karjat
  type: Resort
  collab_type: LIKELY_INTEGRATION_VERIFY
  evidence: Full resort tour, co-authored @themountain.karjat, no #ad retrieved
  date: 2026-09-10
- entity_id: venue:prathamesh_go_crazy_resort
  type: Resort
  collab_type: LIKELY_INTEGRATION_VERIFY
  evidence: Full tour reel 2026-08-04, co-authored; single photo 2026-08-09 counted as C - not a full demo
  date: 2026-08-04
- entity_id: venue:sinhagad_bliss_resort
  type: Resort
  collab_type: LIKELY_INTEGRATION_VERIFY
  evidence: Full resort tour, co-authored @sinhagad_bliss, no #ad retrieved
  date: 2026-07-26
- entity_id: venue:vinod_hair_studio
  type: Salon
  collab_type: LIKELY_INTEGRATION_VERIFY
  evidence: Salon transformation, L'Oreal Professionnel products shown, co-authored by salon accounts, no #ad retrieved
  date: 2026-10-21
- entity_id: venue:assta_beauty_zone
  type: Salon
  collab_type: LIKELY_INTEGRATION_VERIFY
  evidence: Full nail-service demo, co-authored @asstabeautyzone, no #ad retrieved
  date: 2026-10-14
- entity_id: venue:vtease_salon_vashi
  type: Salon
  collab_type: LIKELY_INTEGRATION_VERIFY
  evidence: Hair colour transformation, tagged @vteasesalonvashi in Navi Mumbai, no #ad retrieved
  date: 2026-08-14
- entity_id: org:gia
  type: EventOrg
  collab_type: EVENT_COVERAGE_NOT_COUNTED_AS_PAID
  evidence: GIA Gemstone Masterclass carousel, co-authored @momsleagueglobal, event attendance only
  date: 2026-10-27
- entity_id: brand:happy_hippie
  type: Brand
  collab_type: EVENT_COVERAGE_NOT_COUNTED_AS_PAID
  evidence: 1st anniversary event recap carousel, product packaging visible, event only
  date: 2026-08-14
```

### 2.6 Organic / Multi-Brand Product Entities - NOT Verified Paid
```yaml
- entity_id: product:grwm_multi_brand_2026_08_09
  type: MultiBrandDemo
  brands_named_in_narrative: [d'Alba, L'Oreal Paris, Charlotte Tilbury, MARS Cosmetics, Dream Beauty Universe, Nykaa, Plum BodyLovin']
  collab_type: LIKELY_INTEGRATION_VERIFY
  evidence: Full in-car GRWM naming each product, no #ad retrieved - counted as ONE B post, not 7 paid deals
  date: 2026-08-09
- entity_id: product:loreal_professionnel
  type: Product
  mention_type: VISIBLE_IN_SALON_DEMO
  paid: false_verified
  date: 2026-10-21
```

## 3. Triples - Knowledge Graph

```text
creator:jyoti_rolla | HAS_NAME | Jyoti Rolla | Verified | Roster + Instagram profile | 2026-11-28
creator:jyoti_rolla | HAS_INSTAGRAM | @jyotirolla | Verified | Instagram profile | 2026-11-28
creator:jyoti_rolla | HAS_YOUTUBE | @JyotiRolla | Verified | Roster + YouTube search | 2026-11-28
creator:jyoti_rolla | HAS_FACEBOOK | @jyotirollafa | Likely | YouTube descriptions | 2026-11-28
creator:jyoti_rolla | HAS_SNAPCHAT | @jyotirolla1 | Likely | Snapchat search result | 2026-11-28
creator:jyoti_rolla | BELONGS_TO_TEAM | CAP | Verified | Roster | 2026-11-16
creator:jyoti_rolla | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:jyoti_rolla | HAS_CITY_CONFLICT | Mumbai vs Navi Mumbai | Conflict | Bio Mumbai vs Roster Navi Mumbai | 2026-11-28
creator:jyoti_rolla | CREATES_CATEGORY | Fashion | Verified | IG bio + content | 2026-11-28
creator:jyoti_rolla | CREATES_CATEGORY | Beauty | Verified | IG bio + content | 2026-11-28
creator:jyoti_rolla | CREATES_CATEGORY | Lifestyle | Verified | IG bio + content | 2026-11-28
creator:jyoti_rolla | CREATES_CATEGORY | Travel | Verified | Resort / travel vlogs in fetch | 2026-11-28
creator:jyoti_rolla | CREATES_FORMAT | Instagram Reels - try-on / haul / GRWM | Verified | Fetch 50 posts | 2026-11-28
creator:jyoti_rolla | CREATES_FORMAT | Instagram Carousel - festive / travel photo dump | Verified | Fetch 50 posts | 2026-11-28
creator:jyoti_rolla | CREATES_FORMAT | YouTube - makeup tutorial / hair care / GRWM | Verified | YouTube search results | 2026-11-28
creator:jyoti_rolla | HAS_LIKELY_BRAND_INTEGRATION | brand:aife_r1_smart_ring | Likely | Full demo 2026-10-26, no #ad retrieved | 2026-10-26
creator:jyoti_rolla | HAS_LIKELY_BRAND_INTEGRATION | brand:ledvance | Likely | Full demo 2026-10-09, no #ad retrieved | 2026-10-09
creator:jyoti_rolla | HAS_LIKELY_BRAND_INTEGRATION | brand:libas | Likely | Sponsored wording in narrative, no literal #ad retrieved | 2026-07-22
creator:jyoti_rolla | HAS_LIKELY_BRAND_INTEGRATION | brand:bblunt | Likely | Sponsored wording in narrative, no literal #ad retrieved | 2026-07-13
creator:jyoti_rolla | HAS_LIKELY_BRAND_INTEGRATION | brand:parachute_advanced | Likely | Full 30-day demo, no #ad retrieved | 2026-07-01
creator:jyoti_rolla | HAS_LIKELY_BRAND_INTEGRATION | brand:aceaura | Likely | Full haul, no #ad retrieved | 2026-07-05
creator:jyoti_rolla | HAS_LIKELY_BRAND_INTEGRATION | brand:crd_jewellers | Likely | Full demo, no #ad retrieved | 2026-09-02
creator:jyoti_rolla | HAS_LIKELY_BRAND_INTEGRATION | brand:myntra | Likely | Affiliate/event promo, no #ad retrieved | 2026-09-28
creator:jyoti_rolla | HAS_VERIFIED_PAID | NONE_IN_LAST_30 | Verified | No #ad / paid partnership / sponsored-use-code text retrieved in first 30 captions/narratives | 2026-11-28
creator:jyoti_rolla | HAS_BRAND_SAFETY_FLAG | Caution - efficacy claims in hair-care demos | Likely | Parachute / BBLUNT before-after claims | 2026-11-28
creator:jyoti_rolla | HAS_BRAND_SAFETY_FLAG | Caution - alcohol prop + swimwear comparison | Likely | Shakira vs Patola reel 2025-12-22, wine glass | 2025-12-22
creator:jyoti_rolla | HAS_BRAND_SAFETY_FLAG | Caution - background audio profanity in salon reel | Likely | Vinod reel 2026-10-21, hip-hop track with one profane word | 2026-10-21
creator:jyoti_rolla | IDEAL_FOR_CATEGORY | Fashion, Ethnic Wear, Beauty, Hair Care, Jewellery | Suggestion_NOT_Fact | Pitch suggestion - B-demo history | 2026-11-28
creator:jyoti_rolla | IDEAL_FOR_CATEGORY | Home Appliances, Smart Home, Wellness Tech | Suggestion_NOT_Fact | Pitch suggestion - Ledvance / AIFE demos | 2026-11-28
creator:jyoti_rolla | IDEAL_FOR_CATEGORY | Travel, Resorts, Salons | Suggestion_NOT_Fact | Pitch suggestion - resort / salon demos | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_109_jyoti_rolla",
  "name": "Jyoti Rolla",
  "handles": {"instagram": "jyotirolla", "youtube": "JyotiRolla", "facebook": "jyotirollafa", "snapchat": "jyotirolla1"},
  "team": "CAP",
  "roster_type": "Exclusive",
  "city": {"value": "CONFLICT_Mumbai_vs_Navi_Mumbai", "confidence": "Conflict"},
  "categories": ["Fashion", "Beauty", "Lifestyle", "Travel"],
  "instagram_followers_roster_2026_11_16": 62355,
  "instagram_followers_2026_11_28": 62000,
  "youtube_subscribers_roster_2026_11_16": 3700,
  "youtube_subscribers_bio_claim": 5400,
  "last30_instagram": {"A_verified_paid": 0, "B_likely": 15, "C_not_sponsored": 15, "total": 30, "match": true},
  "verified_paid_last30": [],
  "likely_brands_last30": ["AIFE R1 Smart Ring", "Ledvance", "Libas", "BBLUNT", "Parachute Advanced", "AceAura", "CRD Jewellers", "Myntra", "The Mountain Karjat", "Prathamesh Go Crazy Resort", "Sinhagad Bliss Resort", "Vinod Hair Studio", "Assta Beauty Zone", "vTease Salon", "Multi-brand GRWM"],
  "brand_safety": "Caution",
  "age_dob_pronouns": "UNKNOWN"
}
```

## 4. Brand Evidence

### 4A. Layer A - Verified Paid - Last 30 + History
| Date | Platform | Brand | Evidence | Type |
|---|---|---|---|---|
| NONE | Instagram Last 30 | NONE | No #ad / paid partnership / sponsored-use-code text retrieved in captions/narratives for first 30 | A = 0 |
| NONE | YouTube sample | NONE | Two YouTube descriptions found state "This is not a sponsored video" - see 4D | A = 0 in sample |

**Note:** Libas (2026-07-22) and BBLUNT (2026-07-13) narratives use the word "sponsored". They are counted as B, not A, because no literal #ad / paid-partnership label / use-code text was retrieved from the caption itself. Do not upgrade to A without caption verification.

### 4B. Layer B - Likely - History + Last 30
| Date | Platform | Brand | Evidence | Type |
|---|---|---|---|---|
| 2026-10-26 | Instagram | AIFE R1 Smart Ring | Full-day demo, app metrics, co-authored @aife_global | B |
| 2026-10-09 | Instagram | Ledvance | Full fan demo, Buy CTA, brand end card, co-authored | B |
| 2026-09-28 | Instagram | Myntra | Creator School / Big Fashion Festival, affiliate commission promo | B |
| 2026-09-10 | Instagram | The Mountain Karjat | Full resort tour, co-authored | B |
| 2026-09-02 | Instagram | CRD Jewellers | Full earring demo, branded boxes, co-authored | B |
| 2026-08-14 | Instagram | vTease Salon Vashi | Hair colour transformation, salon tagged Navi Mumbai | B |
| 2026-08-09 | Instagram | Multi-brand GRWM | d'Alba + L'Oreal + Charlotte Tilbury + MARS + Dream Beauty + Nykaa + Plum, full demo | B - ONE post |
| 2026-08-04 | Instagram | Prathamesh Go Crazy Resort | Full tour reel, co-authored | B |
| 2026-07-26 | Instagram | Sinhagad Bliss Resort | Full tour reel, co-authored | B |
| 2026-07-22 | Instagram | Libas | Sponsored wording in narrative, saree demo, comment-for-link | B |
| 2026-07-13 | Instagram | BBLUNT | Sponsored wording in narrative, testimonial, discount CTA | B |
| 2026-07-05 | Instagram | AceAura | 4-piece haul, shop CTA, co-authored | B |
| 2026-07-01 | Instagram | Parachute Advanced | 30-day serum demo, before/after, comment-for-link | B |
| 2026-10-21 | Instagram | Vinod Hair Studio / L'Oreal Professionnel | Salon transformation, products shown, co-authored | B |
| 2026-10-14 | Instagram | Assta Beauty Zone | Nail-service demo, co-authored | B |

### 4C. Layer A/B/C - Last 30 Instagram - DATE | URL | BRAND | TYPE
**Method:** fetch_posts IG @jyotirolla, INSTAGRAM, limit 50, since 2024-01-01, sorted creation_time DESC. First 30 = 2026-11-08 to 2026-07-01. View_posts checked for brand-heavy candidates. A requires literal #ad / paid partnership / sponsored label / use code in retrieved caption. B = full demo / dedicated promo, no disclosure retrieved. C = not sponsored / no brand demo.
**Result for first 30:** A = 0, B = 15, C = 15, Total = 30, Match = YES.
**Confidence:** Likely, not Verified, because most captions were empty in fetch; classification uses narratives + view_posts for brand candidates. Full caption re-check needed to upgrade any B to A.

- 2026-11-08 | https://www.instagram.com/p/DffW7w3jyIj/ | NONE FOUND | C
- 2026-11-06 | https://www.instagram.com/reel/DfY4jXbNtkx/ | NONE FOUND | C - co-author @miss.nehathakurofficial, Diwali party
- 2026-10-27 | https://www.instagram.com/p/De_HFZAAmgW/ | GIA / MomsLeague Global | C - event attendance, not a product demo
- 2026-10-26 | https://www.instagram.com/reel/De9PWQUtgkk/ | AIFE R1 Smart Ring | B
- 2026-10-21 | https://www.instagram.com/reel/DewB69ctiBu/ | Vinod Hair Studio / L'Oreal Professionnel | B
- 2026-10-17 | https://www.instagram.com/reel/DelTxYbNDLP/ | NONE FOUND | C - outfit transition
- 2026-10-14 | https://www.instagram.com/reel/Deedi9kvJ3f/ | Assta Beauty Zone | B
- 2026-10-09 | https://www.instagram.com/reel/DeRTIzxNanB/ | Ledvance | B
- 2026-09-28 | https://www.instagram.com/reel/Dd0mIa4t9Nb/ | Myntra | B - affiliate / event promo
- 2026-09-23 | https://www.instagram.com/reel/Ddobk2Wo1Vj/ | NONE FOUND | C - Ganesh Chaturthi collab
- 2026-09-19 | https://www.instagram.com/reel/DdcsXFizylp/ | NONE FOUND | C - Ganesh Chaturthi selfie
- 2026-09-14 | https://www.instagram.com/p/DdQSv8gja9-/ | NONE FOUND | C - Ganesh Chaturthi portraits, Navi Mumbai
- 2026-09-10 | https://www.instagram.com/reel/DdHPwUHtX-8/ | The Mountain Karjat | B
- 2026-09-08 | https://www.instagram.com/p/DdBxxUEjWBH/ | NONE FOUND | C - car selfie
- 2026-09-02 | https://www.instagram.com/reel/DcyTtQzNs1q/ | CRD Jewellers | B
- 2026-09-01 | https://www.instagram.com/p/Dcu-7CSjdPc/ | NONE FOUND | C - mehendi / kurta look
- 2026-08-31 | https://www.instagram.com/reel/DctPBIZtcKv/ | NONE FOUND | C - Janmashtami Radha look
- 2026-08-14 | https://www.instagram.com/reel/DcBs6_kN1Kr/ | vTease Salon Vashi | B
- 2026-08-14 | https://www.instagram.com/p/DcBckgcDXpT/ | Happy Hippie | C - brand anniversary event recap, not a demo
- 2026-08-09 | https://www.instagram.com/p/DbzyhD9NB0T/ | Prathamesh Go Crazy Resort | C - single resort photo, not a full demo
- 2026-08-09 | https://www.instagram.com/reel/DbzozNVMBVu/ | Multi-brand GRWM | B - ONE post, 7 brands named
- 2026-08-04 | https://www.instagram.com/reel/Dbnk0gxNy_Q/ | Prathamesh Go Crazy Resort | B
- 2026-07-28 | https://www.instagram.com/p/DbVNuzkDVY6/ | NONE FOUND | C - monsoon getaway carousel
- 2026-07-26 | https://www.instagram.com/reel/DbQPTbVNi6i/ | Sinhagad Bliss Resort | B
- 2026-07-22 | https://www.instagram.com/reel/DbF_4XuNeU_/ | Libas | B - narrative says sponsored, no literal #ad retrieved
- 2026-07-17 | https://www.instagram.com/reel/Da4gTnatjqi/ | NONE FOUND | C - low-effort daily post
- 2026-07-13 | https://www.instagram.com/reel/Dau-vT5tqWf/ | BBLUNT | B - narrative says sponsored ad, no literal #ad retrieved
- 2026-07-05 | https://www.instagram.com/reel/DaZkWGyN_pY/ | AceAura | B
- 2026-07-04 | https://www.instagram.com/reel/DaW5IeIsDMX/ | NONE FOUND | C - girls pool day
- 2026-07-01 | https://www.instagram.com/reel/DaQHd2zNqlo/ | Parachute Advanced | B

**Extra rows 31-50, for context, NOT counted in Last 30:**
- 2026-06-10 | https://www.instagram.com/reel/DZZxuc6Nt_Z/ | KRNJI | B-like - full ethnic outfit demo, co-authored @krnji_ - HISTORICAL, outside Last 30
- 2026-06-22 | https://www.instagram.com/reel/DZ4_s9NtzlI/ | Amazon Beautyverse 2026 | B-like / event - exhibition vlog - HISTORICAL
- 2026-06-12 | https://www.instagram.com/reel/DZe29VAtApv/ | Unnamed kurti | B-like - comment-for-link haul, brand not named in narrative - HISTORICAL, needs caption check
- Other 31-50 rows are travel / GRWM / selfie / highlight items; they were not fully A/B/C-classified, so no full-50 A/B/C total is claimed. See Section 9.

### 4D. Layer A - YouTube - PARTIAL
**Method:** Web search for Jyoti Rolla YouTube #ad / sponsored, plus YouTube description snippets in search results.
**Result:** A = 0 verified in sample. Two descriptions explicitly state "This is not a sponsored video. All products shown in this video are purchased by me" - for "My hair care routine for healthy hair" and "Get ready to slay with your Festival Makeup look!". Other descriptions show Amazon / Wishlink affiliate-style links and rolla.jyoti@gmail.com for PR, but no #ad text retrieved. Full YouTube Last 30 descriptions not scraped - mark PARTIAL.
**YouTube content for context:** Makeup tutorials (Beauty Glazed gold eyeshadow, festival makeup), hair-care routine, winter after-shower routine, Makeup Revolution palette first impression, Vlogmax 2023 fashion/lifestyle. No verified paid YouTube deal found.

### 4E. Brand History Summary for Pitching
- Past Likely (B): 15 B posts in Last 30 alone - unusually brand-dense. Strongest demo proof: AIFE, Ledvance, Libas, BBLUNT, Parachute, AceAura, CRD, Myntra, 3 resorts, 3 salons.
- Past Verified Paid (A): NONE verified. Do not pitch her as "previously paid by X" without caption verification.
- Competitor conflict: Check B-brand exclusivity before pitching direct competitors - e.g. do not pitch a competing smart ring, fan, ethnic-wear, hair-care, jewellery, resort, or salon brand without checking whether any B demo was paid + exclusive. Exclusivity UNKNOWN.
- Affiliate signal: Myntra Creator School affiliate promo + Amazon / Wishlink links in YouTube descriptions suggest affiliate / link monetisation is already in use - verify terms before a paid deal.

## 5. Content DNA - For Chatbot Retrieval

- Instagram: Fashion try-on / haul, GRWM makeup, ethnic wear (lehenga, saree, kurti, Radha look), festive (Diwali, Ganesh Chaturthi, Janmashtami), beauty (hair colour, nails, hair-fall testimonials), travel / resort tours (Karjat, Pune-area resorts), event coverage (GIA, Myntra, Happy Hippie, Amazon Beautyverse).
- YouTube: Makeup tutorials, hair-care routine, winter skincare/hair routine, palette reviews, Vlogmax fashion/lifestyle vlogs.
- Formats: Reels (dominant), carousels / photo dumps, GRWM, before-after testimonials, full product demos, resort tours.
- Posting: Fetch returned 50 posts spanning 2026-11-08 to 2026-04-28 - dense Jul-Nov 2026. Content_search also shows earlier posts (2024-12 to 2026-09) - e.g. Radio City Reelstars / Micron Crucial promo 2025-07-11, Scarlett luxury beauty event 2025-03-09, Fiama Breakfast for Skin event 2025-03-19.
- Languages: Hindi + English + Hinglish. Captions / speech mix Hindi-English.
- Audience signals: Comments in sampled posts are overwhelmingly complimentary (outfit / look praise, link requests "comment for link"). No audience demographic split (age / gender / city) verified - see Section 7.
- Earlier brand/event history (content_search, not in Last 30): Radio City Reelstars Season 2 co-powered by Micron Crucial (2025-07-11, promotional announcement), Scarlett event (2025-03-09), Fiama event (2025-03-19). These are event / promo coverage, not counted as Verified Paid.

## 6. Brand Safety - Structured

```yaml
brand_safety: Caution
flags:
  - id: flag_001
    date: 2026-07-01
    url: https://www.instagram.com/reel/DaQHd2zNqlo/
    issue: Hair-growth serum before/after + efficacy framing; creator claim, not substantiated in retrieved data
    impact: Beauty / health brands must verify efficacy claims + disclosure before reuse
  - id: flag_002
    date: 2026-07-13
    url: https://www.instagram.com/reel/Dau-vT5tqWf/
    issue: BBLUNT testimonial includes a specific percentage reduction claim in narrative; treat as creator claim, do not repeat as fact
    impact: Same as flag_001 - claims + disclosure check
  - id: flag_003
    date: 2025-12-22
    url: https://www.instagram.com/reel/DSkY2jMjXjo/
    issue: Swimsuit vs saree comparison reel, wine glass visible as prop
    impact: Review for alcohol-adjacent / modest / family brands; no drinking shown in narrative
  - id: flag_004
    date: 2026-10-21
    url: https://www.instagram.com/reel/DewB69ctiBu/
    issue: Background hip-hop track contains one profane word; not creator speech in narrative
    impact: Audio check for family / kids brands
  - id: flag_005
    date: multiple
    issue: Frequent comment-for-link / affiliate-style CTAs with no disclosure retrieved in captions
    impact: Disclosure compliance check before any paid deal - require #ad / paid partnership labelling
controversies_found: NONE in news / web search
apologies_found: NONE
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Exact DOB / Age | UNKNOWN | Web search + bio + content | Not publicly stated by creator. Content_search narrative saying "late twenties" is a tool inference, REJECTED - not a creator statement. Do not use. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated. Do not assume from content. |
| Height | UNKNOWN | Web search + bio + content | No height stated. No verified source. |
| Education | UNKNOWN | Web search + bio + content | No education stated. No verified source. |
| Hometown | UNKNOWN | Bio + roster + content | Roster Navi Mumbai vs bio Mumbai is current-city conflict, not hometown proof. Hometown not stated. |
| Current city Verified | CONFLICT | Roster + bio + content | Roster Navi Mumbai, bio Mumbai, content shows both Mumbai and Navi Mumbai tags. Use Mumbai metro, city-level only. |
| Manager | UNKNOWN | IG bio fetched - no manager listed | No manager found in bio or verified search. Do not invent. |
| Rates / Availability | UNKNOWN | Bio + descriptions | Only public PR email found. No rate card published. |
| Audience demographics | UNKNOWN | Trackers + fetch + web | theyouthtalks claims 70% women 18-34 Tier-1 - REJECTED as unverified third-party estimate, conflicts with follower count. No verified demographic split. |
| IG followers 500K+ | REJECTED | theyouthtalks page claims 500K+ followers, 25K-40K likes/post | Conflicts with profile fetch 62K followers + fetch engagement ~100 likes. REJECTED - do not use 500K. Use roster 62355 / profile 62K. |
| TikTok / Pinterest | UNKNOWN | YouTube descriptions + search | YouTube description lists Pinterest /_created - incomplete handle, REJECTED as unverified. No verified TikTok found. |
| YouTube Last 30 paid audit | PARTIAL | Web search #ad / sponsored, 2 not-sponsored disclaimers found | Full 30 YouTube descriptions not scraped. Mark PARTIAL. |
| Instagram full captions | PARTIAL | Fetch + view_posts for brand candidates | Captions empty for most posts in fetch. Narratives used as proxy. Full caption check needed to upgrade any B to A. |
| B-brand deal terms / exclusivity | UNKNOWN | Narratives + search | No fee, duration, exclusivity disclosed publicly. Do not invent. |
| Awards / TV / Film | UNKNOWN | Web search | No award / TV / film found. Mark UNKNOWN, not zero. |

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Jyoti worked with any brand before? A: No VERIFIED PAID (A) deal in Last 30 Instagram or YouTube sample. 15 LIKELY (B) demos in Last 30 - AIFE, Ledvance, Libas, BBLUNT, Parachute, AceAura, CRD, Myntra, 3 resorts, 3 salons, multi-brand GRWM. Verify captions before calling any paid.
- Q: What is her best content for a fashion brand? A: Ethnic try-on / haul + GRWM - Libas saree demo, AceAura haul, KRNJI ethnic reel (historical), festive lehenga / saree content.
- Q: What is her best content for a beauty brand? A: Hair-care testimonials (Parachute, BBLUNT), hair colour salon transformations, nail demos, GRWM multi-product demos - but efficacy claims need review.
- Q: Is she safe for a family brand? A: Caution - review wine-glass prop reel, background-audio profanity in salon reel, and efficacy-claim reels before pitch. No controversy found.
- Q: Where is she based? A: CONFLICT - Roster Navi Mumbai vs bio Mumbai, India. Use Mumbai metro, city-level only.
- Q: How to contact? A: Public PR email in YouTube descriptions. No manager verified. Internal roster contact is internal only - not in this file.
- Q: How big is she? A: IG ~62K (roster 62355, profile 62K). YouTube roster 3700 vs bio claim 5400 - CONFLICT. Do not use 500K third-party claim.

## 9. Audit + Counts

- Instagram fetch: Fetched = 50, First 30 classified = 30, A = 0, B = 15, C = 15, Total = 30, Match = YES.
- Instagram Last 30 window: 2026-11-08 to 2026-07-01.
- Instagram rows 31-50: Fetched but NOT fully A/B/C-classified; notable B-like historical items listed in 4C (KRNJI, Amazon Beautyverse, unnamed kurti haul). No full-50 A/B/C total claimed - PARTIAL for 31-50.
- YouTube paid sample: Descriptions searched, A = 0 verified, 2x "not a sponsored video" disclaimers found, Confidence = Partial (full 30 not scraped).
- Creator collabs distinct in Last 30: Co-authors include @aife_global, @ledvance.india, @momsleagueglobal, @asstabeautyzone, @crdjewellers.online, @themountain.karjat, @prathamesh_gocrazy_resort, @sinhagad_bliss, @vteasesalonvashi, @miss.nehathakurofficial, @anjushabhattacharyya, @jyotisidequest, @polle4envy. Salon / resort co-authors are venue accounts, not creator collabs - distinguish in pitch.
- COUNT_MISMATCH_FLAG: NONE for Instagram Last 30. FLAG for YouTube Last 30 PARTIAL + Instagram captions PARTIAL + City CONFLICT + YT subs CONFLICT.
- Changed counts: First run for this creator, no re-run. If second run differs, log both, do not overwrite.
- Missing / UNKNOWN list: See Section 7.
- MISSING_URL_TO_VERIFY: Full Instagram captions for all 15 B posts (to upgrade B to A), full YouTube 30 descriptions, city verification, B-brand deal terms.

## 10. Sources

- Roster baseline 16 Nov 2026 - internal file: Exclusive, Team CAP, Navi Mumbai, IG 62355, YT 3700.
- Instagram profile fetched 28 Nov 2026 - @jyotirolla, 62K followers, 1.3K posts, bio Fashion | Beauty | Lifestyle, Mumbai, India, Snapchat 141000, Youtube 5400.
- Instagram fetch 50 posts - since 2024-01-01, sorted creation_time DESC, first 30 2026-11-08 to 2026-07-01.
- view_posts for brand-heavy candidates in first 30 - AIFE, Ledvance, Libas, BBLUNT, AceAura, Parachute, CRD, Myntra, resorts, salons, GIA, Happy Hippie, GRWM.
- content_search @jyotirolla - 19 results on page 1, total 79 - Radio City / Micron Crucial, Scarlett, Fiama, Parachute, Shakira vs Patola, Delhi GRWM, road-trip carousel.
- Web search - Jyoti Rolla Instagram / YouTube / Navi Mumbai - Feedspot bio, findglocal UnhiddenGlow, Snapchat @jyotirolla1, Limurse Mumbai.
- Web search - YouTube #ad / sponsored - 2x "not a sponsored video" disclaimers, Amazon / Wishlink links, rolla.jyoti@gmail.com, jyotirolla.com.
- Web search - theyouthtalks 500K claim - REJECTED, conflicts with profile fetch.

---
# END OF FILE - This file is the single source of truth for Creator 109 for chatbot ingestion.
