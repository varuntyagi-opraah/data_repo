---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 110
# File format: Markdown + YAML frontmatter + Triples + JSON. Designed for RAG / chatbot ingestion.
# Rule: UNKNOWN = searched, not found, or found candidate REJECTED as different person / low-credibility fan site. Never invented.
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_110_deepika
id: creator_110_deepika
type: creator
name: Deepika
full_name: Deepika Mishra
stage_names: ["Deepika Mishra", "medeeepika"]
handles:
  instagram: "@medeeepika"
  instagram_alt_in_bio: "@yourdeeepika"
  youtube: "@yoursdeeepika"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: CAP
  location_roster: Noida
  instagram_followers_roster_2026_11_16: 922481
  youtube_subscribers_roster_2026_11_16: 3380
  management: UNKNOWN
  dedup_status: UNKNOWN
  dedup_checked: 2026-11-28
current_metrics_checked_2026_11_28:
  instagram_followers: 930000
  instagram_following: 110
  instagram_posts: 180
  instagram_bio: "I am Endless | Fashion • Beauty • Lifestyle | Delhi | Mumbai | Blr | Another Me: @yourdeeepika | Subscribe my YouTube"
  youtube_subscribers_current: UNKNOWN
  youtube_total_views: UNKNOWN
  youtube_videos: UNKNOWN
confidence_policy: "Verified = roster or own post/profile. Likely = bio + content + roster agree, or full product demo with no disclosure (B). Unknown = searched, no verified source, or candidate rejected. DOB/age/pronouns only if publicly stated by creator - none found."
---

# Creator 110 - Deepika / Deepika Mishra - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_110_deepika | Verified | roster (task) | 2026-11-16 |
| name | Deepika | Verified | roster | 2026-11-16 |
| full_name | Deepika Mishra | Verified | Instagram profile @medeeepika | 2026-11-28 |
| instagram_handle | @medeeepika | Verified | Instagram profile | 2026-11-28 |
| instagram_alt_in_bio | @yourdeeepika | Likely | Instagram bio: "Another Me: @yourdeeepika" - second account named by creator, separate profile not fetched | 2026-11-28 |
| youtube_handle | @yoursdeeepika | Verified | roster + web search podcast result naming @yoursdeeepika | 2026-11-16 / 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | CAP | Verified | roster | 2026-11-16 |
| current_city | CONFLICT - Roster Noida vs Bio Delhi \| Mumbai \| Blr | Conflict | See Section 7 | 2026-11-28 |
| hometown | UNKNOWN | Unknown | No verified hometown stated by creator; fan sites claim Noida - REJECTED as unverified, see Section 7 | 2026-11-28 |
| exact_dob | UNKNOWN - NEVER INFER | Unknown | No DOB stated by creator; fan sites conflict (2000 vs 2003) - REJECTED, see Section 7 | 2026-11-28 |
| age | UNKNOWN | Unknown | Not publicly stated by creator; do not use fan-site ages | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated; romantic skits are performance, not proof | 2026-11-28 |
| languages | Hindi + English + Hinglish | Verified | Content narratives: Hindi dialogue + English on-screen text | 2026-11-28 |
| primary_category | Fashion / Beauty / Lifestyle | Verified | Instagram bio: Fashion • Beauty • Lifestyle | 2026-11-28 |
| secondary_categories | Ethnic Wear, Lip-sync, Travel, Romantic Skits | Verified | Content narratives in fetch | 2026-11-28 |
| manager | UNKNOWN | Unknown | No manager in bio; no public manager found | 2026-11-28 |
| public_biz_email | UNKNOWN | Unknown | No biz email in bio; website link is YouTube redirect only | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | Caution | Likely | See Section 6 | 2026-11-28 |
| instagram_followers_roster | 922481 | Verified | roster | 2026-11-16 |
| instagram_followers_current | 930000 | Verified | Instagram profile fetch | 2026-11-28 |
| youtube_subscribers_roster | 3380 | Verified | roster | 2026-11-16 |
| youtube_subscribers_current | UNKNOWN | Unknown | Channel page did not open; no tracker verified | 2026-11-28 |

## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:deepika_mishra
type: Creator
name: Deepika Mishra
aliases: [Deepika, medeeepika]
handles:
  instagram: medeeepika
  instagram_alt_in_bio: yourdeeepika
  youtube: yoursdeeepika
team: CAP
roster_type: Exclusive
roster_location: Noida
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: medeeepika
  followers_2026_11_16: 922481
  followers_2026_11_28: 930000
  following: 110
  posts: 180
- entity_id: platform:youtube
  type: Platform
  handle: yoursdeeepika
  subscribers_2026_11_16: 3380
  subscribers_current: UNKNOWN
  total_views: UNKNOWN
  videos: UNKNOWN
```

### 2.3 City Entity - CONFLICT
```yaml
entity_id: place:noida_vs_delhi_mumbai_blr
type: CityConflict
roster_value: Noida
bio_value: Delhi | Mumbai | Blr
confidence: Conflict
action: NEEDS_MANUAL_CHECK - do not use either as Verified for shoot planning
exact_address: UNKNOWN_NEVER_COLLECT
```

### 2.4 Brand Entities - LIKELY (B), NOT Verified Paid (A)
```yaml
- entity_id: brand:burger_king
  type: Brand
  product: Burger King Doomsday Whopper (Extra Crunchy Veg, Doctor Doom / Marvel)
  collab_type: LIKELY_B_NOT_VERIFIED_PAID
  evidence: Full product showcase + eating + positive reaction, 2026-11-26, no #ad / paid partnership / sponsored / use code found in narrative / view_posts
  post: https://www.instagram.com/reel/DgMramehe5-/
  paid: UNKNOWN - do not claim paid
- entity_id: brand:ghar_soaps
  type: Brand
  product: Ghar Soaps Ayurveda Science Magic Face Wash
  collab_type: LIKELY_B_HISTORICAL_OUTSIDE_LAST_30
  evidence: Full multi-day demo Day-1/Day-3/Day-10, ingredients, before/after, recommendation, tagged @gharsoaps, 2026-11-15, no #ad found in narrative
  post: https://www.instagram.com/reel/DfwH_9Xs0MW/
  paid: UNKNOWN - do not claim paid; other creators posted same product with #ad, context only
- entity_id: brand:marvel_doctor_doom
  type: IP
  relationship_to_creator: PRODUCT_PACKAGING_ONLY_IN_BURGER_KING_POST
  paid: UNKNOWN
```

### 2.5 Product Entities (Organic Visible, NOT Paid - Do NOT pitch as deals)
```yaml
- entity_id: product:adidas_crop_top
  type: Product
  mention_type: ORGANIC_VISIBLE_CLOTHING
  post: 2026-11-27 reel - black Adidas crop top, Royal Enfield motorcycle
  paid: false
- entity_id: product:royal_enfield_motorcycle
  type: Product
  mention_type: ORGANIC_VISIBLE_PROP
  post: 2026-11-27 reel
  paid: false
- entity_id: product:nike_polo
  type: Product
  mention_type: ORGANIC_VISIBLE_CLOTHING
  post: 2026-11-23 reel - Nike polo in transition
  paid: false
- entity_id: product:super_dry_tshirt
  type: Product
  mention_type: ORGANIC_VISIBLE_CLOTHING
  post: 2026-11-24 reel - Super Dry 72 T-shirt
  paid: false
- entity_id: product:puma_rcb_jersey
  type: Product
  mention_type: ORGANIC_VISIBLE_CLOTHING
  post: 2026-11-18 reel - RCB Puma jersey transition
  paid: false
- entity_id: product:bajaj_auto_rickshaw
  type: Product
  mention_type: ORGANIC_VISIBLE_PROP
  post: 2026-11-24 carousel - Bajaj RE auto-rickshaw
  paid: false
```

### 2.6 Collaborator / Appearance Entity
```yaml
- entity_id: show:radixtude_india_show
  type: Podcast / Show
  evidence: Web search - "Toxic Relationship ka asli sach | DeepikaMishra | episode 20 | @yoursdeeepika #podcast #influencer"
  confidence: Likely
  date: search 2026-11-28, episode date UNKNOWN
- entity_id: person:unidentified_male_co_actor
  type: Co-actor in romantic skits
  evidence: Multiple reels 2026-11-14 to 2026-11-26 with a young man with curly hair / in red hoodie
  identity: UNKNOWN - do not name
