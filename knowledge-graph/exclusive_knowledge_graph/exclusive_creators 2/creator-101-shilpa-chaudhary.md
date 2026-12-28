---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 101
# File format: Markdown + YAML frontmatter + Triples + JSON. Designed for RAG / chatbot ingestion.
# Rule: UNKNOWN = searched, not found, or found candidate REJECTED as different person. Never invented.
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_101_shilpa_chaudhary
id: creator_101_shilpa_chaudhary
type: creator
name: Shilpa Chaudhary
stage_names: ["SHILPA CHAUDHARY✨", "LongHairUnicorn", "Long Hair Unicorn"]
handles:
  instagram: "@_shilpa7799"
  youtube: "@shilpachaudharyvlogs"
  youtube_secondary_likely: "@longhairunicorn"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
  facebook: UNKNOWN
roster:
  type: Exclusive
  team: CAP
  location_roster: Gurugram & Delhi
  instagram_followers_roster_2026_11_16: 1073739
  youtube_subscribers_roster_2026_11_16: 1160000
  management: UNKNOWN
  dedup_status: UNKNOWN
  dedup_checked: 2026-11-28
current_metrics_checked_2026_11_28:
  instagram_followers: 1100000
  instagram_following: 110
  instagram_posts: 1200
  instagram_bio: "Youtuber || LongHairUnicorn🦄 📍🇮🇳 🇦🇪 Team : @opraah.in Work : shilpachaudharyshorts@gmail.com ¤ PAGE LINK's👇"
  instagram_verified: true
  youtube_subscribers_range: "1160000"
  youtube_total_views_range: "721315607 to 721759088"
  youtube_videos_range: "1753 to 1758"
  youtube_joined: "2021-07-03 per vidIQ"
confidence_policy: "Verified = roster or own post/profile or tracker with date. Likely = bio + content + roster agree, or full brand demo with no disclosure (B). Unknown = searched, no verified source, or candidate rejected."
---

# Creator 101 - Shilpa Chaudhary / LongHairUnicorn - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_101_shilpa_chaudhary | Verified | roster | 2026-11-16 |
| real_name | Shilpa Chaudhary | Verified | roster + Instagram profile | 2026-11-28 |
| stage_name | SHILPA CHAUDHARY✨ / LongHairUnicorn | Verified | Instagram profile bio + name | 2026-11-28 |
| instagram_handle | @_shilpa7799 | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | @shilpachaudharyvlogs | Verified | Instagram profile website link + vidIQ / trackers | 2026-11-28 |
| youtube_secondary | @longhairunicorn (Fashion & Lifestyle) | Likely | YouTube descriptions in web search results | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | CAP | Verified | roster | 2026-11-16 |
| current_city | Delhi | Likely | Roster Delhi + trackers Delhi / New Delhi + own Delhi content (Qutub Minar, Jan 2026) | 2026-11-28 |
| roster_location | Gurugram & Delhi | Verified | roster | 2026-11-16 |
| travel_base_note | Dubai travel is frequent in content; NOT proven as residence | Likely | Bio flags India + UAE + repeated Dubai travel reels | 2026-11-28 |
| birth_month | June (own reel on-screen text: born in June) | Likely | Instagram reel 2026-11-26 narrative | 2026-11-26 |
| exact_dob | UNKNOWN | Unknown | See Section 7 - one low-quality bio site claims 9 June 1997, NOT own statement, REJECTED as Verified | 2026-11-28 |
| age | UNKNOWN | Unknown | No age publicly stated by creator in verified source | 2026-11-28 |
| height | UNKNOWN | Unknown | No public source found | 2026-11-28 |
| education | UNKNOWN | Unknown | No public source found | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator; do not assume | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator; same-name marriage/engagement titles are different creators / unverified | 2026-11-28 |
| languages | Hindi + English | Verified | Content narratives: Hindi/Urdu speech + English titles / captions | 2026-11-28 |
| primary_category | Beauty / Long Hair | Verified | Bio LongHairUnicorn + 365-day hairstyle series + trackers Fashion/Beauty | 2026-11-28 |
| secondary_categories | Fashion, Ethnic Wear, Lifestyle, Travel, Daily Vlogs | Verified | Instagram fetch + YouTube titles | 2026-11-28 |
| manager_team | @opraah.in | Verified | Instagram bio: Team : @opraah.in | 2026-11-28 |
| public_biz_email | shilpachaudharyshorts@gmail.com | Verified | Public Instagram bio: Work : | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | Caution | Likely | See Section 6 - undisclosed promo pattern + financial / real-estate / health claims | 2026-11-28 |

## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:shilpa_chaudhary
type: Creator
name: Shilpa Chaudhary
aliases: [SHILPA CHAUDHARY✨, LongHairUnicorn, Long Hair Unicorn]
handles:
  instagram: _shilpa7799
  youtube: shilpachaudharyvlogs
  youtube_secondary_likely: longhairunicorn
team: CAP
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: _shilpa7799
  followers_2026_11_16: 1073739
  followers_2026_11_28: 1100000
  following: 110
  posts: 1200
  verified: true
- entity_id: platform:youtube
  type: Platform
  handle: shilpachaudharyvlogs
  subscribers_2026_11_16: 1160000
  subscribers_2026_11_28: 1160000
  total_views: 721315607_to_721759088
  videos: 1753_to_1758
  joined: 2021-07-03_per_vidIQ
