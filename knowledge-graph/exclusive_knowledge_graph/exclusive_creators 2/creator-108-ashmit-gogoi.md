---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 108
# File format: Markdown + YAML frontmatter + Triples + JSON. Designed for RAG / chatbot ingestion.
# Rule: UNKNOWN = searched, not found, or found candidate REJECTED as different person. Never invented.
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_108_ashmit_gogoi
id: creator_108_ashmit_gogoi
type: creator
name: Ashmit Gogoi
stage_names: ["Ashmit"]
handles:
  instagram: "@ashmit_gogoi"
  youtube: UNKNOWN
  twitter_x: UNKNOWN
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: OpenAI
  location_roster: Mumbai
  instagram_followers_roster_2026_11_16: 47600
  youtube_subscribers_roster_2026_11_16: UNKNOWN
  management: UNKNOWN
  dedup_status: UNKNOWN
  dedup_checked: 2026-11-28
current_metrics_checked_2026_11_28:
  instagram_followers: 47000
  instagram_following: 1700
  instagram_posts: 180
  instagram_verified: true
  instagram_bio: "Business | Finance | Economics | Policy | Mediocre lifter and irregular reader | Econ and Stats student | @opraahfx"
  youtube_subscribers: UNKNOWN
confidence_policy: "Verified = roster or own post/profile. Likely = bio + content + roster agree, or full product demo with no disclosure (B). Unknown = searched, no verified source, or candidate rejected."
---

# Creator 108 - Ashmit Gogoi - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_108_ashmit_gogoi | Verified | roster | 2026-11-16 |
| real_name | Ashmit Gogoi | Verified | roster + Instagram profile + own posts | 2026-11-28 |
| stage_name | Ashmit | Verified | Instagram profile (@ashmit_gogoi, display name Ashmit) | 2026-11-28 |
| instagram_handle | @ashmit_gogoi | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | UNKNOWN | Unknown | Roster YT blank; web search found no verified channel | 2026-11-28 |
| twitter_x_handle | UNKNOWN | Unknown | No verified handle found | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | OpenAI | Verified | roster | 2026-11-16 |
| current_city | Mumbai | Likely | Roster Mumbai + Mumbai content + St. Xavier's College, Mumbai fest content | 2026-11-28 |
| hometown | UNKNOWN | Unknown | No hometown publicly stated; Assam-linked candidates REJECTED, see Section 7 | 2026-11-28 |
| age_note | Publicly stated 20 in Nov 2026 post; publicly stated 19 in Oct-Nov 2025 posts | Verified | Own posts, see Section 7 | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | No exact date publicly stated; do not infer from age posts | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| education | Econ and Stats student (bio); St. Xavier's College, Mumbai association; IIM Indore association | Likely | Bio + own fest / carousel content, see Section 7 | 2026-11-28 |
| languages | English + Hindi / Hinglish + Assamese in comments | Verified | Content narratives + comments | 2026-11-28 |
| primary_category | Business / Finance / Economics / Policy | Verified | Instagram bio | 2026-11-28 |
| secondary_categories | Self-help / Motivation, Fitness / Gym, Political commentary, Lifestyle / Campus life | Verified | Content narratives | 2026-11-28 |
| manager | @opraahfx | Likely | Bio lists @opraahfx; bio does NOT say "Managed by", so manager role is Likely not Verified | 2026-11-28 |
| public_biz_email | UNKNOWN | Unknown | No public biz email in bio fetched | 2026-11-28 |
| internal_contact | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | Caution | Likely | See Section 6 | 2026-11-28 |

## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:ashmit_gogoi
type: Creator
name: Ashmit Gogoi
aliases: [Ashmit]
handles:
  instagram: ashmit_gogoi
  youtube: UNKNOWN
team: OpenAI
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: ashmit_gogoi
  followers_2026_11_16: 47600
  followers_2026_11_28: 47000
  following: 1700
  posts: 180
  verified: true
- entity_id: platform:youtube
  type: Platform
  handle: UNKNOWN
  subscribers: UNKNOWN
  note: Roster YT blank; no verified channel found in web search 2026-11-28
