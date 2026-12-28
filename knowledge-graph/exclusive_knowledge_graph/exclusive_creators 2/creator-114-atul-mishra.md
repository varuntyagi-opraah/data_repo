---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 114
# File format: Markdown + YAML frontmatter + Triples + JSON. Designed for RAG / chatbot ingestion.
# Rule: UNKNOWN = searched, not found, or found candidate REJECTED as different person. Never invented.
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_114_atul_mishra
id: creator_114_atul_mishra
type: creator
name: Atul Mishra
stage_names: ["Atul Mishra", "Half Pant Wala Damad", "Mishrapur"]
handles:
  instagram: "@iammishra009"
  youtube: "@mishrapur"
  twitter_x: UNKNOWN
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: Entertainment
  location_roster: New Delhi
  instagram_followers_roster_2026_11_16: 197210
  youtube_subscribers_roster_2026_11_16: 398000
  management: Opraah
  dedup_status: UNKNOWN_NOT_CHECKED_IN_THIS_FILE
  dedup_checked: 2026-11-28
current_metrics_checked_2026_11_28:
  instagram_followers: 200000
  instagram_following: 520
  instagram_posts: 670
  instagram_verified: true
  instagram_bio: "My mom is my Superstar ♥️ | Managed by: @opraah.in | Email📮: Atul.collabs@gmail.com"
  youtube_subscribers_2026_11_27_vidiq: 397000
  youtube_total_views_2026_11_27_vidiq: 359565542
  youtube_videos_2026_11_27_vidiq: 552
  youtube_channel_started: "2020-04-09"
  youtube_country: India
confidence_policy: "Verified = roster or own post/profile or tracker with date. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 114 - Atul Mishra / Mishrapur - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_114_atul_mishra | Verified | roster | 2026-11-16 |
| real_name | Atul Mishra | Verified | roster + Instagram profile name | 2026-11-28 |
| stage_name | Atul Mishra / Mishrapur / Half Pant Wala Damad | Likely | IG profile + YT handle + content_search nickname "Half Pant Wala Damad" | 2026-11-28 |
| instagram_handle | @iammishra009 | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | @mishrapur | Verified | Roster + vidIQ @mishrapur, top videos match IG damad skits | 2026-11-28 |
| twitter_handle | UNKNOWN | Unknown | No X handle found in bio / search | 2026-11-28 |
| tiktok_handle | UNKNOWN | Unknown | No TikTok handle found | 2026-11-28 |
| snapchat_handle | UNKNOWN | Unknown | No Snapchat handle found | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | Entertainment | Verified | roster | 2026-11-16 |
| current_city | New Delhi | Likely | Roster New Delhi + IG post at New Delhi Railway Station 2026-10-19 | 2026-11-28 |
| hometown | UNKNOWN | Unknown | No hometown publicly stated; roster city != hometown proof | 2026-11-28 |
| age_note | UNKNOWN - do not infer from photos | Unknown | No age / DOB publicly stated by creator | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | No DOB publicly stated | 2026-11-28 |
| height | UNKNOWN | Unknown | No public source found | 2026-11-28 |
| education | UNKNOWN | Unknown | No public source found | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator; do not assume from skit roles | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated; skit wife / saas / dadi are characters, not real-relationship proof | 2026-11-28 |
| languages | Hindi + English (on-screen text) | Verified | Content narratives: Hindi dialogue + English on-screen text | 2026-11-28 |
| primary_category | Comedy | Verified | Roster Team Entertainment + content is Hindi family comedy | 2026-11-28 |
| secondary_categories | Entertainment, Family Comedy, Lifestyle, Commentary | Verified | Content: Sasural skits + Bigg Boss commentary + POV skits | 2026-11-28 |
| manager | @opraah.in | Verified | Instagram bio | 2026-11-28 |
| public_biz_email | Atul.collabs@gmail.com | Verified | Public Instagram bio | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | Caution | Likely | See Section 6 | 2026-11-28 |

## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:atul_mishra
type: Creator
name: Atul Mishra
aliases: [Mishrapur, Half Pant Wala Damad]
handles:
  instagram: iammishra009
  youtube: mishrapur
team: Entertainment
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: iammishra009
  followers_2026_11_16: 197210
  followers_2026_11_28: 200000
  following: 520
  posts: 670
  verified: true
  country_account_based_in: India
- entity_id: platform:youtube
  type: Platform
  handle: mishrapur
  subscribers_2026_11_16: 398000
  subscribers_2026_11_27: 397000
  total_views_2026_11_27: 359565542
  videos_2026_11_27: 552
  started: 2020-04-09
  country: India
```

### 2.3 Manager / Agency Entity
```yaml
entity_id: org:opraah_in
type: Manager
name: Opraah
handle: "@opraah.in"
relationship: MANAGES creator:atul_mishra
source: Instagram bio
confidence: Verified
note: Same handle as Creator 1 manager in that file; do not merge creators.
```

### 2.4 City Entity
```yaml
entity_id: place:new_delhi
type: City
name: New Delhi
confidence: Likely
evidence: [roster New Delhi, IG reel at New Delhi Railway Station 2026-10-19]
exact_address: UNKNOWN_NEVER_COLLECT
```

### 2.5 Brand Entities - LIKELY (B), NOT Verified Paid (A = 0)
```yaml
- entity_id: brand:chatgpt_openai
  type: Brand
  product: ChatGPT voice mode
  collab_type: B_LIKELY_INTEGRATION_VERIFY
  evidence: Two full demos in Last 30 (2026-10-28 and 2026-10-27), Dadi uses ChatGPT voice, no #ad / disclosure found in available narratives
  platform: Instagram
  dates: [2026-10-28, 2026-10-27]
  confidence: Likely, not Verified paid
- entity_id: brand:wow_tv
  type: Brand
  product: WOW TV streaming app
  collab_type: B_LIKELY_INTEGRATION_VERIFY_HISTORICAL
  evidence: Mid-skit pitch, logo on phone, offer stated as Rs 699 for 3 months, 1 crore+ downloads, 5000+ micro-drama shows, no #ad found
  platform: Instagram
  date: 2026-06-25
  confidence: Likely, not Verified paid
- entity_id: brand:unknown_sponsored_video
  type: Brand
  product: UNKNOWN
  collab_type: SELF_ADMISSION_ONLY
  evidence: 2026-10-27 post is a joke about "after paid collab" / "my sponsored video" - proves a sponsored video existed, brand/date NOT stated in that post
  platform: Instagram
  date: 2026-10-27
  confidence: Likely that a paid collab existed; Unknown brand
```

### 2.6 Organic Product Entities (Organic Visible, NOT Paid)
```yaml
- entity_id: product:fun_flips
  type: Product
  mention_type: ORGANIC_VISIBLE_EATING
  post: 2026-10-28 reel - holding/eating Fun Flips Curly Puffs Masala, Karva Chauth skit
  paid: false
- entity_id: product:iphone
  type: Product
  mention_type: ORGANIC_MENTION_JOKE
  post: 2026-10-28 reel - joke about saving for iPhone 18 Pro
  paid: false
- entity_id: product:starbucks
  type: Product
  mention_type: ORGANIC_VISIBLE_SKIT
  post: 2026-10-02 reel - "How to pretend rich at Starbucks", cup labelled ATUL
  paid: false
- entity_id: product:apple_airbnb
  type: Product
  mention_type: ORGANIC_SATIRE_TITLE
  post: 2026-09-27 reel - "If Apple owns airbnb" satire
  paid: false
- entity_id: product:usha_sewing
  type: Product
  mention_type: ORGANIC_VISIBLE_PROP
  post: 2026-10-06 reel - Tailor Bhaiya at Usha sewing machine
  paid: false