```

### 2.3 Manager / Team Entity
```yaml
entity_id: org:opraah_in
type: Team
name: Opraah
handle: "@opraah.in"
relationship: TEAM creator:shilpa_chaudhary
source: Instagram bio
confidence: Verified
note: One content-search caption also credits @opraahfx - treat as variant / separate credit, do not merge without verification
```

### 2.4 City Entities (city-level only)
```yaml
- entity_id: place:delhi
  type: City
  name: Delhi
  confidence: Likely
  evidence: [roster Delhi, trackers Delhi/New Delhi, Qutub Minar Delhi carousel 2026-01-08]
  exact_address: UNKNOWN_NEVER_COLLECT
- entity_id: place:gurugram
  type: City
  name: Gurugram
  confidence: Verified_as_roster_location_only
  evidence: [roster Gurugram & Delhi]
  note: Roster location is NOT proof of residence; PARQ Gurugram promo is brand content, not residence proof
  exact_address: UNKNOWN_NEVER_COLLECT
- entity_id: place:dubai
  type: City
  name: Dubai
  confidence: Likely_as_frequent_travel_only
  evidence: [bio flag UAE, repeated Dubai travel reels Nov 2026, Dubai shopping / Marina]
  note: Travel destination, NOT proven residence
  exact_address: UNKNOWN_NEVER_COLLECT
```

### 2.5 Brand Entities - Likely Paid (B) in Last 30 IG - NOT Verified Paid (A)
```yaml
- entity_id: brand:musk_grandeur1
  type: Brand
  handle: "@musk_grandeur1"
  name: MUSK | Bridal | Luxury Formal
  relationship_to_creator: LIKELY_BRAND_COLLAB_B_NOT_VERIFIED_PAID
  evidence: Coauthored IG 2026-11-22 + 2026-11-21, full bridal outfit showcase
- entity_id: brand:bespoke_by_tarun_vikas
  type: Brand
  handle: "@bespoke_by_tarun_vikas"
  relationship_to_creator: LIKELY_BRAND_COLLAB_B_NOT_VERIFIED_PAID
  evidence: Coauthored IG 2026-11-18, full maroon saree showcase
- entity_id: brand:radhika_boutique
  type: Brand
  handle: "@radhikabutic01"
  name: RADHIKA BOUTIQUE
  relationship_to_creator: LIKELY_BRAND_COLLAB_B_NOT_VERIFIED_PAID
  evidence: Brand-authored IG 2026-11-16, full red lehenga showcase, coauthor Shilpa
- entity_id: brand:rrania_boutique
  type: Brand
  handle: "@rraniaboutique"
  name: Rania / RRANIA Pakistani designer wear
  relationship_to_creator: LIKELY_BRAND_COLLAB_B_NOT_VERIFIED_PAID
  evidence: Coauthored IG 2026-11-04, talks to camera, free shipping / tailoring claim, models 2 suits
- entity_id: brand:sabhyata
  type: Brand
  handle: "@sabhyataclothing"
  name: Sabhyata
  relationship_to_creator: LIKELY_BRAND_COLLAB_B_NOT_VERIFIED_PAID
  evidence: Coauthored IG 2026-10-30, FESTIVE SALE 50% off promo, models 3 outfits
- entity_id: brand:savana_by_urbanic
  type: Brand
  name: Savana by Urbanic
  relationship_to_creator: LIKELY_BRAND_COLLAB_B_NOT_VERIFIED_PAID
  evidence: IG 2026-10-26 SAVANA HAUL, 5 outfits, Holiday Season Sale mention
- entity_id: brand:jio
  type: Brand
  name: Jio / Jio Platforms
  relationship_to_creator: LIKELY_BRAND_FEATURE_B_NOT_VERIFIED_PAID
  evidence: IG 2026-10-26, full Jio IPO / data-traffic feature, no disclosure in narrative
- entity_id: brand:shrd
  type: Brand
  handle: "@shrd.in"
  name: SH-RD Scalp Care
  relationship_to_creator: LIKELY_BRAND_COLLAB_B_NOT_VERIFIED_PAID
  evidence: Coauthored IG 2026-10-23, promotional launch, scalp analysis, product display
- entity_id: brand:house_of_banni
  type: Brand
  handle: "@house_of_banni"
  relationship_to_creator: LIKELY_BRAND_COLLAB_B_NOT_VERIFIED_PAID
  evidence: Coauthored IG 2026-10-21, Karwa Chauth unboxing + try-on
- entity_id: brand:dramz_closet
  type: Brand
  handle: "@dramz_closet"
  relationship_to_creator: LIKELY_BRAND_COLLAB_B_NOT_VERIFIED_PAID
  evidence: Coauthored IG 2026-10-21, WEDDING & FESTIVE BAGS collection presentation
- entity_id: brand:mars_cosmetics
  type: Brand
  name: MARS
  relationship_to_creator: LIKELY_BRAND_EVENT_B_NOT_VERIFIED_PAID
  evidence: IG 2026-11-20, MARS x Meta event, makeup try-on, gift bags, promotional tone
```

### 2.6 Brand Entities - Historical Likely (B) - Rows 31-50 IG, Outside Last 30
```yaml
- entity_id: brand:tejkaari
  type: Brand
  handle: "@tejkaari"
  evidence: IG 2026-10-20, presents + models saree from TejKaari