```

### 2.3 Associated Account Entity
```yaml
entity_id: org:opraahfx
type: AssociatedAccount
name: Opraah FX
handle: "@opraahfx"
relationship: LISTED_IN_BIO creator:ashmit_gogoi
source: Instagram bio
confidence: Likely
note: Do not assert "Managed by" - bio only lists the handle
```

### 2.4 City Entity
```yaml
entity_id: place:mumbai
type: City
name: Mumbai
confidence: Likely
evidence: [roster Mumbai, Mumbai content, St. Xavier's College Mumbai fest, Mumbai night cityscape in reel]
exact_address: UNKNOWN_NEVER_COLLECT
```

### 2.5 Brand Entities - LIKELY (B) ONLY, NO VERIFIED PAID (A)
```yaml
- entity_id: brand:cashfree_payments
  type: Brand
  product: Cashfree Payments (payment gateway)
  collab_type: LIKELY_HISTORICAL
  evidence: Two full promo reels 2026-08-19 + 2026-08-20, logo + comparison graphic, "link in bio" CTA, tagged @go_cashfree on 2026-08-20
  disclosure_found: NONE - no #ad / paid partnership / sponsored / use code in summaries viewed
  paid: LIKELY_NOT_VERIFIED
  confidence: Likely (B)
- entity_id: brand:openai
  type: Brand / Event
  product: OpenAI / ChatGPT India
  collab_type: EVENT_ATTENDANCE + GIFT_UNBOXING_LIKELY
  evidence: Creators Day highlights 2026-11-19, "Hello @openai @chatgptindia" highlight, gift unboxing reel 2026-11-21
  disclosure_found: NONE
  paid: UNKNOWN - event gift is NOT proof of paid deal
  confidence: Likely (B for gift unboxing only)
- entity_id: brand:kodak
  type: Brand
  product: Kodak Charmera mini keychain camera
  collab_type: GIFT_UNBOXING_LIKELY
  evidence: Same 2026-11-21 reel - "Coolest creator event gift ft. OpenAI and Kodak", full unboxing
  disclosure_found: NONE
  paid: UNKNOWN - gift is NOT proof of paid deal
  confidence: Likely (B)
- entity_id: brand:aesthetic_matter
  type: OwnBrand
  product: A.M. / Aesthetic Matter clothing brand
  collab_type: OWN_VENTURE_CLAIM
  evidence: Own posts - clothing brand at age 14, shut down; "A.M. (aesthetics.matter.official)"
  paid: NOT_APPLICABLE - own venture, not a brand deal
  confidence: Likely - own claim, no independent verification
```

### 2.6 Organic / Discussed Brand Entities (NOT Paid)
```yaml
- entity_id: brand:tvs
  type: BrandDiscussed
  mention_type: ORGANIC_EXPLAINER_NOT_PAID
  post: 2026-11-24 reel - TVS business-house explainer
  paid: false
- entity_id: brand:swiggy
  type: BrandMentioned
  mention_type: ORGANIC_JOKE_NOT_PAID
  post: 2026-11-26 reel - "whatever has most discount on Swiggy" gym-starter-pack joke
  paid: false
- entity_id: brand:spinny
  type: BrandDiscussed
  mention_type: ORGANIC_EXPLAINER_NOT_PAID
  post: 2026-10-13 reel - Spinny IPO explainer
  paid: false
- entity_id: brand:indigo
  type: BrandDiscussed
  mention_type: ORGANIC_EXPLAINER_NOT_PAID
  post: 2026-10-07 reel - IndiGo business-model explainer
  paid: false
- entity_id: brand:adani_group
  type: BrandDiscussed
  mention_type: ORGANIC_CRITICAL_COMMENTARY_NOT_PAID
  post: 2026-10-10 / 2026-10-09 reels - Adani regulatory history
  paid: false
- entity_id: brand:shein
  type: BrandVisible
  mention_type: ORGANIC_VISIBLE_CLOTHING_EVENT_SHIRTS
  post: 2026-08-27 carousel - Malhar 2025 SHEIN shirts
  paid: false
- entity_id: brand:plum_bodylovin
  type: BrandVisible
  mention_type: ORGANIC_VISIBLE_GIFT_BAG
  post: 2026-08-27 carousel - Plum BodyLovin gift bag visible
  paid: false
```

### 2.7 Creator-Collaborator / Peer Entities (from Last 30 + content, NOT brand deals)
```yaml
- entity_id: person:pranavpun
  type: Peer
  collab_evidence: "Highlight 2026-11-19 @pranavpun - met at OpenAI event"
  platform: Instagram
- entity_id: person:anaheezpatel
  type: Peer
  collab_evidence: "Highlight 2026-11-19 Reunited with fav @anaheezpatel"
  platform: Instagram
- entity_id: person:evaah_roy
  type: Peer
  collab_evidence: "Carousel 2026-11-27 Speaker Curation teammates Evaah Roy / Anushka Dalal"
  platform: Instagram
- entity_id: person:keshav_bedi
  type: PeerDebateTarget
  collab_evidence: "Reel 2026-06-01 stitched reaction to Pureeconomics Keshav Bedi - debate, NOT collab"
  platform: Instagram
```

## 3. Triples - Knowledge Graph (Subject | Predicate | Object | Confidence | Source | Date)

```text
creator:ashmit_gogoi | HAS_REAL_NAME | Ashmit Gogoi | Verified | Roster + Instagram profile | 2026-11-28
creator:ashmit_gogoi | HAS_INSTAGRAM | @ashmit_gogoi | Verified | Instagram profile | 2026-11-28
creator:ashmit_gogoi | HAS_YOUTUBE | UNKNOWN | Unknown | Roster blank + web search no channel | 2026-11-28
creator:ashmit_gogoi | BELONGS_TO_TEAM | OpenAI | Verified | Roster | 2026-11-16
creator:ashmit_gogoi | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:ashmit_gogoi | LIVES_IN_CITY | Mumbai | Likely | Roster Mumbai + Mumbai content | 2026-11-28
creator:ashmit_gogoi | SPEAKS_LANGUAGE | English | Verified | Content narratives | 2026-11-28
creator:ashmit_gogoi | SPEAKS_LANGUAGE | Hindi / Hinglish | Verified | Content narratives + comments | 2026-11-28
creator:ashmit_gogoi | CREATES_CATEGORY | Business | Verified | Bio Business | 2026-11-28
creator:ashmit_gogoi | CREATES_CATEGORY | Finance | Verified | Bio Finance | 2026-11-28
creator:ashmit_gogoi | CREATES_CATEGORY | Economics | Verified | Bio Economics | 2026-11-28
creator:ashmit_gogoi | CREATES_CATEGORY | Policy | Verified | Bio Policy | 2026-11-28
creator:ashmit_gogoi | CREATES_CATEGORY | Fitness / Gym | Verified | Gym reels 2026-11-25/26 | 2026-11-28
creator:ashmit_gogoi | CREATES_CATEGORY | Political commentary | Verified | Reels 2026-07-21, 2026-06-01 | 2026-11-28
creator:ashmit_gogoi | CREATES_FORMAT | Reels - explainer monologue | Verified | Instagram fetch | 2026-11-28
creator:ashmit_gogoi | CREATES_FORMAT | Photo-dump carousel | Verified | Carousels 2026-11-27, 2026-11-08 | 2026-11-28
creator:ashmit_gogoi | CREATES_FORMAT | Gym / fitness montage | Verified | Reels 2026-11-25/26 | 2026-11-28
creator:ashmit_gogoi | IS_ASSOCIATED_WITH | org:opraahfx | Likely | Bio lists @opraahfx | 2026-11-28
creator:ashmit_gogoi | HAS_AGE_STATED | 20 in Nov 2026 | Verified | Own reel 2026-11-23 | 2026-11-23
creator:ashmit_gogoi | HAS_AGE_STATED | 19 in Oct-Nov 2025 | Verified | Own reels 2025-10-28, 2025-11-03 | 2025-11-03
creator:ashmit_gogoi | HAS_LIKELY_BRAND_DEAL | brand:cashfree_payments | Likely (B) | Full promo reels 2026-08-19 + 2026-08-20, no disclosure found | 2026-08-20
creator:ashmit_gogoi | HAS_LIKELY_BRAND_DEAL | brand:openai + brand:kodak gift unboxing | Likely (B) | Full gift unboxing reel 2026-11-21, no disclosure found | 2026-11-21
creator:ashmit_gogoi | HAS_VERIFIED_PAID_BRAND_DEAL | NONE_FOUND | Likely | No #ad / paid partnership / sponsored / use code found in Last 30 + historical sample | 2026-11-28
creator:ashmit_gogoi | HAS_ORGANIC_MENTION | brand:tvs | Verified | Explainer 2026-11-24, NOT paid | 2026-11-24
creator:ashmit_gogoi | HAS_ORGANIC_MENTION | brand:swiggy | Verified | Joke 2026-11-26, NOT paid | 2026-11-26
creator:ashmit_gogoi | HAS_ORGANIC_MENTION | brand:spinny | Verified | Explainer 2026-10-13, NOT paid | 2026-10-13
creator:ashmit_gogoi | HAS_ORGANIC_MENTION | brand:indigo | Verified | Explainer 2026-10-07, NOT paid | 2026-10-07
creator:ashmit_gogoi | HAS_ORGANIC_MENTION | brand:adani_group | Verified | Critical commentary 2026-10-09/10, NOT paid | 2026-10-10
creator:ashmit_gogoi | HAS_BRAND_SAFETY_FLAG | Caution - polarised political commentary | Likely | Reels 2026-07-21, 2026-06-01 | 2026-11-28
creator:ashmit_gogoi | HAS_BRAND_SAFETY_FLAG | Caution - fintech promo with no disclosure found | Likely | Cashfree reels 2026-08-19/20 | 2026-11-28
creator:ashmit_gogoi | HAS_BRAND_SAFETY_FLAG | Caution - alcohol ad / drinks visible in background of lifestyle carousel | Likely | Carousel 2026-08-27 + 2026-04-11 | 2026-11-28
creator:ashmit_gogoi | HAS_BRAND_SAFETY_FLAG | Caution - shirtless gym flex content | Likely | Reels 2026-11-25/26 | 2026-11-28
creator:ashmit_gogoi | IDEAL_FOR_CATEGORY | Fintech / payments (with disclosure compliance) | Suggestion_NOT_Fact | Pitch suggestion only, based on Cashfree + finance content | 2026-11-28
creator:ashmit_gogoi | IDEAL_FOR_CATEGORY | Edtech / economics / policy education | Suggestion_NOT_Fact | Pitch suggestion only | 2026-11-28
creator:ashmit_gogoi | IDEAL_FOR_CATEGORY | Fitness / gym apparel | Suggestion_NOT_Fact | Pitch suggestion only | 2026-11-28
creator:ashmit_gogoi | COMPETES_WITH_BRAND | UNKNOWN | Unknown | No Verified Paid deal, cannot infer conflict; Cashfree Likely deal is a conflict flag for other payment gateways - ask creator | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_108_ashmit_gogoi",
  "name": "Ashmit Gogoi",
  "stage_names": ["Ashmit"],
  "handles": {"instagram": "ashmit_gogoi", "youtube": "UNKNOWN", "twitter_x": "UNKNOWN", "tiktok": "UNKNOWN"},
  "team": "OpenAI",
  "roster_type": "Exclusive",
  "roster_location": "Mumbai",
  "city": {"value": "Mumbai", "confidence": "Likely"},
  "categories": ["Business", "Finance", "Economics", "Policy", "Self-help / Motivation", "Fitness / Gym", "Political commentary", "Lifestyle / Campus life"],
  "tags": ["Business", "Finance", "Economics", "Policy", "Econ and Stats student", "Mumbai", "St. Xavier's College Mumbai", "IIM Indore", "Motivation", "Gym", "Debate", "Assam", "Northeast India", "Cashfree", "OpenAI", "Kodak"],
  "associated_account": "opraahfx",
  "public_biz_email": "UNKNOWN",
  "age_publicly_stated": "20 in Nov 2026; 19 in Oct-Nov 2025",
  "exact_dob": "UNKNOWN",
  "gender_pronouns": "UNKNOWN",
  "paid_brand_deals_verified_last_30_ig": 0,
  "paid_brand_deals_likely_last_30_ig": 1,
  "paid_brand_deals_likely_historical_ig": 2,
  "verified_paid_brand_deals": [],
  "likely_brand_deals": ["Cashfree Payments (Historical, 2026-08-19 + 2026-08-20)", "OpenAI + Kodak gift unboxing (Last 30, 2026-11-21)"],
  "creator_collabs": ["pranavpun", "anaheezpatel", "evaah_roy"],
  "organic_mentions_not_paid": ["TVS", "Swiggy", "Spinny", "IndiGo", "Adani Group", "SHEIN", "Plum BodyLovin"],
  "brand_safety": "Caution",
  "unknown_fields": ["exact_dob", "hometown", "gender_pronouns", "relationship", "youtube_handle", "public_biz_email", "rates", "audience_demographics", "deal_terms_cashfree", "deal_terms_openai_kodak"]
}
```

## 4. Brand Audit - Last 30 Instagram + Historical + YouTube

### 4A. Method + Definitions
- Fetch: fetch_posts, authors [@ashmit_gogoi], platform INSTAGRAM, limit 50, since 2024-01-01. Returned 50 items, sorted creation_time DESC, 2026-10-06 to 2026-11-27 in this fetch window (highlights consumed slots, see Audit).
- Last 30 = FIRST 30 items as returned by fetch_posts (per instruction). This includes Highlights, because fetch returns them. Highlights are counted as C unless they show a full demo / disclosure.
- A = Verified Paid: #ad / paid partnership / sponsored / use code found in caption / narrative / view_posts.
- B = Likely: full product demo / unboxing / promo with CTA, NO disclosure found.
- C = Not Sponsored: no brand demo, no disclosure, organic / personal / event / highlight.
- Cross-check: Feed-only (POST/REEL, excluding Highlights) in the 50 fetched = 28 feed posts. Adding the next 2 feed posts from content_search (2026-09-15 x2, both C) gives a feed-only 30 with the SAME counts A=0, B=1, C=29. Both definitions agree; primary table below is the first-30-as-returned.
- Historical Paid: any B outside Last 30. Cashfree x2 qualifies.
- Captions: post_caption_text was empty for most fetch rows; classification uses narratives + view_posts for key candidates (Cashfree, OpenAI/Kodak). Manual in-app caption check still required before a pitch claims zero Verified Paid, because a disclosure could sit in a caption not returned by fetch.

**Counts:** Fetched = 50, First 30 as returned: A = 0, B = 1, C = 29, Total = 30, Match = YES. Feed-only cross-check: A = 0, B = 1, C = 29, Total = 30, Match = YES.

### 4B. Last 30 Instagram - DATE | URL | BRAND | TYPE
- 2026-11-27 | https://www.instagram.com/p/DgP3ap0CI5i/ | NONE FOUND | C - Speaker Curation fest carousel, St. Xavier's College, Mumbai
- 2026-11-26 | https://www.instagram.com/stories/highlights/18113759671817870/?story_media_id=4038798638290490485 | NONE FOUND | C - Highlight, caption emoji only
- 2026-11-26 | https://www.instagram.com/stories/highlights/18113759671817870/?story_media_id=4038797765455858547 | NONE FOUND | C - Highlight, blank
- 2026-11-26 | https://www.instagram.com/reel/DgLjDUdo4Vi/ | Swiggy (organic joke) | C - Gym starter-pack joke, Swiggy discount line, no demo / CTA, NOT paid
- 2026-11-26 | https://www.instagram.com/reel/DgLLc6HIybV/ | NONE FOUND | C - Gym flex, "Just lift and walk"
- 2026-11-25 | https://www.instagram.com/reel/DgK7bmFILe4/ | NONE FOUND | C - Gym posing
- 2026-11-24 | https://www.instagram.com/reel/DgIjkCKIOVB/ | TVS (organic explainer) | C - TVS business explainer, no demo / CTA, NOT paid
- 2026-11-23 | https://www.instagram.com/reel/DgElPtioU6Q/ | NONE FOUND | C - Advice to 16-year-old self, states 20, IIM Indore mentioned in narrative
- 2026-11-22 | https://www.instagram.com/reel/DgBTW4-Idg5/ | NONE FOUND | C - Fitness montage
- 2026-11-22 | https://www.instagram.com/reel/DgBFSgmojiJ/ | NONE FOUND | C - Gym flex
- 2026-11-21 | https://www.instagram.com/reel/DgAawEkMfQo/ | NONE FOUND | C - St. Xavier's Debate Society event
- 2026-11-21 | https://www.instagram.com/reel/Df-nyjqIGhd/ | OpenAI + Kodak | B - Full unboxing of "Coolest creator event gift ft. OpenAI and Kodak", Kodak Charmera keychain camera, no #ad / disclosure found
- 2026-11-19 | https://www.instagram.com/stories/highlights/18074012504628943/?story_media_id=4033936188323811790 | NONE FOUND (protein supplier, no brand named) | C - Highlight caption "favourite protein supplier", no brand named, no demo
- 2026-11-19 | https://www.instagram.com/stories/highlights/18074012504628943/?story_media_id=4033935140813174581 | OpenAI (event) | C - Highlight "Creators Day by OpenAI", event attendance, no demo / CTA
- 2026-11-19 | https://www.instagram.com/stories/highlights/18074012504628943/?story_media_id=4033910687299286758 | NONE FOUND | C - Highlight @pranavpun peer, no brand
- 2026-11-19 | https://www.instagram.com/stories/highlights/18074012504628943/?story_media_id=4033862100053924347 | NONE FOUND | C - Highlight @anaheezpatel peer
- 2026-11-19 | https://www.instagram.com/stories/highlights/18074012504628943/?story_media_id=4033837326204481357 | OpenAI / ChatGPT (event greeting) | C - Highlight "Hello @openai @chatgptindia", greeting only, no demo
- 2026-11-15 | https://www.instagram.com/stories/highlights/17947214310317342/?story_media_id=4030958738046717984 | NONE FOUND | C - Highlight "Tren twinks", no brand demo
- 2026-11-09 | https://www.instagram.com/stories/highlights/18113759671817870/?story_media_id=4026126284484049739 | NONE FOUND | C - Highlight, blank
- 2026-11-09 | https://www.instagram.com/stories/highlights/18113759671817870/?story_media_id=4026126181320914518 | NONE FOUND | C - Highlight, blank
- 2026-11-09 | https://www.instagram.com/stories/highlights/18113759671817870/?story_media_id=4026125833134951729 | NONE FOUND | C - Highlight, blank
- 2026-11-08 | https://www.instagram.com/p/DfeP1YPiO8z/ | NONE FOUND | C - 19-slide photo-dump, IIM Indore campus / friends
- 2026-11-06 | https://www.instagram.com/stories/highlights/18113759671817870/?story_media_id=4024477274178351096 | NONE FOUND | C - Highlight, peer post
- 2026-11-06 | https://www.instagram.com/reel/DfZwfV5IQtw/ | NONE FOUND | C - Reel featuring "16 yo natty lifter" text, no brand
- 2026-11-06 | https://www.instagram.com/stories/highlights/17947214310317342/?story_media_id=4024458627150002523 | NONE FOUND | C - Highlight, gym split text, no brand demo
- 2026-10-31 | https://www.instagram.com/stories/highlights/18113759671817870/?story_media_id=4020236187633395985 | NONE FOUND | C - Highlight, debate break at IIM Indore
- 2026-10-31 | https://www.instagram.com/stories/highlights/18113759671817870/?story_media_id=4020018101759771436 | NONE FOUND | C - Highlight, peer text
- 2026-10-29 | https://www.instagram.com/stories/highlights/18113759671817870/?story_media_id=4018723730502496954 | NONE FOUND | C - Highlight, blank
- 2026-10-19 | https://www.instagram.com/stories/highlights/17947214310317342/?story_media_id=4011245545410008774 | NONE FOUND | C - Highlight, broke glasses / workout
- 2026-10-18 | https://www.instagram.com/stories/highlights/18113759671817870/?story_media_id=4010489001198246546 | NONE FOUND | C - Highlight, Diwali text

**Date note:** view_posts showed the OpenAI/Kodak reel as 2026-11-20; fetch_posts showed 2026-11-21. Table uses fetch date (2026-11-21). Difference is timezone / tool date handling, not a different post.

### 4C. Historical Paid - Outside Last 30 (B = Likely, NOT Verified Paid)
| Brand | Date | URL | Evidence | Disclosure |
|---|---|---|---|---|
| Cashfree Payments | 2026-08-19 | https://www.instagram.com/reel/DcNN40foAXf/ | Full storytime promo: settlement-delay story, Cashfree logo + comparison graphic, waived fees up to 20 lakh, next-day settlement, dedicated manager, "link in bio" CTA | NONE found - no #ad / paid partnership / sponsored / use code in summary |
| Cashfree Payments | 2026-08-20 | https://www.instagram.com/reel/DcRJk2uIs7i/ | Same full promo, tagged @go_cashfree, logo + comparison graphic, "sign up via link in bio" | NONE found - no #ad / paid partnership / sponsored / use code in summary |

**Why B not A:** Both reels are full product demos with CTA, which meets B. A requires an explicit disclosure marker. None was found in the summaries / view_posts narrative. Do NOT call Cashfree Verified Paid. Ask creator / check in-app caption before pitching it as Verified Paid.
**Why not C:** A full demo + CTA is not organic discussion. TVS / Spinny / IndiGo explainers stay C because they discuss a company without demo / CTA / link.

### 4D. YouTube Paid Audit - UNKNOWN / PARTIAL
- Method: Web search "ashmit_gogoi YouTube", "Ashmit Gogoi YouTube", "ashmit_gogoi Cashfree", "Ashmit Gogoi ashmit_gogoi Instagram creator" (4 searches total, 2026-11-28). No verified YouTube channel / handle found. Roster YT field blank.
- Result: YT #ad = UNKNOWN. Cannot audit Last 30 YouTube without a verified handle.
- Own-post claim (not a channel proof): 2025-10-28 reel says he made YouTube videos at age 11, ran Fiverr, clothing brand, web agency, podcast "Our Tragic Comedy". That is a claim about past activity, not a verified current channel or deal.
- Confidence: UNKNOWN, not zero. Do NOT claim zero YouTube deals.

### 4E. Creator Collabs - Last 30 window
| Collab peer | Platform | Evidence | Date | Type |
|---|---|---|---|---|
| @pranavpun | Instagram Highlight | Met at OpenAI event | 2026-11-19 | Peer, NOT brand |
| @anaheezpatel | Instagram Highlight | Reunited | 2026-11-19 | Peer, NOT brand |
| Evaah Roy / Anushka Dalal | Instagram Carousel | Speaker Curation teammates | 2026-11-27 | Peer / campus, NOT brand |

### 4F. Organic Mentions - NOT Paid - Do NOT pitch as past brand work
| Mention | Where | Why NOT paid |
|---|---|---|
| TVS | Reel 2026-11-24 | Explainer about TVS, no demo / CTA / disclosure |
| Spinny | Reel 2026-10-13 | Used-car startup IPO explainer, no demo / CTA |
| IndiGo | Reel 2026-10-07 | Business-model explainer, no demo / CTA |
| Adani Group | Reels 2026-10-09/10 | Critical regulatory commentary, no demo / CTA |
| Swiggy | Reel 2026-11-26 | Discount joke in gym starter-pack, no demo / CTA |
| SHEIN / Plum BodyLovin | Carousel 2026-08-27 | Event shirts / gift bag visible in photo-dump, no demo / CTA |
| Stake.com | Reel 2026-05-17 montage grid | Text in thumbnail grid mentions Stake.com sponsorship as a TOPIC in his trial-reel grid - context UNKNOWN, NOT a verified deal for this creator. B-verify, do not pitch as paid. |

**Brand history summary for pitching:** Verified Paid = NONE found. Likely = Cashfree (Historical, 2 reels) + OpenAI/Kodak gift unboxing (Last 30, 1 reel). That means past fintech promo is Likely, not Verified, and gift ≠ paid deal. Do NOT invent a past brand to make dossier look complete.

## 5. Content DNA - For Chatbot Retrieval

- Instagram: Business / finance / economics / policy explainers, direct-to-camera monologues, with gym / fitness montages and campus photo-dumps.
- Signature: "Don't be an NPC starting an online business", business explainer series (TVS, Spinny, IndiGo, Adani, SEBI / F&O, Assam GSDP, Supreme Court vs private hospitals), motivational "take action" reels, "two fans of X" meme rant series.
- Posting: Dense Oct-Nov 2026 in fetch; 50 items returned included 22 Highlights + 28 feed posts, feed back to 2026-10-06 in fetch, older feed found via content_search back to 2025-10-08.
- Growth claim (own post, not independently verified): 2025-12-07 reel says 2.2M views in last 30 days, 8,527 followers, started content 1.5 months earlier. Content_search shows 50K followers label on later posts vs 47K profile fetch - treat follower counts as snapshot-dependent, not a growth proof.
- Audience: Students, young founders, econ / finance / policy-interested youth, gym audience. Comments mix English, Hindi / Hinglish, Assamese.
- Top / notable content in sample: Cashfree promo reels (2026-08-19/20), Assam GSDP explainer (2026-01-03, per content_search), political reels (2026-07-21, 2026-06-01), Malhar 2025 carousel (2026-08-27), OpenAI Creators Day highlights (2026-11-19).

## 6. Brand Safety - Structured

```yaml
brand_safety: Caution
flags:
  - id: flag_001
    date: 2026-11-21
    url: https://www.instagram.com/reel/Df-nyjqIGhd/
    issue: Full gift unboxing (OpenAI + Kodak) with no disclosure found in summaries
    impact: Disclosure compliance check before any gift / paid pitch
  - id: flag_002
    date: 2026-08-19
    url: https://www.instagram.com/reel/DcNN40foAXf/
    issue: Full Cashfree promo with "link in bio" CTA, no #ad / disclosure found in summaries
    impact: Fintech disclosure / financial-promotion compliance check; conflict flag for other payment gateways - ask creator
  - id: flag_003
    date: 2026-08-20
    url: https://www.instagram.com/reel/DcRJk2uIs7i/
    issue: Same Cashfree promo, tagged @go_cashfree, link-in-bio CTA
    impact: Same as flag_002
  - id: flag_004
    date: 2026-07-21
    url: https://www.instagram.com/reel/DbBmU9PISFR/
    issue: Polarised political monologue - protests, government accountability, BJP criticism, Manipur / CJP / Ken-Betwa
    impact: Political brands / government-adjacent brands should review before pitch; polarised comments
  - id: flag_005
    date: 2026-06-01
    url: https://www.instagram.com/reel/DZBQppMs7LL/
    issue: Polarised political debate - reservation / meritocracy, CAA/NRC, left-liberal criticism
    impact: Same as flag_004; divisive comments
  - id: flag_006
    date: 2026-08-27
    url: https://www.instagram.com/p/Dci9HnuCHms/
    issue: Alcohol ad visible in background (Dram Bell whisky ad in restaurant selfie) + Jinro Soju cup in other carousel 2026-04-11
    impact: Alcohol-adjacent background, not creator drinking in summary; review for alcohol / family brands
  - id: flag_007
    date: 2026-11-25
    url: https://www.instagram.com/reel/DgK7bmFILe4/
    issue: Shirtless / shirt-lift gym flex content
    impact: Review for family / conservative brands
  - id: flag_008
    date: 2026-05-17
    url: https://www.instagram.com/reel/DYaiBeVS3qA/
    issue: Thumbnail grid in montage mentions Stake.com sponsorship as a topic
    impact: UNKNOWN context - do not pitch as Stake deal; ask creator if any gambling-brand association exists