```

## 3. Triples - Knowledge Graph (Subject | Predicate | Object | Confidence | Source | Date)

```text
creator:deepika_mishra | HAS_FULL_NAME | Deepika Mishra | Verified | Instagram profile | 2026-11-28
creator:deepika_mishra | HAS_INSTAGRAM | @medeeepika | Verified | Instagram profile | 2026-11-28
creator:deepika_mishra | HAS_YOUTUBE | @yoursdeeepika | Verified | Roster + podcast search result | 2026-11-16
creator:deepika_mishra | HAS_ALT_HANDLE_IN_BIO | @yourdeeepika | Likely | Instagram bio Another Me | 2026-11-28
creator:deepika_mishra | BELONGS_TO_TEAM | CAP | Verified | Roster | 2026-11-16
creator:deepika_mishra | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:deepika_mishra | HAS_ROSTER_LOCATION | Noida | Verified | Roster | 2026-11-16
creator:deepika_mishra | LISTS_LOCATION_IN_BIO | Delhi | Mumbai | Blr | Verified | Instagram bio | 2026-11-28
creator:deepika_mishra | HAS_CITY_CONFLICT | Noida vs Delhi/Mumbai/Blr | Conflict | Roster vs bio | 2026-11-28
creator:deepika_mishra | CREATES_CATEGORY | Fashion | Verified | Bio + content | 2026-11-28
creator:deepika_mishra | CREATES_CATEGORY | Beauty | Verified | Bio + Ghar Soaps demo + skincare content | 2026-11-28
creator:deepika_mishra | CREATES_CATEGORY | Lifestyle | Verified | Bio + travel / auto-rickshaw / Universal Studios content | 2026-11-28
creator:deepika_mishra | CREATES_FORMAT | Reels - outfit transition | Verified | Fetch narratives | 2026-11-28
creator:deepika_mishra | CREATES_FORMAT | Reels - lip-sync | Verified | Fetch narratives | 2026-11-28
creator:deepika_mishra | CREATES_FORMAT | Reels - romantic skit | Verified | Fetch narratives | 2026-11-28
creator:deepika_mishra | CREATES_FORMAT | Carousel - fashion portraits | Verified | 2026-11-24 carousel | 2026-11-24
creator:deepika_mishra | SPEAKS_LANGUAGE | Hindi | Verified | Content narratives | 2026-11-28
creator:deepika_mishra | SPEAKS_LANGUAGE | English | Verified | Content narratives | 2026-11-28
creator:deepika_mishra | HAS_LIKELY_BRAND_DEMO | brand:burger_king | Likely_B | Reel 2026-11-26, full demo, no disclosure found | 2026-11-26
creator:deepika_mishra | HAS_LIKELY_BRAND_DEMO_HISTORICAL | brand:ghar_soaps | Likely_B | Reel 2026-11-15, outside Last 30, full demo, no disclosure found | 2026-11-15
creator:deepika_mishra | HAS_VERIFIED_PAID_DEAL | NONE_FOUND_IN_LAST_30_IG | Likely | See Section 4 - 0 A in Last 30 | 2026-11-28
creator:deepika_mishra | HAS_ORGANIC_MENTION | product:adidas_crop_top | Verified | Reel 2026-11-27, NOT paid | 2026-11-27
creator:deepika_mishra | HAS_ORGANIC_MENTION | product:nike_polo | Verified | Reel 2026-11-23, NOT paid | 2026-11-23
creator:deepika_mishra | HAS_ORGANIC_MENTION | product:super_dry_tshirt | Verified | Reel 2026-11-24, NOT paid | 2026-11-24
creator:deepika_mishra | HAS_ORGANIC_MENTION | product:puma_rcb_jersey | Verified | Reel 2026-11-18, NOT paid | 2026-11-18
creator:deepika_mishra | APPEARED_ON | show:radixtude_india_show | Likely | Podcast episode 20 search result | 2026-11-28
creator:deepika_mishra | HAS_BRAND_SAFETY_FLAG | Caution - undisclosed-looking product demos | Likely | Burger King + Ghar Soaps, see Section 6 | 2026-11-28
creator:deepika_mishra | HAS_BRAND_SAFETY_FLAG | Caution - de-tan / skin-tone claims | Likely | Ghar Soaps before/after, see Section 6 | 2026-11-15
creator:deepika_mishra | HAS_BRAND_SAFETY_FLAG | Caution - body-focused fashion framing + objectifying comments | Likely | Content search comment summaries | 2026-11-28
creator:deepika_mishra | IDEAL_FOR_CATEGORY | Fashion / Ethnic wear | Suggestion_NOT_Fact | Pitch suggestion only | 2026-11-28
creator:deepika_mishra | IDEAL_FOR_CATEGORY | Beauty / Skincare - with claims review | Suggestion_NOT_Fact | Pitch suggestion only, must review claims | 2026-11-28
creator:deepika_mishra | IDEAL_FOR_CATEGORY | Food / QSR - with disclosure review | Suggestion_NOT_Fact | Pitch suggestion only | 2026-11-28
creator:deepika_mishra | COMPETES_WITH_BRAND | UNKNOWN | Unknown | No Verified Paid deal, cannot infer conflict | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_110_deepika",
  "name": "Deepika",
  "full_name": "Deepika Mishra",
  "handles": {"instagram": "medeeepika", "instagram_alt_in_bio": "yourdeeepika", "youtube": "yoursdeeepika"},
  "team": "CAP",
  "roster_type": "Exclusive",
  "roster_location": "Noida",
  "bio_locations": ["Delhi", "Mumbai", "Blr"],
  "city_confidence": "Conflict",
  "categories": ["Fashion", "Beauty", "Lifestyle", "Ethnic Wear", "Lip-sync", "Travel", "Romantic Skits"],
  "tags": ["Fashion", "Beauty", "Lifestyle", "Saree", "Ethnic Wear", "Outfit Transition", "Lip-sync", "Hindi", "Hinglish", "Travel", "Delhi", "Mumbai", "Bengaluru", "Noida"],
  "manager": "UNKNOWN",
  "public_biz_email": "UNKNOWN",
  "instagram_followers_roster": 922481,
  "instagram_followers_current": 930000,
  "youtube_subscribers_roster": 3380,
  "youtube_subscribers_current": "UNKNOWN",
  "paid_brand_deals_last_30_ig_A_Verified": 0,
  "likely_brand_demos_last_30_ig_B": 1,
  "not_sponsored_last_30_ig_C": 29,
  "likely_brand_demos_historical_outside_last_30": ["Ghar Soaps - 2026-11-15"],
  "verified_paid_deals": [],
  "likely_paid_candidates": ["Burger King Doomsday Whopper - 2026-11-26", "Ghar Soaps Magic Face Wash - 2026-11-15"],
  "organic_mentions_not_paid": ["Adidas", "Nike", "Super Dry", "Puma / RCB", "Royal Enfield", "Bajaj RE auto-rickshaw", "Universal Studios"],
  "brand_safety": "Caution",
  "unknown_fields": ["exact_dob", "age", "gender_pronouns", "relationship", "hometown_verified", "current_city_verified", "manager", "public_biz_email", "youtube_current_subs", "rates", "audience_demographics", "tiktok", "snapchat"]
}
```

## 4. Brand / Collab Audit

### 4A. Method
- Instagram fetch: authors @medeeepika, platform INSTAGRAM, limit 50, since 2024-01-01, sorted creation_time DESC. Fetched = 50, all own-authored in preview, dates 2026-11-14 to 2026-11-27.
- Last 30 = first 30 of that fetch (2026-11-27 down to 2026-11-23).
- Classification: A = Verified Paid (#ad / paid partnership / sponsored / use code found). B = Likely (full product demo, no disclosure found). C = Not Sponsored.
- Captions were NOT in fetch records (narratives only). view_posts checked for the 2 product-demo posts (Burger King, Ghar Soaps) - narratives confirmed, no disclosure in narrative. Manual caption check in Instagram app still required before claiming Paid / Not Paid in a pitch.
- Web search: 2-4+ searches for medeeepika + #ad / sponsored / collaboration, yoursdeeepika YouTube, Deepika Mishra biography - 0 Verified Paid #ad found for this creator.
- YouTube: channel page did not open; no YT #ad found via web search. YT Last 30 = PARTIAL / UNKNOWN, not Verified 0.

**Counts:** Fetched = 50, Own = 50 in fetch list, First 30: A = 0, B = 1, C = 29, Total = 30, Match = YES.
**Confidence:** Likely, not Verified, because full captions were not in fetch. See Audit Section 9.

### 4B. Last 30 Instagram - DATE | URL | BRAND | TYPE
- 2026-11-27 | https://www.instagram.com/reel/DgPleo3vQQP/ | Royal Enfield / Adidas - organic visible | C
- 2026-11-27 | https://www.instagram.com/reel/DgPlAP0PLCa/ | Universal Studios - location | C
- 2026-11-27 | https://www.instagram.com/reel/DgPjfH8BLk-/ | NONE FOUND - saree fashion | C
- 2026-11-26 | https://www.instagram.com/reel/DgM-UG-AYjk/ | NONE FOUND - pink kurta | C
- 2026-11-26 | https://www.instagram.com/reel/DgMramehe5-/ | Burger King Doomsday Whopper | B - full showcase + eating, no disclosure found
- 2026-11-26 | https://www.instagram.com/reel/DgLMA-eT1oP/ | NONE FOUND - sequined lip-sync | C
- 2026-11-26 | https://www.instagram.com/reel/DgLLuLXT4cr/ | NONE FOUND - romantic skit, male co-actor | C
- 2026-11-26 | https://www.instagram.com/reel/DgLLn_1TSZ5/ | NONE FOUND - grey cardigan romantic | C
- 2026-11-26 | https://www.instagram.com/reel/DgLLUgczbja/ | NONE FOUND - garden fashion | C
- 2026-11-26 | https://www.instagram.com/reel/DgLLQxsTjbq/ | NONE FOUND - green top / saree | C
- 2026-11-25 | https://www.instagram.com/reel/DgLLJN2TqvR/ | NONE FOUND - Strawberry crop / transition | C
- 2026-11-25 | https://www.instagram.com/reel/DgLK_uxTHRZ/ | NONE FOUND - red hoodies skit | C
- 2026-11-25 | https://www.instagram.com/reel/DgLK6puzc2j/ | NONE FOUND - maroon saree | C
- 2026-11-25 | https://www.instagram.com/reel/DgLKqBGzJ0S/ | NONE FOUND - blue 1985 T-shirt | C
- 2026-11-25 | https://www.instagram.com/reel/DgLKkmTzD51/ | NONE FOUND - brown shirt lip-sync / transition | C
- 2026-11-25 | https://www.instagram.com/reel/DgLKfVjzoEe/ | NONE FOUND - red/white kurta skit | C
- 2026-11-25 | https://www.instagram.com/reel/DgLKUuVBvTf/ | NONE FOUND - beach selfie pink sari | C
- 2026-11-25 | https://www.instagram.com/reel/DgLKQUmhOCq/ | NONE FOUND - pink top by water | C
- 2026-11-24 | https://www.instagram.com/reel/DgIgJ0ds0Xc/ | Super Dry 72 - organic visible | C
- 2026-11-24 | https://www.instagram.com/reel/DgIDAiAs3Q0/ | NONE FOUND - orange / navy saree garden | C
- 2026-11-24 | https://www.instagram.com/p/DgH59aGGj8k/ | Bajaj RE auto-rickshaw - organic visible prop | C
- 2026-11-23 | https://www.instagram.com/reel/DgFv96DOhki/ | NONE FOUND - dark green saree | C
- 2026-11-23 | https://www.instagram.com/reel/DgFvXGLt82A/ | NONE FOUND - black top / white skirt night | C
- 2026-11-23 | https://www.instagram.com/reel/DgFvK5TORUO/ | NONE FOUND - temple visit | C
- 2026-11-23 | https://www.instagram.com/reel/DgFu7W2uRK3/ | NONE FOUND - white jacket / jeans | C
- 2026-11-23 | https://www.instagram.com/reel/DgFuuGiMoGJ/ | NONE FOUND - pink kurta in auto-rickshaw | C
- 2026-11-23 | https://www.instagram.com/reel/DgFulZFMrhz/ | NONE FOUND - maroon anarkali park | C
- 2026-11-23 | https://www.instagram.com/reel/DgFtdJjhcPC/ | NONE FOUND - maroon saree photoshoot | C
- 2026-11-23 | https://www.instagram.com/reel/DgFtQcAB3n8/ | NONE FOUND - maroon saree / Reality text | C
- 2026-11-23 | https://www.instagram.com/reel/DgFtWyhRHby/ | Nike polo - organic visible in transition | C

**Historical Paid / Likely outside Last 30 (positions 31-50, NOT counted in Last 30):**
- 2026-11-15 | https://www.instagram.com/reel/DfwH_9Xs0MW/ | Ghar Soaps Magic Face Wash | B-Historical - full multi-day demo, ingredients, before/after, tagged @gharsoaps, no #ad found
- All other positions 31-50 (2026-11-23 to 2026-11-14): C, no other full product demo found in narratives.

### 4C. Layer A - Paid Brand Collabs - Last 30 YouTube - PARTIAL / UNKNOWN
**Method:** Web search for yoursdeeepika + #ad / sponsored, plus YouTube channel open attempt.
**Result:** 0 Verified Paid found. YouTube channel page did not open, full 30 descriptions not scraped.
**Confidence:** PARTIAL / UNKNOWN. Do NOT claim YouTube 0 paid.
**What was checked:** Podcast search result (Radixtude India Show, episode 20, Toxic Relationship) naming @yoursdeeepika - appearance, NOT a brand deal.

### 4D. Layer B - Creator Collabs
| Collab | Platform | Evidence | Date | Type |
|---|---|---|---|---|
| Unidentified male co-actor | Instagram | Romantic skits, 2026-11-14, 2026-11-26 | 2026-11-14 to 2026-11-26 | Creator / performance collab, NOT brand, identity UNKNOWN |
| Radixtude India Show | YouTube / Podcast | Episode 20 Toxic Relationship search result | Episode date UNKNOWN | Appearance, NOT brand |

**Total distinct creator collabs found:** 1 unidentified co-actor + 1 podcast appearance. No named creator collab verified.

### 4E. Layer C - Organic Mentions - NOT Paid
| Mention | Where | Why NOT paid |
|---|---|---|
| Adidas, Nike, Super Dry, Puma / RCB | Reels 2026-11-18 to 2026-11-27 | Clothing visible, no disclosure, no demo |
| Royal Enfield, Bajaj RE | Reels / carousel 2026-11-24, 2026-11-27 | Prop / location, no disclosure |
| Universal Studios | Reel 2026-11-27 | Location backdrop, no disclosure |
| Marvel / Doctor Doom | Burger King post 2026-11-26 | Packaging IP only; Burger King post itself is B, Marvel is NOT a separate deal |

**Brand history summary for pitching:** Past VERIFIED PAID brand work = NONE in Last 30 IG. Past LIKELY demos = Burger King (Last 30, B) + Ghar Soaps (Historical, B). Do NOT pitch B as Verified Paid. Do NOT invent a past brand.

## 5. Content DNA - For Chatbot Retrieval

- Instagram: Fashion-first. Signature: outfit transitions (casual to saree / ethnic), saree / lehenga / kurta posing, lip-sync to Hindi songs, romantic skits, temple / travel / beach / auto-rickshaw lifestyle.
- Beauty: Skincare demo format - Day-1 / Day-3 / Day-10, before/after, ingredient talk (Ghar Soaps post).
- Food / fan content: Burger King Marvel-themed product showcase + eating.
- Posting in fetch: Very dense - 50 posts in 2026-11-14 to 2026-11-27 (14 days), mostly Reels, 1 carousel in Last 30.
- Audience signals from content_search comment summaries: overwhelmingly fan / appearance praise, parasocial comments, requests for links (e.g. saree link). Comment summaries are commenter reactions, not creator claims.
- YouTube: Roster 3,380 subs (2026-11-16). Current content / scale UNKNOWN - needs manual YouTube check. Podcast appearance suggests long-form / interview willingness.
- Hashtags seen in content_search: #mishians, #radheradhe - community / devotional tags used by creator.

## 6. Brand Safety - Structured

```yaml
brand_safety: Caution
flags:
  - id: flag_001
    date: 2026-11-26
    url: https://www.instagram.com/reel/DgMramehe5-/
    issue: Full Burger King product showcase with no disclosure found in narrative - disclosure / ASCI compliance must be checked before pitching as past work
    impact: Compliance review required; do not claim as Verified Paid
  - id: flag_002
    date: 2026-11-15
    url: https://www.instagram.com/reel/DfwH_9Xs0MW/
    issue: De-tan / brightening claims with before/after, "dermatologist-approved" claim in narrative, skin-tone messaging
    impact: High for beauty brands - claims + colorism review required; do not repeat claims as fact
  - id: flag_003
    date: multiple - e.g. 2026-04-19 beach / swimsuit + saree post in content_search
    url: https://www.instagram.com/reel/DXTtXDfCaTR/
    issue: Body-focused fashion framing in some reels (swimsuit, fitted saree), comment sections contain objectifying / parasocial comments
    impact: Review for conservative / family brands; creator content itself is fashion, not explicit
  - id: flag_004
    date: multiple
    issue: Romantic skits with male co-actor, flirtatious dialogue
    impact: Low-moderate; performance, not real relationship - do not present as real