- entity_id: brand:swishin
  type: Brand
  handle: "@swishin.official"
  evidence: IG 2026-10-16, holds + models stack of SWISH'IN outfits
- entity_id: brand:shopdori
  type: Brand
  handle: "@shopdori"
  name: DORI
  evidence: IG 2026-10-15, models 7 coordinated outfits
- entity_id: brand:beyond_ethnic
  type: Brand
  handle: "@beyondethnicindia"
  evidence: IG 2026-10-10, coauthor, outfit showcase across 3 looks
- entity_id: brand:conscient_infra
  type: Brand
  handle: "@conscient_infra"
  name: Conscient Infrastructure / PARQ by Conscient
  evidence: IG 2026-10-05, full PARQ Sector 80 Gurugram promo, PAY 25% SAVE 25% offer
- entity_id: brand:ia_wealthdxb
  type: Brand
  handle: "@ia_wealthdxb"
  evidence: IG 2026-10-01, property investment promo for Indians in Dubai, plot price claim
- entity_id: brand:vidhianddhruv
  type: Brand
  handle: "@vidhianddhruv"
  evidence: IG 2026-09-30, presents + models 2 Festive Fits ordered from brand
- entity_id: brand:love_tint
  type: Product
  name: Love Tint (red bottle)
  evidence: IG 2026-09-20, holds bottle to camera, both apply to lips - full product demo
```

### 2.7 Creator-Collaborator / Family Entities (NOT brands)
```yaml
- entity_id: creator:kajalthegreat8
  type: Creator
  collab_evidence: "IG 2026-11-15 birthday for mother, 2026-11-07 Diwali rangoli, 2026-10-10 dance - family / creator, NOT brand"
  platform: Instagram
- entity_id: person:mother
  type: Family
  collab_evidence: "IG 2026-11-15 daughters surprise birthday for mother at home"
  relationship: UNKNOWN - do not name; skit / family roles are not verified identity proof
- entity_id: brand:urbanstree
  type: Brand_coauthor_only
  handle: "@urbanstree"
  note: "Coauthor on IG 2026-11-09 Diwali prep, but narrative shows no brand demo - counted C, NOT B. See Audit."
- entity_id: brand:moonandmei
  type: Brand_coauthor_only
  handle: "@moonandmei"
  note: "Coauthor on IG 2026-11-09 Diwali reel with Radhika Boutique, but narrative shows no brand demo - counted C, NOT B. See Audit."