```

### 2.7 Series / IP Entities
```yaml
- entity_id: series:sasural_atul_ka
  type: Series
  name: "Sasural Atul Ka / When damad gets the bahu treatment at his sasural"
  premise: Son-in-law (damad) gets daughter-in-law (bahu) treatment; UNO REVERSE / role-reversal satire
  recurring_gags: [half-pant / full-pant, "Sorry mummy ji", "thu thu", Sharma ji ka damad]
  confidence: Verified from content_search + fetch
- entity_id: series:bigg_boss_commentary
  type: Series
  name: Bigg Boss commentary
  evidence: Posts 2026-11-25, 2026-11-09, 2026-10-02 about Bigg Boss / Qazi Touqeer
  confidence: Verified
```

## 3. Triples - Knowledge Graph

```text
creator:atul_mishra | HAS_REAL_NAME | Atul Mishra | Verified | Roster + IG profile | 2026-11-28
creator:atul_mishra | HAS_INSTAGRAM | @iammishra009 | Verified | Instagram profile | 2026-11-28
creator:atul_mishra | HAS_YOUTUBE | @mishrapur | Verified | Roster + vidIQ | 2026-11-28
creator:atul_mishra | BELONGS_TO_TEAM | Entertainment | Verified | Roster | 2026-11-16
creator:atul_mishra | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:atul_mishra | IS_MANAGED_BY | org:opraah_in | Verified | Instagram bio | 2026-11-28
creator:atul_mishra | HAS_PUBLIC_BIZ_EMAIL | Atul.collabs@gmail.com | Verified | Instagram bio | 2026-11-28
creator:atul_mishra | BASED_IN_CITY_LIKELY | place:new_delhi | Likely | Roster + New Delhi Railway Station reel | 2026-11-28
creator:atul_mishra | CREATES_SERIES | series:sasural_atul_ka | Verified | Content + fetch | 2026-11-28
creator:atul_mishra | HAS_LANGUAGE | Hindi | Verified | Content narratives | 2026-11-28
creator:atul_mishra | HAS_CATEGORY | Comedy | Verified | Roster + content | 2026-11-28
creator:atul_mishra | HAS_LAST30_IG | A=0 B=2 C=28 | Verified | Fetch 50, first 30 | 2026-11-28
creator:atul_mishra | HAS_VERIFIED_PAID_IG_LAST30 | 0 | Verified | No #ad / paid partnership found in first 30 | 2026-11-28
creator:atul_mishra | HAS_LIKELY_IG | ChatGPT x2 in Last 30 | Likely | Full demo, no disclosure found | 2026-11-28
creator:atul_mishra | HAS_HISTORICAL_LIKELY_IG | WOW TV 2026-06-25 | Likely | Full pitch, no disclosure found | 2026-11-28
creator:atul_mishra | SELF_ADMITS | Sponsored video existed, brand UNKNOWN | Likely | 2026-10-27 meta-joke post | 2026-10-27
```

## 4. JSON - Machine-readable Summary

```json
{
  "creator_id": "creator_114_atul_mishra",
  "name": "Atul Mishra",
  "handles": {"instagram": "@iammishra009", "youtube": "@mishrapur", "twitter_x": "UNKNOWN", "tiktok": "UNKNOWN", "snapchat": "UNKNOWN"},
  "roster": {"type": "Exclusive", "team": "Entertainment", "location_roster": "New Delhi", "instagram_followers_roster_2026_11_16": 197210, "youtube_subscribers_roster_2026_11_16": 398000},
  "current_metrics": {"instagram_followers_2026_11_28": 200000, "instagram_posts": 670, "youtube_subscribers_2026_11_27_vidiq": 397000, "youtube_total_views_2026_11_27_vidiq": 359565542, "youtube_videos_2026_11_27_vidiq": 552},
  "manager": "@opraah.in",
  "public_biz_email": "Atul.collabs@gmail.com",
  "primary_category": "Comedy",
  "secondary_categories": ["Entertainment", "Family Comedy", "Lifestyle", "Commentary"],
  "languages": ["Hindi", "English"],
  "city": {"value": "New Delhi", "confidence": "Likely"},
  "age_dob_pronouns_relationship": "UNKNOWN - not publicly stated",
  "last30_instagram": {"window": "2026-11-27 to 2026-10-18", "A_Verified_Paid": 0, "B_Likely": 2, "C_Not_Sponsored": 28, "total": 30, "match": "YES"},
  "last30_B_brands": ["ChatGPT (2026-10-28)", "ChatGPT (2026-10-27)"],
  "historical_likely": [{"brand": "WOW TV", "date": "2026-06-25", "type": "B"}],
  "youtube_paid_ad_search": {"found": 0, "confidence": "Partial - full YT Last 30 descriptions not scraped"},
  "brand_safety": "Caution",
  "tags": ["comedy", "family-comedy", "hindi-comedy", "sasural", "damad", "saas-bahu", "role-reversal", "uno-reverse", "bigg-boss-commentary", "pov-skits", "entertainment"]
}
```

## 4B. Paid History - Verified / Likely / Self-Admission

| Date | Platform | Brand | Title / Evidence | Type | Disclosure |
|---|---|---|---|---|---|
| 2026-10-28 | Instagram | ChatGPT | Dadi taught ChatGPT voice, full demo, AI gives comeback | B - LIKELY | NONE FOUND in narrative / view |
| 2026-10-27 | Instagram | ChatGPT | Dadi loses arguments, son opens ChatGPT voice, full demo | B - LIKELY | NONE FOUND in narrative / view |
| 2026-10-27 | Instagram | UNKNOWN brand | "Content creator after paid collab" - joke about his sponsored video getting no likes/shares | SELF-ADMISSION, NOT counted as A/B for that post | Post itself is meta-joke, not a brand promo |
| 2026-06-25 | Instagram | WOW TV | Damad / yoga-mat skit, mid-skit WOW TV pitch, logo + Rs 699 / 3 months + 1 crore+ downloads + 5000+ shows | B - LIKELY HISTORICAL | NONE FOUND - see date note below |

**Date note for WOW TV:** content_search lists Created 2026-06-25 12:26 IST; view_posts returned 2026-06-24 (likely UTC). File uses 2026-06-25 IST.

**YouTube #ad:** Web search 2026-11-28 for site:youtube.com mishrapur "#ad" OR sponsored returned 0 relevant paid results (only vidIQ trackers). Full YouTube Last 30 descriptions NOT scraped - see Section 7 PARTIAL.

## 4C. Layer A/B/C - Last 30 Instagram - DATE | URL | BRAND | TYPE
**Method:** Fetch 50 Instagram posts, sorted creation_time DESC, since 2024-01-01. First 30 = 2026-11-27 to 2026-10-18. Includes 1 Highlight in chronological position (row 10). Sensitivity: excluding Highlight, the 30th reel is 2026-10-17 C, totals unchanged A=0 B=2 C=28.
**Result for first 30:** A = 0, B = 2, C = 28, Total = 30, Match = YES.
**Confidence:** Likely, not Verified, because full captions were empty in fetch for most posts; classification used narratives + view_posts for the 2 B posts + paid-collab post + Fun Flips post. Manual full-caption check still needed for absolute A=0.

- 2026-11-27 | https://www.instagram.com/reel/DgPLzvNpjWR/ | NONE FOUND | C
- 2026-11-25 | https://www.instagram.com/reel/DgKM0P6JzZM/ | NONE FOUND | C - Bigg Boss / Qazi commentary
- 2026-11-22 | https://www.instagram.com/reel/DgCnFpMvgm6/ | NONE FOUND | C - villain / ghar ka chota beta
- 2026-11-22 | https://www.instagram.com/reel/DgCTas0BTEb/ | NONE FOUND | C - packaged shirts gift, no brand named
- 2026-11-19 | https://www.instagram.com/reel/Df6-hztpmxS/ | NONE FOUND | C - second-marriage argument skit
- 2026-11-18 | https://www.instagram.com/reel/Df4VE_3p6ub/ | NONE FOUND | C - damad bahu treatment
- 2026-11-18 | https://www.instagram.com/reel/Df3xxVWJvrX/ | NONE FOUND | C - tailor / suit-call skit
- 2026-11-16 | https://www.instagram.com/reel/DfzUlImp906/ | NONE FOUND | C - tailor / order skit
- 2026-11-15 | https://www.instagram.com/reel/DfwSOsmJ9fS/ | NONE FOUND | C - crying damad skit
- 2026-11-15 | https://www.instagram.com/stories/highlights/18288694150293674/?story_media_id=4030738265379823153 | NONE FOUND | C - Highlight, no narrative / brand found
- 2026-11-14 | https://www.instagram.com/reel/DfuLJLXyudv/ | NONE FOUND | C - gond ke laddoo skit
- 2026-11-13 | https://www.instagram.com/reel/DfrGLHjJXN8/ | NONE FOUND | C - privacy in Indian families skit
- 2026-11-10 | https://www.instagram.com/reel/DfkPlrIpplz/ | NONE FOUND | C - laalchi damad skit
- 2026-11-09 | https://www.instagram.com/reel/DfhybahPSvr/ | NONE FOUND | C - Bigg Boss rant
- 2026-11-06 | https://www.instagram.com/reel/DfZ7E-lJMxA/ | NONE FOUND | C - Diwali ethnic skit
- 2026-11-05 | https://www.instagram.com/reel/DfWVwzKJNJ6/ | NONE FOUND | C - Damad in parallel universe / Diwali
- 2026-11-01 | https://www.instagram.com/reel/DfMLW_NJ6HC/ | NONE FOUND | C - wedding POV skit
- 2026-10-31 | https://www.instagram.com/reel/DfKhQJRp7zZ/ | NONE FOUND | C - wedding POV skit
- 2026-10-28 | https://www.instagram.com/reel/DfCFTrypdmQ/ | ChatGPT | B - LIKELY, full ChatGPT voice demo, no disclosure found
- 2026-10-28 | https://www.instagram.com/reel/DfB-ofxphDP/ | Fun Flips (organic) / iPhone (mention) | C - organic visible / joke, NOT demo, NOT paid
- 2026-10-27 | https://www.instagram.com/reel/DfAC7iDJXkr/ | NONE in this post (brand UNKNOWN) | C - meta-joke about paid collab, NOT a brand promo in this post; see 4B self-admission
- 2026-10-27 | https://www.instagram.com/reel/De_S8pwJHGW/ | ChatGPT | B - LIKELY, full ChatGPT voice demo, no disclosure found
- 2026-10-26 | https://www.instagram.com/reel/De8tdg6JSsN/ | NONE FOUND | C - Punjabi sasural skit
- 2026-10-22 | https://www.instagram.com/reel/Deyni2gJbpw/ | NONE FOUND | C - bike caption only
- 2026-10-21 | https://www.instagram.com/reel/Dewd1jRpazt/ | NONE FOUND | C - feminist / unromantic wife, Karva Chauth
- 2026-10-21 | https://www.instagram.com/reel/DewH5DaJuHx/ | NONE FOUND | C - network-marketing satire, NOT paid
- 2026-10-21 | https://www.instagram.com/reel/Dev7KtvJFxh/ | NONE FOUND | C - Bigg Boss house guy skit
- 2026-10-19 | https://www.instagram.com/reel/Dere4rUpgkh/ | NONE FOUND | C - Saas & Damad parallel skit
- 2026-10-19 | https://www.instagram.com/reel/DeqpHRepzMD/ | NONE FOUND | C - New Delhi Railway Station, showoff gone wrong
- 2026-10-18 | https://www.instagram.com/reel/Deo2ADnJBEF/ | NONE FOUND | C - child on video call, see Brand Safety flag

## 5. Content DNA - For Chatbot Retrieval

- Instagram: Hindi family comedy, role-reversal. Signature series "Sasural Atul Ka" / "When damad gets the bahu treatment at his sasural" - damad scolded like bahu, half-pant vs full-pant gag, "Sorry mummy ji", Sharma ji comparisons, UNO REVERSE framing.
- Secondary IG: Bigg Boss commentary (Qazi Touqeer focus), POV wedding / family skits, Dadi / grandmother skits, Diwali / Karva Chauth seasonal skits.
- YouTube (@mishrapur): Same comedy DNA in Shorts/long-form. Top vidIQ videos: How to get a seat in Indian railway 52.97M (2024-12-09), How to pretend busy in sister's wedding 44.6M (2024-12-23), How to pretend rich in Starbucks 26.77M (2023-09-29), Airport Fanta 24.58M (2023-09-04), Dating / men will be men 21.73M (2022-08-28).
- Latest YouTube at check (vidIQ): "That one laalchi damad" Nov 14, 2026, 12.48K views in first 12 days, outlier 30.5x, engagement 3.2%.
- Comment sentiment in sampled posts: Overwhelmingly positive / affectionate, especially praise for mother-in-law / saas acting, relatable role-reversal, requests to continue series. Mixed / debate in 2026-04-13 wedding-ritual episode (religion / patriarchy debate) and 2026-02-27 Bihari / Punjabi episode (regional banter).
- Audience language: Hindi-dominant, Hinglish comments.

## 6. Brand Safety - Structured

```yaml
brand_safety: Caution
flags:
  - id: flag_001
    date: 2026-10-28
    url: https://www.instagram.com/reel/DfCFTrypdmQ/
    issue: ChatGPT full demo, no #ad / disclosure found - disclosure-compliance check needed before treating as paid or organic
    impact: Verify disclosure + deal terms with manager before pitching AI / app brands
  - id: flag_002
    date: 2026-10-27
    url: https://www.instagram.com/reel/De_S8pwJHGW/
    issue: Same ChatGPT demo pattern, second post in 2 days, no disclosure found
    impact: Same as flag_001; pattern suggests possible campaign - verify, do not assume
  - id: flag_003
    date: 2026-06-25
    url: https://www.instagram.com/reel/DZ_9cpqp0MI/
    issue: WOW TV full pitch with price/offer, no #ad found
    impact: Disclosure check for app / streaming brands
  - id: flag_004
    date: 2026-02-27
    url: https://www.instagram.com/reel/DVQhFIiCWrl/
    issue: Bihari damad / Punjabi sasural regional-stereotype skit + alcohol / drinking-culture jokes; comments included Punjabi vs Bihari banter
    impact: Review for brands sensitive to regional stereotyping / alcohol themes
  - id: flag_005
    date: 2026-10-11
    url: https://www.instagram.com/reel/DeV-W9DpHg2/
    issue: Man smoking cigarette on bridge in skit "Love softens the hardest heart" - outside Last 30, inside fetch 50
    impact: Smoking visual - check for family / health / youth brands
  - id: flag_006
    date: 2026-10-18
    url: https://www.instagram.com/reel/Deo2ADnJBEF/
    issue: Young child (approx 3-4, per content summary) appears on video call in skit
    impact: Child present in content - no sexualisation noted, but brands with child-safety rules should review
  - id: flag_007
    date: 2026-04-13
    url: https://www.instagram.com/reel/DXEykq9CPMb/
    issue: Wedding-ritual gender-swap episode sparked religion / patriarchy debate in comments
    impact: Mixed sentiment risk for brands sensitive to religious debate
  - id: flag_008
    date: recurring
    issue: Recurring loud scolding / belittling tone from saas character in character; played as comedy, some viewers note discomfort
    impact: Tone check for family-friendly brands