controversies_found: NONE in news / web search
apologies_found: NONE
minor_note: No minor indicator found - do NOT assume age; age is UNKNOWN
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Exact DOB | UNKNOWN - NEVER INFER | Web search Deepika Mishra medeeepika biography age | PeopleQuora says 25 March 2000 / 25 in 2025; PublicBiography says 2003 / 22 in 2025. CONFLICT, both are low-credibility fan bio sites, NOT creator-stated. REJECTED as fact. Do not publish either date. |
| Age | UNKNOWN | Same searches + bio + content | No age stated by creator. Fan-site ages conflict, rejected. |
| Hometown | UNKNOWN | Bio + roster + web search | Fan sites claim Noida birthplace / hometown - unverified, same low-credibility sources as DOB conflict. Roster says Noida (roster location, not hometown proof). Bio says Delhi \| Mumbai \| Blr. No creator-stated hometown. |
| Current city | CONFLICT | Roster Noida vs bio Delhi \| Mumbai \| Blr | Both cannot be Verified. Roster is a location label, bio lists 3 cities. Needs manual check with creator. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated by creator. Do not assume. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated. Romantic skits are performance. Fan-site boyfriend claims - REJECTED, unverified. |
| Height / Education / Family | UNKNOWN | Web search + bio | Fan sites publish these, but same unverified sources as DOB conflict. No creator-stated source found. Do not publish. |
| Manager / Biz email | UNKNOWN | Bio + search | Bio has no manager / email, only YouTube redirect link. No public manager found. |
| YouTube current subs / views / videos | UNKNOWN | YouTube channel open + web search yoursdeeepika | Channel page did not open in tool; search returned podcast only, no tracker. Roster 3,380 is 2026-11-16 only. |
| YouTube Last 30 paid | PARTIAL / UNKNOWN | Web search #ad + channel attempt | Full 30 descriptions not scraped. |
| Instagram full captions | PARTIAL | Fetch + view_posts for 2 product posts | Captions not in fetch records; narratives used. Manual caption check needed for B-VERIFY (Burger King, Ghar Soaps). |
| Rates / Availability | UNKNOWN | Bio + descriptions | No rate card published. |
| Audience demographics | UNKNOWN | Trackers + fetch | No age/gender/city split found. Leewou listing (906K, 7.07%) was NOT used as Verified - single unverified aggregator, date unclear. |
| TikTok / Snapchat / X | UNKNOWN | Bio + search | No verified handles found. A Snapchat result @d_mishra1457 uses medeeepika hashtag but is NOT verified as this creator - REJECTED as different / unverified account. |
| Awards / TV / Film | UNKNOWN | Web search | No award / TV / film found. Mark UNKNOWN, not zero. |
| Home address | UNKNOWN - NEVER COLLECT | - | Never collect exact address. Fan-site "home address" pages REJECTED - do not use. |