```

## 3. Triples - Knowledge Graph (Subject | Predicate | Object | Confidence | Source | Date)

```text
creator:shilpa_chaudhary | HAS_STAGE_NAME | LongHairUnicorn | Verified | Instagram bio | 2026-11-28
creator:shilpa_chaudhary | HAS_INSTAGRAM | @_shilpa7799 | Verified | Instagram profile | 2026-11-28
creator:shilpa_chaudhary | HAS_YOUTUBE | @shilpachaudharyvlogs | Verified | Instagram website link + vidIQ | 2026-11-28
creator:shilpa_chaudhary | BELONGS_TO_TEAM | CAP | Verified | Roster | 2026-11-16
creator:shilpa_chaudhary | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:shilpa_chaudhary | HAS_ROSTER_LOCATION | Gurugram & Delhi | Verified | Roster | 2026-11-16
creator:shilpa_chaudhary | LIVES_IN_CITY | Delhi | Likely | Roster + trackers + Delhi content | 2026-11-28
creator:shilpa_chaudhary | TRAVELS_TO_CITY | Dubai | Likely | Repeated Dubai travel reels + bio UAE flag | 2026-11-28
creator:shilpa_chaudhary | SPEAKS_LANGUAGE | Hindi | Verified | Content narratives Hindi/Urdu speech | 2026-11-28
creator:shilpa_chaudhary | SPEAKS_LANGUAGE | English | Verified | Content narratives English titles | 2026-11-28
creator:shilpa_chaudhary | CREATES_CATEGORY | Beauty / Long Hair | Verified | Bio + 365-day hairstyle series | 2026-11-28
creator:shilpa_chaudhary | CREATES_CATEGORY | Fashion / Ethnic Wear | Verified | IG fetch hauls + showcases | 2026-11-28
creator:shilpa_chaudhary | CREATES_CATEGORY | Lifestyle / Daily Vlogs | Verified | YouTube titles + IG daily content | 2026-11-28
creator:shilpa_chaudhary | CREATES_CATEGORY | Travel | Verified | Dubai travel reels Nov 2026 | 2026-11-28
creator:shilpa_chaudhary | CREATES_FORMAT | 365-Day Hairstyle Series | Verified | IG 2025 series 1/365 to 70/365+ | 2026-11-28
creator:shilpa_chaudhary | CREATES_FORMAT | Haul / Unboxing / Try-On | Verified | Savana, SWISH'IN, DORI, House of Banni | 2026-11-28
creator:shilpa_chaudhary | CREATES_FORMAT | Fashion Showcase / GRWM | Verified | IG fetch 50 posts | 2026-11-28
creator:shilpa_chaudhary | IS_TEAMED_WITH | org:opraah_in | Verified | Instagram bio Team | 2026-11-28
creator:shilpa_chaudhary | HAS_PUBLIC_BIZ_EMAIL | shilpachaudharyshorts@gmail.com | Verified | Public bio | 2026-11-28
creator:shilpa_chaudhary | HAS_BIRTH_MONTH | June | Likely | Own reel 2026-11-26 on-screen text born in June | 2026-11-26
creator:shilpa_chaudhary | HAS_PAID_BRAND_DEAL_VERIFIED_A | NONE_FOUND_IN_LAST_30_IG | Likely | Search: 0 #ad / paid / sponsored in fetch narratives + web search | 2026-11-28
creator:shilpa_chaudhary | HAS_LIKELY_BRAND_DEAL_B | brand:musk_grandeur1 | Likely | IG 2026-11-22 + 2026-11-21 coauthored showcase | 2026-11-22
creator:shilpa_chaudhary | HAS_LIKELY_BRAND_DEAL_B | brand:sabhyata | Likely | IG 2026-10-30 sale promo, models 3 outfits | 2026-10-30
creator:shilpa_chaudhary | HAS_LIKELY_BRAND_DEAL_B | brand:savana_by_urbanic | Likely | IG 2026-10-26 SAVANA HAUL 5 outfits | 2026-10-26
creator:shilpa_chaudhary | HAS_LIKELY_BRAND_DEAL_B | brand:jio | Likely | IG 2026-10-26 Jio IPO feature, no disclosure | 2026-10-26
creator:shilpa_chaudhary | HAS_LIKELY_BRAND_DEAL_B | brand:shrd | Likely | IG 2026-10-23 launch event | 2026-10-23
creator:shilpa_chaudhary | HAS_LIKELY_BRAND_DEAL_B | brand:house_of_banni | Likely | IG 2026-10-21 unboxing + try-on | 2026-10-21
creator:shilpa_chaudhary | HAS_LIKELY_BRAND_DEAL_B | brand:conscient_infra | Likely | Historical IG 2026-10-05 PARQ promo, sale offer | 2026-10-05
creator:shilpa_chaudhary | COLLABORATED_WITH | creator:kajalthegreat8 | Verified | IG 2026-11-15, 2026-11-07, 2026-10-10 | 2026-11-15
creator:shilpa_chaudhary | HAS_ORGANIC_MENTION | product:gucci_tote | Verified | IG 2026-10-26 Gucci monogram tote visible, NOT demo | 2026-10-26
creator:shilpa_chaudhary | HAS_ORGANIC_MENTION | product:mahindra_thar | Verified | IG 2026-09-22 poses by black Mahindra Thar, NOT demo | 2026-09-22
creator:shilpa_chaudhary | HAS_BRAND_SAFETY_FLAG | Caution - undisclosed promo pattern (B, no A) | Likely | Last 30 IG: B=12, A=0 | 2026-11-28
creator:shilpa_chaudhary | HAS_BRAND_SAFETY_FLAG | Caution - financial / IPO feature (Jio) | Likely | IG 2026-10-26 | 2026-10-26
creator:shilpa_chaudhary | HAS_BRAND_SAFETY_FLAG | Caution - real-estate / investment promos | Likely | PARQ 2026-10-05 + IAWealth 2026-10-01, historical | 2026-10-05
creator:shilpa_chaudhary | IDEAL_FOR_CATEGORY | Haircare / Beauty | Suggestion_NOT_Fact | Pitch suggestion only | 2026-11-28
creator:shilpa_chaudhary | IDEAL_FOR_CATEGORY | Ethnic Wear / Festive Fashion | Suggestion_NOT_Fact | Pitch suggestion only | 2026-11-28
creator:shilpa_chaudhary | IDEAL_FOR_CATEGORY | Travel / Dubai Tourism | Suggestion_NOT_Fact | Pitch suggestion only | 2026-11-28
creator:shilpa_chaudhary | COMPETES_WITH_BRAND | UNKNOWN | Unknown | No Verified Paid deals, cannot infer conflict; Likely deals do NOT prove exclusivity | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_101_shilpa_chaudhary",
  "name": "Shilpa Chaudhary",
  "stage_names": ["SHILPA CHAUDHARY✨", "LongHairUnicorn"],
  "handles": {"instagram": "_shilpa7799", "youtube": "shilpachaudharyvlogs", "youtube_secondary_likely": "longhairunicorn"},
  "team": "CAP",
  "roster_type": "Exclusive",
  "roster_location": "Gurugram & Delhi",
  "city": {"value": "Delhi", "confidence": "Likely"},
  "categories": ["Beauty / Long Hair", "Fashion", "Ethnic Wear", "Lifestyle", "Travel", "Daily Vlogs"],
  "tags": ["Long Hair", "365 Day Hairstyles", "Haircare", "Ethnic Wear", "Lehenga", "Saree", "Bridal", "Diwali", "Karwa Chauth", "Fashion Haul", "Dubai Travel", "Daily Vlogs", "GRWM", "Hindi", "Delhi"],
  "manager_team": "opraah_in",
  "public_biz_email": "shilpachaudharyshorts@gmail.com",
  "paid_brand_deals_verified_A_last_30_ig": 0,
  "likely_brand_deals_B_last_30_ig": 12,
  "not_sponsored_C_last_30_ig": 18,
  "likely_brand_deals_B_historical_ig_rows_31_50": 10,
  "paid_brand_deals_verified_A_youtube_search": 0,
  "creator_collabs": ["kajalthegreat8"],
  "likely_brands_last_30": ["MUSK Bridal", "Bespoke By Tarun Vikas", "Radhika Boutique", "RRANIA", "Sabhyata", "Savana by Urbanic", "Jio", "SH-RD", "House of Banni", "Dramz Closet", "MARS"],
  "organic_mentions_not_paid": ["Gucci tote", "Mahindra Thar"],
  "brand_safety": "Caution",
  "unknown_fields": ["exact_dob", "age", "height", "education", "gender_pronouns", "relationship", "rates", "audience_demographics", "snapchat", "tiktok", "facebook"]
}
```

## 4. Paid / Brand Audit

### 4A. Method - Last 30 Instagram
**Method:** fetch_posts authors=[@_shilpa7799], platform INSTAGRAM, limit 50, since 2024-01-01. Returned 50 posts, 2026-11-27 to 2026-09-20, sorted newest first. First 30 rows used for Last 30. Narratives + core_insight searched for #ad / paid / sponsored / use code / discount / promo code - 0 hits in fetch data. Web search for "_shilpa7799 #ad sponsored collaboration" found Reelax: "No verified brand collaborations on file" - secondary, not proof. Classification: A = explicit disclosure in available data. B = full demo / haul / sale / launch / brand event, coauthored by brand OR explicit brand promotion, with NO disclosure in available data. C = all other - including outfit showcases with NO brand named, family / travel / festive content, and coauthored posts where narrative shows NO brand demo (Urbanstree, Moon and Mei).
**Counts:** Fetched = 50, First 30 = A 0 + B 12 + C 18 = 30, Match = YES.
**Confidence:** Likely, not Verified, because full Instagram captions were NOT in fetch data - check is on narratives + summaries + web search. Manual caption / paid-partnership-label check in Instagram app is still required before claiming zero Verified Paid, and before confirming any B as paid.

### 4B. Last 30 Instagram - DATE | URL | BRAND | TYPE
- 2026-11-27 | https://www.instagram.com/p/DgP9fKEj07O/ | NONE FOUND | C - black salwar carousel, no brand named
- 2026-11-26 | https://www.instagram.com/reel/DgM-q-fvSYx/ | NONE FOUND | C - mall stroll, born in June on-screen text, Good Earth Living browsing incidental
- 2026-11-24 | https://www.instagram.com/p/DgHwsT9D8kr/ | NONE FOUND | C - evening outing carousel
- 2026-11-22 | https://www.instagram.com/p/DgCS5I4D6e8/ | MUSK | Bridal | Luxury Formal (@musk_grandeur1) | B - coauthored, 11-slide bridal outfit showcase crediting designer, no disclosure in narrative
- 2026-11-21 | https://www.instagram.com/reel/DgAHCy4vbRe/ | MUSK | Bridal | Luxury Formal (@musk_grandeur1) | B - coauthored, full navy Pakistani outfit showcase, no disclosure
- 2026-11-20 | https://www.instagram.com/reel/Df9k3wzPJ40/ | MARS | B - MARS x Meta branded event, makeup try-on, gift bags, promotional tone, no disclosure
- 2026-11-18 | https://www.instagram.com/p/Df4SMuCjzMJ/ | NONE FOUND | C - maroon saree carousel, no brand named
- 2026-11-18 | https://www.instagram.com/reel/Df4PwnUvL_A/ | Bespoke By Tarun Vikas (@bespoke_by_tarun_vikas) | B - coauthored, full maroon saree showcase, no disclosure
- 2026-11-17 | https://www.instagram.com/p/Df093y7D6uC/ | NONE FOUND | C - celebration carousel, family / friends
- 2026-11-16 | https://www.instagram.com/p/DfzPgZWn6CZ/ | RADHIKA BOUTIQUE (@radhikabutic01) | B - brand-authored, Shilpa coauthor, full red lehenga showcase, no disclosure
- 2026-11-15 | https://www.instagram.com/reel/Dfw7Pj9JdHy/ | NONE FOUND | C - creator collab kajalthegreat8, mother birthday, NOT brand
- 2026-11-13 | https://www.instagram.com/p/DfrzppMjywm/ | NONE FOUND | C - blue gown carousel, no brand named
- 2026-11-11 | https://www.instagram.com/p/Dflv6iID9Xs/ | NONE FOUND | C - Diwali carousel, family
- 2026-11-09 | https://www.instagram.com/p/DfhqQWQj9Xs/ | NONE FOUND | C - Diwali fashion carousel, no brand named
- 2026-11-09 | https://www.instagram.com/reel/Dfhb4Y1vVih/ | Urbanstree (@urbanstree) coauthor only | C - Diwali prep, narrative shows NO brand demo; coauthor alone NOT counted B
- 2026-11-09 | https://www.instagram.com/reel/Dfg-M1hPFbh/ | Moon and Mei (@moonandmei) + Radhika Boutique coauthors | C - Diwali prep, narrative shows NO brand demo; coauthor alone NOT counted B
- 2026-11-08 | https://www.instagram.com/reel/DfeJ3DKPE5J/ | NONE FOUND | C - Diwali Bloom flower prep
- 2026-11-07 | https://www.instagram.com/reel/DfcaL-NPPwY/ | NONE FOUND | C - creator collab kajalthegreat8, Diwali rangoli, NOT brand
- 2026-11-05 | https://www.instagram.com/reel/DfXIsICPhnV/ | NONE FOUND | C - Dubai travel montage
- 2026-11-04 | https://www.instagram.com/reel/DfUsbNFvQ_I/ | RRANIA (@rraniaboutique) | B - coauthored, talks to camera, free shipping / tailoring claim, models 2 Pakistani suits, no disclosure
- 2026-11-03 | https://www.instagram.com/p/DfR3ppDDzFk/ | NONE FOUND | C - Dubai Marina carousel
- 2026-11-03 | https://www.instagram.com/reel/DfR18SqPaMA/ | NONE FOUND | C - business-class travel vignette, airline NOT named
- 2026-10-30 | https://www.instagram.com/reel/DfHyTKlCnsq/ | Sabhyata (@sabhyataclothing) | B - coauthored, FESTIVE SALE 50% off, models 3 outfits, no disclosure
- 2026-10-27 | https://www.instagram.com/p/De_yR-vgs-v/ | NONE FOUND | C - Dubai Downtown carousel
- 2026-10-26 | https://www.instagram.com/reel/De9JuWKCPZK/ | Savana by Urbanic | B - SAVANA HAUL, 5 outfits, Holiday Season Sale mention, no disclosure
- 2026-10-26 | https://www.instagram.com/p/De87KSyAnhQ/ | Gucci tote visible | C - organic visible only, NOT demo; Gucci tote + luxury cars, no disclosure / no demo
- 2026-10-26 | https://www.instagram.com/reel/De85kHuC62x/ | Jio | B - full Jio IPO / data-traffic feature, no disclosure in narrative
- 2026-10-23 | https://www.instagram.com/reel/De1MmLACo32/ | SH-RD (@shrd.in) | B - coauthored, promotional launch, scalp analysis, product display, no disclosure
- 2026-10-21 | https://www.instagram.com/reel/DewY0zUPAF6/ | House of Banni (@house_of_banni) | B - coauthored, Karwa Chauth unboxing + try-on, no disclosure
- 2026-10-21 | https://www.instagram.com/reel/Dev4gAWPzE7/ | Dramz Closet (@dramz_closet) | B - coauthored, WEDDING & FESTIVE BAGS collection presentation, no disclosure

**Extra rows 31-50, also checked, Historical Likely B = 10, C = 10, A = 0:**
- 2026-10-20 TejKaari B | 2026-10-16 SWISH'IN B | 2026-10-15 DORI B | 2026-10-10 Beyond Ethnic B | 2026-10-09 kajalthegreat8 C | 2026-10-08 lehenga C | 2026-10-08 Radhika Boutique B | 2026-10-07 Radhika Boutique B - speaks about purchasing from boutique | 2026-10-05 PARQ by Conscient B - full real-estate promo, PAY 25% SAVE 25% | 2026-10-01 IAWealth DXB B - property investment promo | 2026-09-30 Vidhi and Dhruv B | 2026-09-29 Hanfi C - no demo in narrative | 2026-09-28 sarees C | 2026-09-24 Fit Check C | 2026-09-22 Mahindra Thar visible C - organic | 2026-09-20 dare / sister C | 2026-09-20 portrait C | 2026-09-20 portrait C | 2026-09-20 portrait C | 2026-09-20 Love Tint B - holds bottle to camera, applies product

### 4C. Layer A - Paid Brand Collabs - YouTube - PARTIAL
**Method:** Web search for "shilpachaudharyvlogs #ad sponsored" + "Shilpa Chaudhary Vlogs YouTube" + content_search.
**Result:** 0 Verified Paid (#ad / paid partnership) found in search results. vidIQ / IndiTubeDb confirm channel stats only (1.16M subs, 721M+ views, 1,753-1,758 videos), not sponsorships. YouTube search results are heavily polluted by other same-name Shilpa Chaudhary vlog channels - those titles were REJECTED, not attributed to this creator.
**Confidence:** Partial, NOT full Last 30, because full 30 YouTube descriptions were not scraped. Mark PARTIAL - NEEDS MANUAL YOUTUBE DESCRIPTION CHECK before claiming zero for YouTube.
**Historical Paid - YouTube:** NONE VERIFIED. One secondary aggregator (ViralPitch) lists a 2021-09-16 video "Finally Reported Cyber Crime Complaint" with #AD in a hashtag string - original caption NOT verified, so Unverified, NOT counted as A. See Section 7.

### 4D. Layer B - Creator Collabs - Last 30 window
| Collab creator | Platform | Evidence | Date / Window | Type |
|---|---|---|---|---|
| kajalthegreat8 | Instagram | Birthday for mother, Diwali rangoli, dance | 2026-11-15, 2026-11-07, 2026-10-10 | Creator / family collab, NOT brand |
| MUSK Bridal | Instagram | Coauthored bridal showcases | 2026-11-22, 2026-11-21 | Brand collab B, NOT Verified Paid |
| Bespoke By Tarun Vikas | Instagram | Coauthored saree showcase | 2026-11-18 | Brand collab B |

**Total distinct creator collabs found in Last 30:** 1 creator (kajalthegreat8). Brand coauthors are in Section 4B, not counted as creator collabs.

### 4E. Layer C - Organic Mentions - NOT Paid - Do NOT pitch as past brand work
| Mention | Where | Why NOT paid |
|---|---|---|
| Gucci monogram tote | IG 2026-10-26 carousel | Visible clothing / accessory, no demo, no disclosure |
| Mahindra Thar SUV | IG 2026-09-22 reel | Poses by vehicle, no demo, no disclosure |
| Good Earth Living store | IG 2026-11-26 reel | Browsing in store, incidental, no demo |
| Dubai / Burj Khalifa / Dubai Fountain | IG Nov 2026 travel | Travel location, not brand deal |
| Business-class flight | IG 2026-11-03 reel | Airline NOT named, travel vignette |
| YouTube Creator Award plaque | IG 2026-11-09 carousel | Visible in background, platform award, not brand deal |

**Brand history summary for pitching:** Past VERIFIED PAID brand work = NONE VERIFIED in Last 30 IG + YouTube search. Past LIKELY brand work = 12 in Last 30 IG (B) + 10 historical IG (B). That means disclosure must be checked before pitching - do NOT present B brands as confirmed paid deals, and do NOT claim exclusivity / conflict from B alone.

## 5. Content DNA - For Chatbot Retrieval

- Instagram: Long-hair beauty + ethnic fashion. Signature: 365 Day Hairstyles (2025, 1/365 to 70/365+), salon transformations, braids / updos, GRWM, festive lehengas / sarees, Diwali / Karwa Chauth.
- YouTube: Daily vlogs / lifestyle. Signature: 365Days365Vlogs challenge titles in search, daily vlogs, family, travel, Sarojini Nagar haul (secondary listing, title only).
- Travel: Dubai repeated - airport, Marina, Downtown, Burj Khalifa, Dubai Fountain, shopping. Also Himalayan river valley aesthetic post Dec 2025.
- Family / personal: Mother birthday, sister / Kajal collabs, Siberian Husky dog appears repeatedly.
- Audience tone in comments: Overwhelmingly Positive in content_search - admiration for hair / outfits, "didi", requests for outfit / accessory links, hair-care tips. No debate / criticism dominant.
- Top IG in fetch: Engagement varies; content_search shows 47K likes on 2025-05-11 home hair reel, 35K likes on 2026-09-15 travel clip - do NOT present as all-time top without full scrape.

## 6. Brand Safety - Structured

```yaml
brand_safety: Caution
flags:
  - id: flag_001
    date: 2026-10-26
    url: https://www.instagram.com/reel/De85kHuC62x/
    issue: Full Jio IPO / data-traffic feature with investment claims, no disclosure in available narrative
    impact: Financial-content brands must review disclosure + claims before pitch
  - id: flag_002
    date: 2026-10-05
    url: https://www.instagram.com/reel/DeHQ0vHvI1A/
    issue: Historical - PARQ by Conscient real-estate promo, PAY 25% SAVE 25% sale offer
    impact: Real-estate / finance brands - check RERA / offer disclosure, not residence proof
  - id: flag_003
    date: 2026-10-01
    url: https://www.instagram.com/reel/Dd9JPF8v-xa/
    issue: Historical - IAWealth DXB property investment promo, plot price claim
    impact: Investment brands - check claims / disclosure
  - id: flag_004
    date: 2026-10-23
    url: https://www.instagram.com/reel/De1MmLACo32/
    issue: SH-RD scalp-care launch, "world's first scalp care brand" claim, scalp analysis demo
    impact: Health / beauty brands - check health claims
  - id: flag_005
    date: 2026-11-28
    issue: Pattern - 12 Likely (B) brand promos in Last 30, 0 Verified Paid (A) with disclosure in available data
    impact: Disclosure risk - verify paid-partnership labels / captions before using B as paid history
  - id: flag_006
    date: 2024-12-02
    url: https://www.instagram.com/p/DDEnzF9P05p/
    issue: Post in medical setting, audience concern in comments; NO diagnosis stated in source
    impact: Sensitive health imagery - do NOT repeat diagnosis, do NOT speculate; brands should be sensitive