controversies_found: NONE in news search (web search found no news controversy for this creator)
apologies_found: NONE
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Exact DOB | UNKNOWN | Own age posts + web search | Own posts state age 19 (2025) and 20 (2026-11-23), but no exact date stated. Age post date != birthday date. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated. Do not assume from content. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated. Friend / peer photos are not relationship proof. |
| Hometown | UNKNOWN | Web search + content | Assam / Northeast affinity in content (Assam GSDP, Assamese comments) is NOT hometown proof. |
| Education - full | Likely, not Verified | Bio + content + web search | Bio says Econ and Stats student. Own content links St. Xavier's College, Mumbai (fest / Debate Society) and IIM Indore (Nov 2026 carousel / reel). Both associations are Likely, but enrolment / degree / dates are NOT independently verified - do not state as Verified enrolment. |
| YouTube handle | UNKNOWN | Roster blank + 4 web searches | No verified channel found. Own claim of YouTube videos at age 11 is not a handle. |
| Public biz email | UNKNOWN | Bio fetch | Bio has no email. Do not use roster internal contact in public dossier. |
| Rates / Availability | UNKNOWN | Bio + posts | No rate card published. |
| Audience demographics | UNKNOWN | Profile + content | Follower counts only, no age / gender / city split. |
| Deal terms - Cashfree | UNKNOWN | View_posts + content_search | No fee, duration, exclusivity, or contract disclosed publicly. Do not invent. |
| Deal terms - OpenAI / Kodak | UNKNOWN | View_posts + content_search | Gift shown, no paid terms disclosed. Gift != paid deal. |
| AI-company deals claim | UNKNOWN | Own post 2025-10-28 | Own reel says "signing deals with AI companies" - no company names, no proof. Mark as own claim, not Verified deal. |
| DPS Nazira Ashmit Gogoi | REJECTED | Web search | DPS Nazira / IDE Bootcamp / rowing results for an Ashmit Gogoi exist, but no link proving it is THIS creator. REJECTED - do not merge. |
| Guru.com / TrueLancer Ashmit Gogoi, Assam | REJECTED | Web search | Graphic designer / freelancer Ashmit Gogoi from Assam / Sivsagar exists, but no link proving it is THIS creator. REJECTED - do not merge. |
| pimg-guru Resume / Aesthetic Matter | REJECTED as identity proof | Web search | Resume says Instagram e-commerce startup Aesthetic Matter Apr 2021-Mar 2024, which MATCHES own clothing-brand story, but resume identity is not verified as this creator. Use only own-post claim for Aesthetic Matter, not resume details. |
| Angusmita / Ashim / other Gogoi creators | REJECTED | Web search | Different people (Angusmita Gogoi, Ashim Gogoi, etc.). REJECTED - do not merge. |
| Awards / TV / Film | UNKNOWN | Web search | No award / TV / film found. Mark UNKNOWN, not zero. |
| Instagram full captions | PARTIAL | Fetch + view_posts 5 posts | Captions empty for most fetch rows. Narratives used as proxy. Manual in-app caption check needed for disclosure verification. |
| YouTube Last 30 paid audit | UNKNOWN | Web search | No handle, no channel page to audit. |

