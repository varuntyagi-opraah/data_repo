---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 113
# File format: Markdown + YAML frontmatter + Triples + JSON. Designed for RAG / chatbot ingestion.
# Rule: UNKNOWN = searched, not found, or found candidate REJECTED as different person. Never invented.
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16 (as supplied in task)
# Creator ID: creator_113_mehar_sachdeva
id: creator_113_mehar_sachdeva
type: creator
name: Mehar Sachdeva
stage_names: ["Mehar Sachdeva"]
handles:
  instagram: "@meharsachdevv"
  youtube: UNKNOWN
  twitter_x: UNKNOWN
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: Glam
  location_roster: New Delhi
  instagram_followers_roster_2026_11_16: 141712
  youtube_subscribers_roster_2026_11_16: UNKNOWN
  management: UNKNOWN
  dedup_status: UNKNOWN
  dedup_checked: 2026-11-28
current_metrics_checked_2026_11_28:
  instagram_followers: 140000_approx_from_profile_fetch_rounded
  instagram_following: 2800_approx
  instagram_posts_count: 450
  instagram_verified: true
  instagram_bio: "your girls' girl on the internet <3 | fashion, luxe, beauty, travel & lifestyle | building @saisa.wardrobe | public biz email in bio"
  instagram_country_account_based_in: India
confidence_policy: "Verified = roster or own post/profile or explicit disclosure in post. Likely = bio + content + roster agree, or full brand demo with no disclosure. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 113 - Mehar Sachdeva / Team Glam - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_113_mehar_sachdeva | Verified | roster task | 2026-11-16 |
| real_name | Mehar Sachdeva | Verified | roster + Instagram profile | 2026-11-28 |
| stage_name | Mehar Sachdeva | Verified | Instagram profile | 2026-11-28 |
| instagram_handle | @meharsachdevv | Verified | Instagram profile fetch + roster URL | 2026-11-28 |
| youtube_handle | UNKNOWN | Unknown | Roster blank; web search returned unrelated Sachdeva vlogs - REJECTED | 2026-11-28 |
| type | Exclusive | Verified | roster task | 2026-11-16 |
| team | Glam | Verified | roster task | 2026-11-16 |
| current_city | New Delhi / Delhi | Likely | Roster New Delhi + #delhigirl / #delhigram + Khan Market + Pride Plaza Aerocity New Delhi event | 2026-11-28 |
| hometown | UNKNOWN | Unknown | No hometown stated; roster city != hometown proof | 2026-11-28 |
| age_note | UNKNOWN | Unknown | No age / DOB publicly stated in verified source | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | Birthday reel exists but date ambiguous - see Section 7 | 2026-11-28 |
| height | UNKNOWN | Unknown | No public source found | 2026-11-28 |
| education | UNKNOWN | Unknown | No public source found | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator; bio phrase is not a pronoun statement - do not infer | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Couple-style reels are content, not relationship proof; no relationship publicly stated | 2026-11-28 |
| languages | Hindi + English | Verified | Content narratives: Hindi dialogue + English titles / captions | 2026-11-28 |
| primary_category | Fashion | Verified | Roster Team Glam + bio fashion + content | 2026-11-28 |
| secondary_categories | Beauty, Lifestyle, Travel, Ethnic Wear | Verified | Bio + content | 2026-11-28 |
| own_brand | @saisa.wardrobe | Verified | Instagram bio: building @saisa.wardrobe + Saisa co-author posts + Saisa sales posts | 2026-11-28 |
| manager | UNKNOWN | Unknown | No manager in bio / posts found | 2026-11-28 |
| public_biz_email | In public Instagram bio (see profile fetch) | Verified | Public Instagram bio | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | Caution | Likely | See Section 6 | 2026-11-28 |

## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:mehar_sachdeva
type: Creator
name: Mehar Sachdeva
aliases: [Mehar Sachdeva]
handles:
  instagram: meharsachdevv
  youtube: UNKNOWN