controversies_found: NONE in news / web search 2026-11-28 - absence in search is NOT proof of zero
apologies_found: NONE
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Exact DOB | UNKNOWN | Web search LongHairUnicorn born + own reel | One low-quality bio site (WebPrecis) claims 9 June 1997, Janakpuri, Delhi. NOT own statement, NOT verified source. Own reel only confirms born in June. REJECTED as Verified. Do NOT use 9 June 1997 as fact. |
| Age | UNKNOWN | Bio + posts + web search | No age publicly stated by creator in verified source. Do NOT calculate from unverified DOB claim. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated by creator. Third-party directories list Female - REJECTED as Verified, do not assume pronouns. |
| Relationship / Marriage | UNKNOWN | YouTube + web search | YouTube search is polluted by many same-name Shilpa Chaudhary channels with engagement / marriage titles. Those are DIFFERENT creators / unverified. REJECTED. No marriage / relationship stated by this creator in verified source. |
| Hometown | UNKNOWN | Bio + content + roster | Roster gives Gurugram & Delhi, trackers give Delhi, but hometown != current city / roster. No hometown stated. Janakpuri claim is from same unverified bio site as DOB - REJECTED. |
| Height / Education | UNKNOWN | Web search + bio + content | No height / college / degree stated by creator. |
| Snapchat / TikTok / Facebook | UNKNOWN | Web search + bio | Secondary aggregators list Snapchat shonu0007, TikTok shilpa7799, Facebook shilpa7799 - NOT in own bio, NOT verified. Treat as Unverified, not fact. |
| Audience demographics | UNKNOWN | Comment read + trackers | Trackers give subs/views only, no age/gender/city split. |
| Rates / Availability | UNKNOWN | Bio + descriptions | Only public work email in bio. No rate card published. WhoTag pricing ($22K-$45K packages) is third-party estimate, NOT creator-stated - REJECTED as fact. |
| Awards / TV / Film | UNKNOWN | Web search | YouTube Creator Award plaque visible in one carousel background, but award type / year NOT verified. Mark UNKNOWN, not zero. |
| Instagram full captions | PARTIAL | Fetch + content_search | Captions NOT in fetch data; narratives used as proxy. Manual caption check needed. |
| YouTube Last 30 paid audit | PARTIAL | Web search, no full description scrape | Full 30 descriptions not scraped - YouTube page did not open as scrapeable list. Needs manual check. |
| YT #AD 2021 video | Unverified | ViralPitch secondary listing | Hashtag string includes #AD for 2021 cyber-complaint video, original caption NOT verified. NOT counted as A. |