**Rule:** If a fact is UNKNOWN, list what search was done and what false / unverified candidate was rejected. UNKNOWN without search log is not allowed.

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Deepika worked with any brand before? A: No VERIFIED PAID deal in Last 30 IG. Likely demos: Burger King Doomsday Whopper, 2026-11-26, B (full demo, no disclosure found); Ghar Soaps Magic Face Wash, 2026-11-15, B-Historical (outside Last 30). Do not call either Verified Paid.
- Q: Who is she? A: Deepika Mishra, @medeeepika on Instagram, @yoursdeeepika on YouTube, Team CAP, Exclusive, Fashion / Beauty / Lifestyle.
- Q: What is her best content for a fashion brand? A: Outfit transitions + saree / ethnic wear posing + lip-sync - dense Reels, 50 posts in 14 days in fetch window, 930K IG followers at check.
- Q: Is she safe for a family / beauty brand? A: Caution - review Burger King disclosure, Ghar Soaps de-tan claims, and body-focused fashion framing before pitch.
- Q: Where is she based? A: CONFLICT - Roster Noida vs Bio Delhi | Mumbai | Blr, needs manual check.
- Q: How to contact? A: UNKNOWN - no public biz email / manager in bio. Internal roster contact is internal only.
- Q: What is her YouTube scale? A: Roster 3,380 subs on 2026-11-16; current YouTube scale UNKNOWN, needs manual check.