team: Glam
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: meharsachdevv
  followers_roster_2026_11_16: 141712
  followers_profile_fetch_2026_11_28: 140000_approx_rounded
  following_2026_11_28: 2800_approx
  posts_2026_11_28: 450
  verified: true
  country_account_based_in: India
- entity_id: platform:youtube
  type: Platform
  handle: UNKNOWN
  subscribers: UNKNOWN
```

### 2.3 Own-Brand Entity
```yaml
entity_id: org:saisa_wardrobe
type: OwnBrand
name: Saisa Wardrobe
handle: "@saisa.wardrobe"
relationship: FOUNDED_BY / BUILDING creator:mehar_sachdeva
source: Instagram bio + co-author posts 2026-10-23 / 2026-10-20 / 2026-10-12 + sales posts
confidence: Verified
note: Own-brand posts are OWN COMMERCE, not third-party paid. Do not count Saisa as a third-party brand deal.
```

### 2.4 City Entity
```yaml
entity_id: place:new_delhi
type: City
name: New Delhi / Delhi
confidence: Likely
evidence: [roster New Delhi, Delhi hashtags, Khan Market post, Pride Plaza Aerocity New Delhi event]
exact_address: UNKNOWN_NEVER_COLLECT
```

### 2.5 Brand Entities - Last 30 (B = Likely, NOT Verified Paid)
```yaml
- entity_id: brand:sebamed
  type: Brand
  relationship_to_creator: COLLAB_POST_FULL_DEMO_NO_PAID_PROOF
  post: 2026-11-24 reel - Sebamed Moisturising Cream demo, co-author @sebamedindia
  paid_verified: false
  classification: B_Likely
- entity_id: brand:joyun
  type: Brand
  relationship_to_creator: PR_PACKAGE_FULL_DEMO_GIVEAWAY
  post: 2026-11-23 reel - Joyun PR unbox, full product demo, giveaway CTA
  paid_verified: false
  classification: B_Likely
- entity_id: brand:paper_by_kala
  type: Brand
  relationship_to_creator: EVENT_COLLAB_POST_PRODUCT_SHOWCASE
  post: 2026-10-30 carousel - Paper by Kala launch, co-author @paperbykala, product testing
  paid_verified: false
  classification: B_Likely
```

### 2.6 Brand Entities - Historical (Outside Last 30)
```yaml
- entity_id: brand:outzidr
  type: Brand
  relationship_to_creator: VERIFIED_PAID_USE_CODE
  post: 2025-05-16 reel - fit check, product ID + discount code MEHAR15
  paid_verified: true
  classification: Historical_A_Verified_Paid
  evidence: Content-search summary states discount code MEHAR15 in caption
- entity_id: brand:winston_india
  type: Brand
  relationship_to_creator: COLLAB_POST_FULL_DEMO
  post: 2026-10-15 reel - 4-in-1 blow brush tutorial, co-author @winstonindia.co
  paid_verified: false
  classification: Historical_B_Likely
- entity_id: brand:samsung_croma
  type: Brand
  relationship_to_creator: FULL_DEMO_PROMO_OFFERS
  post: 2026-10-19 reel - Samsung Bespoke AI fridge at Croma, cashback / EMI on-screen
  paid_verified: false
  classification: Historical_B_Likely
- entity_id: brand:blue_tokai
  type: Brand
  relationship_to_creator: FULL_DEMO_GIFT_BOX
  post: 2026-10-29 reel - Blue Tokai gift-box build, product list + custom hampers
  paid_verified: false
  classification: Historical_B_Likely
- entity_id: brand:meesho
  type: Brand
  relationship_to_creator: REFERRAL_PROGRAM_PROMO
  post: 2026-10-13 reel - Meesho referral balance screenshot
  paid_verified: false
  classification: Historical_B_Likely