controversies_found: NONE linked to this creator in news/web search 2026-11-28 (search polluted by many other Atul Mishras - see Section 7)
apologies_found: NONE
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Exact DOB / Age | UNKNOWN | Bio + posts + web search iammishra009 / Atul Mishra birthday | No DOB / age publicly stated. Do not infer from photos in prompt or content. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated. Skit roles (damad / husband) are characters, not pronoun proof. |
| Relationship | UNKNOWN | Posts + content_search | Skit "wife Charu" / saas / dadi are characters. No real relationship publicly stated. |
| Hometown | UNKNOWN | Bio + content + roster | Roster New Delhi is location, not hometown proof. |
| Education / College | UNKNOWN | Web search + bio + content | No education stated. |
| Height | UNKNOWN | Web search | No height on bio / posts. |
| TikTok / Snapchat / X | UNKNOWN | Bio + web search | No handles found. |
| Rates / Availability | UNKNOWN | Bio + content | Only public biz email found. No rate card published. |
| Audience demographics | UNKNOWN | Comment read + trackers | Trackers give subs/views only, no age/gender/city split. |
| Awards / TV / Film | UNKNOWN | Web search | No award / TV / film found. Absence in search != proof of zero. |
| YouTube Last 30 paid audit | PARTIAL | Web search mishrapur #ad / sponsored, vidIQ top videos | 0 paid found in search, but full YT Last 30 descriptions not scraped. Needs manual check. |
| Instagram full captions | PARTIAL | Fetch + view_posts for 4 key posts | Captions empty in fetch for most posts. Narratives + view used as proxy. Manual caption check needed for absolute A=0. |
| WOW TV deal terms | UNKNOWN | Content narrative only | No contract / payment / #ad proof found. B only. |
| ChatGPT deal terms | UNKNOWN | Narratives + view_posts | No contract / #ad proof found. Could be organic trend / campaign - verify with manager. Do not claim OpenAI paid deal. |
| Rejected: Dr Atul Mishra surgeon Delhi | REJECTED | Web search Atul Mishra YouTube | Surgeon / knee-replacement channel @dratulmishra etc is a different person. Not this creator. |
| Rejected: Atul Mishra Palakkad @atulmishra____ | REJECTED | Web search | Socialveins Palakkad creator is a different person. Not iammishra009. |
| Rejected: Atul Mishra Nagpur / Prayagraj bhajan / TFI | REJECTED | Web search | Different Atul Mishras (Nagpur, Prayagraj singer, TFI writer). Not this creator. |
| Rejected: Sonu Kumar / Mirzapur Mishrapur poetry | REJECTED / NOT MATCHED | Web search "mishrapur" | One web result described a Sonu Kumar / Mirzapur poetry channel named Mishrapur - not matched to @mishrapur, whose vidIQ top videos match Atul's damad skits. Do not merge. |
| Rejected: Court / bail Atul Mishra cases | REJECTED | Web search - court results surfaced | Bail / criminal cases for other Atul Mishras - NO link found to @iammishra009. Do NOT attribute to this creator. |