**Rule for all future creators:** If a fact is UNKNOWN, we MUST list what search was done and what false candidate was rejected. UNKNOWN without search log is not allowed.

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Ashmit worked with any brand before? A: No VERIFIED PAID deal found. Likely: Cashfree Payments, 2 reels 2026-08-19 + 2026-08-20, full promo + link in bio, no #ad found. Likely gift: OpenAI + Kodak unboxing, 2026-11-21, no disclosure found. Ask creator to confirm paid vs gift before pitching as Verified.
- Q: Who is he? A: Ashmit Gogoi, @ashmit_gogoi, Exclusive, Team OpenAI (roster), Business / Finance / Economics / Policy, Econ and Stats student, Mumbai (Likely).
- Q: What is his best content for a fintech brand? A: Finance explainers (TVS, Spinny, IndiGo, SEBI / F&O, Assam GSDP) + Cashfree promo as Likely proof - but disclosure compliance must be fixed first.
- Q: Is he safe for a family brand? A: Caution - review political reels 2026-07-21 + 2026-06-01, gym flex content, alcohol ad in background of 2026-08-27 carousel, and Cashfree disclosure gap before pitch.
- Q: Where is he based? A: Mumbai - Likely, from roster Mumbai + Mumbai / St. Xavier's content.
- Q: How to contact? A: No public biz email in bio fetched. Bio lists @opraahfx (Likely associated). Internal roster contact is internal only.
- Q: Does he have YouTube? A: UNKNOWN - roster YT blank, no verified channel found in search 2026-11-28. Do not invent a handle.
- Q: How old is he? A: Publicly stated 20 in Nov 2026, 19 in Oct-Nov 2025. Exact DOB UNKNOWN.