## 9. Audit + Counts

- Instagram fetch: Fetched = 50, Own = 50 in list returned, Dates = 2026-11-14 to 2026-11-27, A = 0 in Last 30, B = 1 in Last 30, C = 29 in Last 30, Total Last 30 = 30, Match = YES.
- Instagram first 30: A = 0, B = 1 (Burger King 2026-11-26), C = 29, Total = 30, Match = YES.
- Instagram positions 31-50: B-Historical = 1 (Ghar Soaps 2026-11-15), rest C, NOT counted in Last 30.
- YouTube paid: Checked = web search + channel attempt, Paid A = 0 found, Confidence = PARTIAL / UNKNOWN for full Last 30.
- Creator collabs distinct: 1 unidentified male co-actor + 1 podcast appearance.
- Organic mentions distinct: Adidas, Nike, Super Dry, Puma/RCB, Royal Enfield, Bajaj RE, Universal Studios.
- COUNT_MISMATCH_FLAG: NONE for IG Last 30 counts. FLAG for City CONFLICT + YouTube Last 30 PARTIAL + Instagram captions PARTIAL.
- Changed counts: First run for this creator, no re-run. If second run differs, log both, do not overwrite.
- Missing / UNKNOWN list: See Section 7.
- MISSING_URL_TO_VERIFY: Full YouTube 30 descriptions, full Instagram captions for Burger King + Ghar Soaps, city verification, manager / contact.