- entity_id: brand:flipkart
  type: Brand
  relationship_to_creator: FREE_CLOTHES_CLAIM_PROMO
  post: 2025-09-25 reel - 'free clothes from Flipkart', comment CTA
  paid_verified: false
  classification: Historical_B_Likely
- entity_id: brand:trost
  type: Brand
  relationship_to_creator: BRAND_TRIP_PRODUCT_SEGMENT
  post: 2026-06-04 reel - Corbett brand trip, Trost gummies unbox / testimonial
  paid_verified: false
  classification: Historical_B_Likely
- entity_id: brand:grand_imperial_hotel_agra
  type: Venue
  relationship_to_creator: COLLAB_POST_STAY_SHOWCASE
  post: 2026-10-22 reel - heritage hotel stay, co-author @hotel_grandimperial
  paid_verified: false
  classification: Historical_B_Likely
```

### 2.7 Creator Collab Entities (NOT Brands)
```yaml
- entity_id: creator:kashish_agarwal
  handle: "@kashishxagarwal"
  posts: 2026-11-10, 2026-11-02 - Diwali group reels, co-author
- entity_id: creator:sanya_chawlaaa
  handle: "@sanyachawlaaa"
  posts: 2026-11-06 - Sri Lanka travel reel, author @sanyachawlaaa, co-author Mehar
- entity_id: org:miss_diva
  handle: "@missdivaorg"
  posts: 2026-10-19 - Miss Diva Top 20 Content Creators carousel, co-author Mehar