## 9. Audit + Counts

- Instagram fetch: Fetched = 50, First 30 as returned: A = 0, B = 1, C = 29, Total = 30, Match = YES.
- Instagram fetch composition: 50 = 28 feed (POST/REEL) + 22 Highlights. Feed-only cross-check: 28 feed + 2 next feed from content_search (2026-09-15 x2, both C) = 30 feed, A = 0, B = 1, C = 29, Match = YES.
- Historical Likely (B) outside Last 30: Cashfree x2 (2026-08-19, 2026-08-20).
- Verified Paid (A) Last 30 + Historical: 0.
- YouTube paid audit: UNKNOWN - no verified handle, 0 descriptions checked (no channel to check).
- Creator collabs distinct in Last 30: 3 peers (pranavpun, anaheezpatel, Evaah Roy / Anushka Dalal group).
- Organic mentions distinct: 7 (TVS, Swiggy, Spinny, IndiGo, Adani Group, SHEIN, Plum BodyLovin).
- COUNT_MISMATCH_FLAG: NONE for IG counts (both definitions agree). FLAG for YouTube - UNKNOWN, not zero. FLAG for full captions - PARTIAL.
- Changed counts: First run for this creator, no re-run. If second run differs, log both, do not overwrite.
- Missing / UNKNOWN list: See Section 7.
- MISSING_URL_TO_VERIFY: Full Instagram captions in-app for Cashfree + OpenAI/Kodak (disclosure check), YouTube handle / channel, deal terms for Cashfree and OpenAI/Kodak, education enrolment proof.