**Rule:** If a fact is UNKNOWN, list what search was done and what false candidate was rejected. UNKNOWN without search log is not allowed.

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Atul worked with any brand before? A: No VERIFIED PAID (A) deal in Last 30 IG. Likely (B) integrations: ChatGPT x2 in Last 30, WOW TV historical 2026-06-25. Plus self-admission on 2026-10-27 that he had a sponsored video, brand UNKNOWN. Verify terms/disclosure with manager before claiming any deal as paid.
- Q: Who has he collabed with? A: No distinct creator collab handle verified in Last 30. Historical tag @kukutv_series on WOW TV post and @insanebalika tag on 2026-09-05 post were found in content_search, but collab relationship NOT verified. Skit co-actors (saas / dadi) are unnamed in available data.
- Q: What is his best content for a family / comedy brand? A: Sasural Atul Ka role-reversal series - damad gets bahu treatment, half-pant gag, saas acting praised. Top YT: railway seat 52.97M, pretend busy wedding 44.6M.
- Q: Is he safe for a family brand? A: Caution - review ChatGPT/WOW disclosure, Bihari/Punjabi + alcohol skit, smoking skit, child-appearance post before pitch.
- Q: Where is he based? A: New Delhi - Likely, from roster + New Delhi Railway Station reel.
- Q: How to contact? A: Public biz email in bio, plus managed by @opraah.in. Internal roster contact is internal only.
- Q: What is Mishrapur? A: His YouTube handle @mishrapur, also used as a stage name. Not the Sonu Kumar / Mirzapur poetry channel found in web search - rejected as different.