```

## 3. Triples (Subject - Predicate - Object | Confidence | Source | Date)

- Mehar Sachdeva - HAS_INSTAGRAM - @meharsachdevv | Verified | Instagram profile | 2026-11-28
- Mehar Sachdeva - ROSTER_TYPE - Exclusive | Verified | roster | 2026-11-16
- Mehar Sachdeva - TEAM - Glam | Verified | roster | 2026-11-16
- Mehar Sachdeva - BASED_IN_CITY - New Delhi / Delhi | Likely | roster + content | 2026-11-28
- Mehar Sachdeva - BUILDING_BRAND - @saisa.wardrobe | Verified | Instagram bio | 2026-11-28
- Mehar Sachdeva - CREATES - Fashion / Beauty / Lifestyle / Travel content | Verified | bio + fetch 50 | 2026-11-28
- Mehar Sachdeva - SELECTED_FOR - Miss Diva Content Creator 2026 Top 50 | Verified | Femina | 2026-11-28
- Mehar Sachdeva - SELECTED_FOR - Miss Diva Content Creator 2026 Top 20 | Likely | @missdivaorg post 2026-10-19 in fetch + Femina Top 50 | 2026-11-28
- Mehar Sachdeva - COLLAB_POST - Sebamed (2026-11-24) | Verified | fetch co-author | 2026-11-28
- Mehar Sachdeva - PR_DEMO - Joyun (2026-11-23) | Verified | fetch + view_posts | 2026-11-28
- Mehar Sachdeva - EVENT_COLLAB_POST - Paper by Kala (2026-10-30) | Verified | fetch co-author | 2026-11-28
- Mehar Sachdeva - VERIFIED_PAID_HISTORICAL - Outzidr via code MEHAR15 (2025-05-16) | Verified | content-search summary (code in caption) | 2026-11-28
- Mehar Sachdeva - YOUTUBE_HANDLE - UNKNOWN | Unknown | roster blank + search rejected unrelated | 2026-11-28
- Mehar Sachdeva - DOB - UNKNOWN | Unknown | no exact DOB stated | 2026-11-28
- Mehar Sachdeva - PRONOUNS - UNKNOWN | Unknown | not publicly stated | 2026-11-28

## 4. JSON (machine-readable)

```json
{
  "creator_id": "creator_113_mehar_sachdeva",
  "name": "Mehar Sachdeva",
  "roster": {"type": "Exclusive", "team": "Glam", "location_roster": "New Delhi", "instagram_followers_roster_2026_11_16": 141712},
  "handles": {"instagram": "@meharsachdevv", "youtube": "UNKNOWN", "twitter_x": "UNKNOWN", "tiktok": "UNKNOWN"},
  "current_metrics_2026_11_28": {"instagram_followers_approx": 140000, "instagram_following_approx": 2800, "instagram_posts": 450, "instagram_verified": true, "country_account_based_in": "India"},
  "categories": ["Fashion", "Beauty", "Lifestyle", "Travel", "Ethnic Wear"],
  "tags": ["fashion", "beauty", "lifestyle", "travel", "ethnic-wear", "grwm", "fit-check", "diwali", "delhi", "miss-diva", "saisa-wardrobe"],
  "own_brand": "@saisa.wardrobe",
  "last30_ig": {"total": 30, "A_verified_paid": 0, "B_likely": 3, "C_not_sponsored": 27, "own_author": 29, "other_author": 1},
  "verified_paid_last30": [],
  "likely_last30": ["Sebamed", "Joyun", "Paper by Kala"],
  "historical_verified_paid": [{"brand": "Outzidr", "date": "2025-05-16", "evidence": "discount code MEHAR15"}],
  "brand_safety": "Caution",
  "dob": "UNKNOWN",
  "pronouns": "UNKNOWN",
  "youtube": "UNKNOWN"
}
```

## 5. Last 30 Instagram - Audit Table (First 30 from fetch, creation_time DESC)

Rule: A = Verified Paid (#ad / paid partnership / sponsored / use code in verified caption/narrative). B = Likely (full demo, no disclosure verified). C = Not Sponsored. Co-author / Collab label alone is NOT counted as proof of payment - hence Sebamed and Paper by Kala are B, not A.
Counts: A = 0, B = 3, C = 27, Total = 30. Match = YES.

| DATE | URL | BRAND | TYPE |
|---|---|---|---|
| 2026-11-27 | https://www.instagram.com/reel/DgPdcZyzwlo/ | None | C |
| 2026-11-24 | https://www.instagram.com/reel/DgIFrF9TbQD/ | Sebamed | B |
| 2026-11-24 | https://www.instagram.com/reel/DgHhMpuzAcX/ | None | C |
| 2026-11-24 | https://www.instagram.com/reel/DgHfyBvzPT9/ | None - GTA 6 organic mention | C |
| 2026-11-23 | https://www.instagram.com/reel/DgGBEMYztHK/ | None | C |
| 2026-11-23 | https://www.instagram.com/reel/DgFrKulJU8O/ | Joyun | B |
| 2026-11-23 | https://www.instagram.com/reel/DgFaKKfz17I/ | None | C |
| 2026-11-19 | https://www.instagram.com/reel/Df7uJulzzZS/ | None | C |
| 2026-11-15 | https://www.instagram.com/reel/DfxYkM9zgjQ/ | None | C |
| 2026-11-15 | https://www.instagram.com/reel/DfxYAQAzEBl/ | None | C |
| 2026-11-13 | https://www.instagram.com/reel/DfrPA_0TcMn/ | None - Avengers / Doctor Doom fan edit | C |
| 2026-11-13 | https://www.instagram.com/reel/DfrL9DbzJfi/ | None | C |
| 2026-11-12 | https://www.instagram.com/p/DfpjKbLk5LX/ | None | C |
| 2026-11-12 | https://www.instagram.com/reel/Dfo6TYTz6ZD/ | None | C |
| 2026-11-10 | https://www.instagram.com/reel/DfkicwrzSzp/ | None - creator collab Kashish Agarwal | C |
| 2026-11-10 | https://www.instagram.com/reel/DfiBD70ywBb/ | None - Dazzcam filter showcase | C |
| 2026-11-09 | https://www.instagram.com/reel/DfhXUniT4ds/ | None - filter showcase | C |
| 2026-11-08 | https://www.instagram.com/reel/DfeXkFfT7rc/ | None | C |
| 2026-11-08 | https://www.instagram.com/reel/Dfc03DizJqW/ | None - Bira beer bottle visible in group shot | C |
| 2026-11-06 | https://www.instagram.com/reel/DfZhpf9TMoB/ | None | C |
| 2026-11-06 | https://www.instagram.com/reel/DfY_sH6I_py/ | None - other author @sanyachawlaaa, co-author Mehar | C |
| 2026-11-06 | https://www.instagram.com/reel/DfYAheTzM45/ | None | C |
| 2026-11-05 | https://www.instagram.com/reel/DfXi1unzSIK/ | None - Dazzcam settings | C |
| 2026-11-03 | https://www.instagram.com/reel/DfSg7ErTo_F/ | None - filter CTA | C |
| 2026-11-03 | https://www.instagram.com/p/DfSdisckwXZ/ | None - Coach bag visible | C |
| 2026-11-03 | https://www.instagram.com/reel/DfR0fe3zTCs/ | None - couple-style reel | C |
| 2026-11-03 | https://www.instagram.com/reel/DfRnQBXznRo/ | None - alcohol bottles visible on table | C |
| 2026-11-02 | https://www.instagram.com/reel/DfP08r1T8eE/ | None - creator collab Kashish Agarwal | C |
| 2026-10-31 | https://www.instagram.com/reel/DfKxIutTsEo/ | None | C |
| 2026-10-30 | https://www.instagram.com/p/DfHmTCNkyap/ | Paper by Kala | B |

### 5.1 Historical Paid / Likely - Outside Last 30 (fetch 31-50 + content-search)

| DATE | URL | BRAND | TYPE |
|---|---|---|---|
| 2026-10-29 | https://www.instagram.com/reel/DfFDHbFxeNX/ | Blue Tokai | B - Historical |
| 2026-10-19 | https://www.instagram.com/reel/DerYLtLz5EB/ | Samsung / Croma | B - Historical |
| 2026-10-15 | https://www.instagram.com/reel/DegisImzVp3/ | Winston India | B - Historical, co-author |
| 2026-10-13 | https://www.instagram.com/reel/DeZ5rHRzIBA/ | Meesho | B - Historical, referral promo |
| 2026-10-22 | https://www.instagram.com/reel/DezSaijTnsz/ | Grand Imperial Hotel Agra | B - Historical, co-author |
| 2025-09-25 | https://www.instagram.com/reel/DPBHPXjk2qw/ | Flipkart | B - Historical |
| 2025-05-16 | https://www.instagram.com/reel/DJtwgNFzaJj/ | Outzidr | A - Historical Verified Paid, code MEHAR15 |
| 2026-06-04 | https://www.instagram.com/reel/DZKuNqypNOn/ | Trost | B - Historical, brand-trip segment |

### 5.2 YouTube #ad

- YouTube handle: UNKNOWN. Roster blank. Web search for Mehar Sachdeva YouTube returned unrelated Sachdeva family vlogs - REJECTED, not this creator.
- YouTube #ad: NONE FOUND - no verified channel, no verified YouTube paid post.
- Do not attribute any YouTube Sachdeva channel to this creator.

## 6. Content DNA - For Chatbot Retrieval

- Instagram: Fashion-first GRWM + fit checks, 90s Bollywood fit checks, ethnic / lehenga / Farshi Salwar, Diwali party group reels, street-food vlogs (Delhi), travel (Sri Lanka, Agra), beauty demos (skincare, hair blowout), filter / Dazzcam showcases, couple / sister challenge reels.
- Own-brand: @saisa.wardrobe - Farshi Salwar co-ord sets, woolen / pashmina kurtis, price-led posts (e.g. budget ethnic sets), comment-for-link / DM-to-order funnel. Own-brand is commerce, not third-party sponsorship.
- Signature formats: GRWM, fit check, transition reels, 'comment for link / filter', Diwali group dance, 'Shanaya-coded' group reels.
- Miss Diva: Top 50 Content Creator 2026 (Femina), Top 20 carousel by @missdivaorg 2026-10-19.
- Audience signals (from content-search comment summaries): link / DM requests for Saisa, giveaway entries for Joyun PR, compliments on looks / outfits. No verified audience demographics.

## 7. Brand Safety - Structured

```yaml
brand_safety: Caution
flags:
  - id: flag_001
    date: 2026-11-23
    url: https://www.instagram.com/reel/DgFrKulJU8O/
    issue: Joyun PR giveaway - follow / tag / share entry mechanic, high-noise comment entries
    impact: Check giveaway compliance before beauty PR / giveaway pitch
  - id: flag_002
    date: 2026-11-08
    url: https://www.instagram.com/reel/Dfc03DizJqW/
    issue: Group Diwali reel - beer bottle visible in group shot
    impact: Alcohol-adjacent visual; review for alcohol / family brands
  - id: flag_003
    date: 2026-11-03
    url: https://www.instagram.com/reel/DfRnQBXznRo/
    issue: Alcohol bottles visible on table in Diwali party reel
    impact: Same as above
  - id: flag_004
    date: 2026-10-30
    url: https://www.instagram.com/p/DfHmTCNkyap/
    issue: Paper by Kala launch - wine / bar scenes in carousel
    impact: Alcohol-adjacent event content
  - id: flag_005
    date: 2026-10-13
    url: https://www.instagram.com/reel/DeZ5rHRzIBA/
    issue: Meesho 'free cash' referral promo + spam / scam-adjacent comments in thread
    impact: Review referral / money-claim language before e-commerce / fintech pitch
  - id: flag_006
    date: 2025-09-25
    url: https://www.instagram.com/reel/DPBHPXjk2qw/
    issue: Flipkart 'free clothes' claim with comment CTA
    impact: Review freebie / money-claim language
  - id: flag_007
    date: 2026-11-27_to_2026-10-30
    url: multiple Last 30 reels
    issue: Frequent body-emphasis fashion posing (crop tops, halter / deep-neck dresses, midriff) - PG-13 tone in tool summaries, no explicit content found
    impact: Tone check for conservative / family brands