## 10. Sources

- Roster baseline 16 Nov 2026 - as supplied: Creator 108, Ashmit Gogoi, Team OpenAI, Loc roster Mumbai, IG https://www.instagram.com/ashmit_gogoi/ (47600), YT blank.
- Instagram profile fetched 28 Nov 2026 - @ashmit_gogoi, 47K followers, 1.7K following, 180 posts, verified, bio as quoted.
- Instagram fetch 50 posts - fetch_posts, @ashmit_gogoi, INSTAGRAM, limit 50, since 2024-01-01, sorted creation_time DESC, 2026-10-06 to 2026-11-27 in fetch.
- content_search 28 Nov 2026 - @ashmit_gogoi, 85 total results page 1, plus Cashfree-specific search 2 results, covering Cashfree 2026-08-19/20, OpenAI/Kodak, political, Assam, IIM Indore, Malhar.
- view_posts 28 Nov 2026 - 5 posts: Cashfree 2026-08-20, OpenAI/Kodak 2026-11-21, Malhar carousel 2026-08-27, meme-rant 2026-09-15 x2.
- Web search 28 Nov 2026 - 4 searches: "Ashmit Gogoi ashmit_gogoi Instagram creator", "\"Ashmit Gogoi\" fashion lifestyle", "ashmit_gogoi Cashfree Payments ad collaboration", "\"ashmit_gogoi\" YouTube" - no verified YT, no news controversy, false candidates rejected in Section 7.

---
# END OF FILE - This file is the single source of truth for Creator 108 for chatbot ingestion.