## 9. Audit + Counts

- Instagram fetch: Fetched = 50, Own = 50, Other = 0, A = 0, B = 2, C = 48, Total checked = 50, Match = YES.
- First 30 IG: A = 0, B = 2, C = 28, Total = 30, Match = YES.
- Full 50 IG: A = 0, B = 2, C = 48, Total = 50, Match = YES.
- YouTube paid sample: Web search mishrapur #ad / sponsored = 0 relevant, Confidence = Partial (full YT Last 30 descriptions not scraped).
- Historical Paid outside Last 30 IG: WOW TV B = 1 (2026-06-25), plus self-admission sponsored video brand UNKNOWN (2026-10-27, in Last 30 but not counted as A/B for that post).
- Creator collabs distinct in Instagram Last 30: 0 verified.
- Organic mentions distinct in Last 30 + fetch 50: Fun Flips, iPhone, Starbucks, Apple/Airbnb satire, Usha.
- COUNT_MISMATCH_FLAG: NONE for IG counts. FLAG for YouTube Last 30 - PARTIAL, and Instagram full captions - PARTIAL.
- Changed counts: First run for this creator, no re-run. If second run differs, log both, do not overwrite.
- Missing / UNKNOWN list: See Section 7.
- MISSING_URL_TO_VERIFY: Full YouTube 30 descriptions, full Instagram captions for ChatGPT / WOW TV posts, ChatGPT / WOW TV deal terms.