controversies_found: NONE in news search
apologies_found: NONE
```

## 8. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Exact DOB | UNKNOWN | Content-search birthday reel + web search | A 2026-07-03 reel's audio says 'it's my birthday' but tool temporal data lists 2026-07-02 and post date != proven birthday. Do NOT use either as DOB. No exact DOB stated. |
| Age | UNKNOWN | Bio + posts + search | No age publicly stated. Do not infer age from alcohol visuals or content. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Bio phrase 'your girls' girl' is not a pronoun statement. Not publicly stated. |
| YouTube | UNKNOWN | Roster blank + web search 'Mehar Sachdeva YouTube' | Results were unrelated Sachdeva family / devotional vlogs. REJECTED - not this creator. No verified YT channel found. |
| Height / Education / Hometown / Relationship | UNKNOWN | Bio + content + search | No public source found. Content roles are not proof. |
| Manager / Agency | UNKNOWN | Bio + posts | No manager in bio; no agency post found. |
| Rates / Availability | UNKNOWN | Bio + posts | Only public biz email in bio found. No rate card published. |
| TikTok / Snapchat / X handles | UNKNOWN | Search | No verified handles found. |
| Awards | PARTIAL | Femina + Miss Diva | Miss Diva Top 50 Verified, Top 20 Likely from @missdivaorg carousel. No other award found. |
| Instagram full captions | PARTIAL | Fetch + view_posts 7 posts | Captions not returned as raw text; narratives / co-author fields used. #ad text NOT verified in Last 30 - hence A=0. Manual caption check needed for full #ad audit. |
| Audience demographics | UNKNOWN | Comment read + profile | No age/gender/city split available. |

**Rule:** If a fact is UNKNOWN, list what search was done and what false candidate was rejected. UNKNOWN without search log is not allowed.

## 9. Chatbot Q&A - Retrieval Examples

- Q: Has Mehar worked with any brand before? A: In Last 30 IG: 0 Verified Paid, 3 Likely (Sebamed, Joyun, Paper by Kala). Historical Verified Paid: Outzidr (2025-05-16, code MEHAR15). Historical Likely: Winston, Samsung/Croma, Blue Tokai, Meesho, Flipkart, Trost, Grand Imperial.
- Q: What is her own brand? A: @saisa.wardrobe - she is building it (bio). Farshi Salwar sets, kurtis. Own-brand posts are not third-party paid.
- Q: Is she safe for a family brand? A: Caution - review alcohol-adjacent Diwali / launch visuals and body-emphasis fashion tone before pitch.
- Q: Where is she based? A: New Delhi / Delhi - Likely, from roster + Delhi content.
- Q: Does she have YouTube? A: UNKNOWN - no verified YouTube channel found; do not attribute unrelated Sachdeva channels to her.
- Q: What is her best content for a fashion / beauty brand? A: GRWM + fit checks, ethnic / Farshi Salwar try-ons, beauty demos (Sebamed, Joyun, Winston), Diwali group reels.
- Q: How to contact? A: Public biz email in Instagram bio. Internal roster contact is internal only. No phone in this dossier.

## 10. Audit + Counts

- Instagram fetch: Fetched = 50, Own = 48, Other = 2 (@sanyachawlaaa 1, @missdivaorg 1), Paid A (fetch 50, Last 30 only) = 0, Paid B (Last 30) = 3, C (Last 30) = 27, Total checked Last 30 = 30, Match = YES.
- First 30 IG: A = 0, B = 3, C = 27, Total = 30, Match = YES.
- YouTube paid sample: Checked = web search, Paid = 0, Confidence = UNKNOWN (no verified channel).
- Creator collabs distinct (Last 30): Kashish Agarwal, Sanya Chawlaaa, Miss Diva org.
- Organic mentions distinct: GTA 6, Avengers / Doctor Doom fan edit, Dazzcam filter, Coach bag, Bira (visible, not endorsed).
- COUNT_MISMATCH_FLAG: NONE for IG Last 30 counts. FLAG: Content-search follower count (150K) differs from profile fetch (140K approx) and roster (141712) - all three logged, profile fetch used as primary for current metrics.
- Missing / UNKNOWN list: See Section 8.
- MISSING_URL_TO_VERIFY: Full Instagram captions for #ad text (manual check), full YouTube verification.

## 11. Sources

- Roster baseline 16 Nov 2026 - task supply: Exclusive, Team Glam, New Delhi, IG 141712, IG https://www.instagram.com/meharsachdevv, YT blank.
- Instagram profile fetch 28 Nov 2026 - @meharsachdevv, 140K approx followers, 450 posts, verified, bio, India.
- Instagram fetch 50 posts - 2026-10-12 to 2026-11-27, sorted creation_time DESC, since 2024-01-01.
- Instagram view_posts 7 posts - Sebamed, Joyun, Paper by Kala, Blue Tokai, Samsung/Croma, Meesho, Winston.
- Content-search - Mehar / Sebamed / Joyun / Outzidr / Saisa / Miss Diva / Flipkart / Trost.
- Web search - Mehar Sachdeva / meharsachdevv / Miss Diva 2026 / YouTube (4+ searches, 2026-11-28).
- Femina - Miss Diva Content Creator 2026 Top 50, Mehar Sachdeva listed.

---
# END OF FILE - This file is the single source of truth for Creator 113 for chatbot ingestion.