## 10. Sources

- Roster baseline 16 Nov 2026 - task / internal file: Exclusive, Team CAP, Loc Noida, IG 922481, YT 3380.
- Instagram profile fetched 28 Nov 2026 - Deepika Mishra @medeeepika, 930K followers, 110 following, 180 posts, bio Fashion • Beauty • Lifestyle, Delhi | Mumbai | Blr, Another Me @yourdeeepika.
- Instagram fetch 50 posts - 2024-01-01 window, returned 2026-11-14 to 2026-11-27, sorted creation_time DESC.
- view_posts - Burger King 2026-11-26 + Ghar Soaps 2026-11-15 - narratives confirmed, no disclosure in narrative.
- Content search - @medeeepika posts, Ghar Soaps tagged @gharsoaps, comment summaries, beach / saree post 2026-04-19.
- Web search - medeeepika / yoursdeeepika / Deepika Mishra biography - PublicBiography + PeopleQuora (REJECTED for DOB/age/hometown as unverified fan sites, conflict noted), Leewou listing (NOT used as Verified), Radixtude podcast episode 20.
- Web search - medeeepika + #ad / sponsored / collaboration - 0 Verified Paid found.
- Web search - yoursdeeepika YouTube - 0 tracker / stats found, channel page did not open.

---
# END OF FILE - This file is the single source of truth for Creator 110 for chatbot ingestion.
# Next creator: Do NOT copy this file. Create new file with same structure.