**Rule for all future creators:** If a fact is UNKNOWN, we MUST list what search was done and what false candidate was rejected. UNKNOWN without search log is not allowed.

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Shilpa worked with any brand before? A: No VERIFIED PAID deal in Last 30 IG + YouTube search 2026-11-28. 12 LIKELY (B) brand promos in Last 30 IG - MUSK, Sabhyata, Savana, Jio, SH-RD, House of Banni, Dramz Closet, RRANIA, Radhika Boutique, Bespoke By Tarun Vikas, MARS - but B is NOT proof of paid. Check captions / labels before pitching as paid history.
- Q: Who has she collabed with? A: Creator collab: kajalthegreat8 (family / creator). Brand coauthors in Last 30 are listed in Section 4B, not creator collabs.
- Q: What is her best content for a hair / beauty brand? A: 365 Day Hairstyles series, salon transformations, GRWM, festive ethnic fashion - hair is the core identity.
- Q: What is her best content for a fashion brand? A: Ethnic wear hauls / try-ons - Savana haul, Sabhyata sale, House of Banni, Radhika Boutique, MUSK bridal - all in Oct-Nov 2026.
- Q: Is she safe for a family brand? A: Caution - review Jio IPO feature, PARQ / IAWealth promos, SH-RD health claims, and disclosure pattern before pitch. Content itself in Last 30 is largely G / PG fashion / festive / travel.
- Q: Where is she based? A: Delhi - Likely, from roster Delhi + trackers Delhi + Delhi content. Roster also lists Gurugram. Dubai is frequent travel, not proven residence.
- Q: How to contact? A: Public work email in bio, plus Team @opraah.in. Internal roster contact is internal only.