## 10. Sources

- Roster baseline 16 Nov 2026 - task roster: Exclusive, Team Entertainment, New Delhi, IG 197210, YT 398000.
- Instagram profile fetched 28 Nov 2026 - Atul Mishra @iammishra009, 200K followers, 520 following, 670 posts, verified, bio, account based in India.
- Instagram fetch 50 posts - 2024-01-01 to 2026-11-27, sorted creation_time DESC, all @iammishra009, 49 reels + 1 highlight.
- Instagram view_posts 28 Nov 2026 - ChatGPT 2026-10-28 + 2026-10-27, paid-collab meta post 2026-10-27, Fun Flips post 2026-10-28, WOW TV post 2026-06-25.
- Content search - Sasural Atul Ka series, WOW TV pitch, Bihari/Punjabi skit, wedding-ritual debate, DNP India / Dailyhunt attribution "This video has been taken from the iammishra009 Instagram account" (undated in search retrieval).
- YouTube tracker vidIQ @mishrapur - 397K subs, 359,565,542 views, 552 videos, started 2020-04-09, India, latest "That one laalchi damad" Nov 14 2026, top videos list, updated 2026-11-27.
- Web search - mishrapur #ad / sponsored - 0 relevant paid results; Atul Mishra name search - many different Atul Mishras rejected (Section 7).
- Web search - iammishra009 - no verified DOB / age / education / height found.

---
# END OF FILE - This file is the single source of truth for Creator 114 for chatbot ingestion.