## 9. Audit + Counts

- Instagram fetch: Fetched = 50, First 30 = A 0 + B 12 + C 18 = 30, Match = YES.
- Instagram rows 31-50: A 0 + B 10 + C 10 = 20, Match = YES.
- Instagram total fetched 50: A 0 + B 22 + C 28 = 50, Match = YES.
- YouTube paid sample: Web search for #ad / sponsored, Paid Verified = 0, Confidence = Partial, NOT full Last 30 descriptions.
- Creator collabs distinct in Last 30: 1 (kajalthegreat8).
- Likely brands distinct Last 30: 11 (MUSK counted once, plus 10 others).
- COUNT_MISMATCH_FLAG: NONE for IG counts. FLAG for YouTube Last 30 - PARTIAL, not full 30.
- Missing / UNKNOWN list: See Section 7.
- MISSING_URL_TO_VERIFY: Full Instagram captions + paid-partnership labels, full YouTube 30 descriptions.

## 10. Sources

- Roster baseline 16 Nov 2026 - internal file: ID 101, Shilpa Chaudhary, Team CAP, Gurugram & Delhi, IG 1,073,739, YT 1,160,000.
- Instagram profile fetched 28 Nov 2026 - bio, 1.1M followers, 110 following, 1.2K posts, verified, Team @opraah.in, public work email, YT link.
- Instagram fetch 50 posts - 2024-01-01 to 2026-11-27, sorted creation_time DESC, first 30 used for Last 30.
- Content search - Shilpa Chaudhary posts, 365-day series, PARQ, SH-RD, Sabhyata, medical-setting post 2024-12-02, Qutub Minar Delhi 2026-01-08.
- Web search - Feedspot / Reelax / WhoTag / Socialveins / Qoruz / Sparkonomy - handles, Delhi location, 1.1M, Reelax "No verified brand collaborations on file" (secondary).
- Web search - vidIQ / IndiTubeDb - YT 1.16M subs, 721M+ views, 1,753-1,758 videos, joined 2021-07-03.
- Web search - "_shilpa7799 #ad sponsored" - 0 Verified Paid, Reelax note only.
- Web search - "shilpachaudharyvlogs #ad sponsored" - 0 Verified Paid, polluted same-name results rejected.
- Web search - DOB / marriage / Snapchat - false / unverified candidates rejected, see Section 7.

---
# END OF FILE - This file is the single source of truth for Creator 101 for chatbot ingestion.
# Next creator: Do NOT copy this file. Create new file creator_102_*.md with same structure.
