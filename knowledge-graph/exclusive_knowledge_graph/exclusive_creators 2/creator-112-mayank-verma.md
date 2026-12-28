---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 112
# File format: Markdown + YAML frontmatter + Triples + JSON. Designed for RAG / chatbot ingestion.
# Rule: UNKNOWN = searched, not found, or found candidate REJECTED as different person. Never invented.
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_112_mayank_verma
id: creator_112_mayank_verma
type: creator
name: Mayank Verma
stage_names: ["Favourite Engineer", "favourite.engineer"]
handles:
  instagram: "@favourite.engineer"
  youtube: UNKNOWN
  twitter_x: UNKNOWN
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: CAP
  location_roster: Gurugram
  instagram_followers_roster_2026_11_16: 188083
  youtube_subscribers_roster: UNKNOWN
  management: UNKNOWN
  dedup_status: UNKNOWN
  dedup_checked: 2026-11-28
current_metrics_checked_2026_11_28:
  instagram_followers: 190000
  instagram_following: 370
  instagram_posts: 110
  instagram_verified: true
  instagram_bio: "Simplifying AI & Tech | business.thefavourite@gmail.com | Managed by @opraah.in"
  instagram_website: "https://thefavourite.in/"
  instagram_country_account_based_in: India
  youtube_subscribers: UNKNOWN
  youtube_handle: UNKNOWN
confidence_policy: "Verified = roster or own post/profile or tracker with date. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 112 - Mayank Verma / Favourite Engineer - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_112_mayank_verma | Verified | roster | 2026-11-16 |
| real_name | Mayank Verma | Verified | roster + Instagram profile | 2026-11-28 |
| stage_name | Favourite Engineer / favourite.engineer | Verified | Instagram profile handle + bio theme | 2026-11-28 |
| instagram_handle | @favourite.engineer | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | UNKNOWN | Unknown | Roster blank + web search, no verified channel handle found | 2026-11-28 |
| youtube_channel_linked_by_one_video | One YouTube video found whose description links /favourite.engineer + thefavourite.in, title "I Tested 5 Viral Instagram Money Making Methods (Do They Work?)" | Likely | Web search / YouTube description | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | CAP | Verified | roster | 2026-11-16 |
| current_city | Gurugram | Likely | Roster location Gurugram; no city in public Instagram bio; no independent public confirmation of residence found | 2026-11-28 |
| hometown | UNKNOWN | Unknown | No hometown stated by creator | 2026-11-28 |
| age_dob | UNKNOWN | Unknown | No DOB / age publicly stated by creator | 2026-11-28 |
| pronouns_gender | UNKNOWN | Unknown | Not publicly stated by creator; do not assume | 2026-11-28 |
| height | UNKNOWN | Unknown | No public source found | 2026-11-28 |
| education | UNKNOWN | Unknown | No education / degree publicly stated by creator; do not merge other Mayank Verma resumes | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| languages | Hindi + English / Hinglish | Verified | Content narratives: Hindi speech + English on-screen text / titles | 2026-11-28 |
| primary_category | AI / Tech | Verified | Bio "Simplifying AI & Tech" + content | 2026-11-28 |
| secondary_categories | AI Tools, Career, Money-Making / Side Hustle, Productivity, Coding | Verified | Content narratives | 2026-11-28 |
| manager | @opraah.in | Verified | Instagram bio | 2026-11-28 |
| public_biz_email | business.thefavourite@gmail.com | Verified | Public Instagram bio | 2026-11-28 |
| public_website | https://thefavourite.in/ | Verified | Instagram profile website + YouTube video description | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier; no phone / vendor code in this file | 2026-11-16 |
| brand_safety | Caution | Likely | See Section 6 - earnings claims + clipping/copyright + undisclosed demos + synthetic media | 2026-11-28 |
| instagram_followers_roster | 188083 | Verified | roster | 2026-11-16 |
| instagram_followers_current | 190000 | Verified | Instagram profile fetch | 2026-11-28 |

## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:mayank_verma
type: Creator
name: Mayank Verma
aliases: [Favourite Engineer, favourite.engineer]
handles:
  instagram: favourite.engineer
  youtube: UNKNOWN
team: CAP
roster_type: Exclusive
city_roster: Gurugram
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: favourite.engineer
  followers_2026_11_16_roster: 188083
  followers_2026_11_28_profile: 190000
  following_2026_11_28: 370
  posts_2026_11_28: 110
  verified: true
  country_account_based_in: India
- entity_id: platform:youtube
  type: Platform
  handle: UNKNOWN
  subscribers: UNKNOWN
  note: One video description links to IG + thefavourite.in; channel handle/subs NOT verified - do not invent
- entity_id: platform:website
  type: Website
  url: https://thefavourite.in/
  relationship: LINKED_IN_BIO_AND_YOUTUBE_DESCRIPTION
  confidence: Verified
```

### 2.3 Manager Entity
```yaml
entity_id: org:opraah_in
type: Manager
name: Opraah
handle: "@opraah.in"
relationship: MANAGES creator:mayank_verma
source: Instagram bio
confidence: Verified
note: Same handle as Creator 1 manager in prior files - do not merge creators, only note same manager handle
```

### 2.4 City Entity - City-level only
```yaml
entity_id: place:gurugram
type: City
name: Gurugram
confidence: Likely
evidence: [roster location Gurugram]
exact_address: UNKNOWN_NEVER_COLLECT
note: Bio gives no city. Content mentions a Delhi cafe as an example in one tutorial - example location is NOT residence proof.
```

### 2.5 Associated / Coauthor Entities
```yaml
- entity_id: account:favourite_ai
  type: Account
  handle: "@favourite.ai"
  relationship: TAGGED / COAUTHOR on 2 carousels in fetch (2026-09-27, 2026-08-31)
  confidence: Likely associated account
  note: Do not assume it is a second personal account vs brand account - UNKNOWN
- entity_id: person:harish_ranveer
  type: Creator
  handle: "@harry_ranveer_the_videopreneur"
  relationship: COAUTHOR on 2026-09-28 reel
  confidence: Verified from fetch coauthors
```

### 2.6 Brand / Tool Entities - ALL B = LIKELY, NOT VERIFIED PAID
```yaml
- entity_id: brand:claude_anthropic
  type: AI Tool
  mention_type: HERO_DEMO_MULTIPLE
  posts_in_last_30: 2026-11-22 x2, 2026-11-20, 2026-11-19, 2026-11-16, 2026-11-15, 2026-10-28, 2026-10-12, 2026-10-10, 2026-10-09
  paid: UNKNOWN_NOT_VERIFIED
- entity_id: brand:chatgpt_openai
  type: AI Tool
  mention_type: HERO_DEMO_MULTIPLE
  posts_in_last_30: 2026-11-20, 2026-11-06, 2026-11-03, 2026-10-31, 2026-10-24, 2026-10-23, 2026-10-20, 2026-10-19
  paid: UNKNOWN_NOT_VERIFIED
- entity_id: brand:gemini_google
  type: AI Tool
  mention_type: HERO_DEMO
  posts_in_last_30: 2026-11-25, 2026-11-24
  paid: UNKNOWN_NOT_VERIFIED
- entity_id: brand:gtaclipper
  type: Tool / Network
  mention_type: HERO_DEMO
  posts_in_last_30: 2026-11-20, 2026-11-19, 2026-11-19
  paid: UNKNOWN_NOT_VERIFIED
  note: Described in narratives as "#1 GTA 6 Clipping Network" - creator wording, not independent verification
- entity_id: brand:vidrush
  type: AI Tool
  mention_type: HERO_DEMO
  posts_in_last_30: 2026-11-09
  paid: UNKNOWN_NOT_VERIFIED
- entity_id: brand:pdf_vault_truestoo
  type: Tool / Platform
  mention_type: HERO_CASE_STUDY_DEMO
  posts_in_last_30: 2026-11-12
  paid: UNKNOWN_NOT_VERIFIED
- entity_id: brand:openshorts
  type: Open-source Tool
  mention_type: HERO_DEMO_WITH_CLAUDE_CODE
  posts_in_last_30: 2026-11-22
  paid: UNKNOWN_NOT_VERIFIED
- entity_id: brand:higgsfield
  type: AI Tool
  mention_type: HERO_DEMO_WITH_CLAUDE
  posts_in_last_30: 2026-11-16
  paid: UNKNOWN_NOT_VERIFIED
- entity_id: brand:opusclip
  type: AI Tool
  mention_type: CONNECTOR_DEMO_WITH_CLAUDE
  posts_in_last_30: 2026-11-20, 2026-11-19
  paid: UNKNOWN_NOT_VERIFIED
- entity_id: brand:nutria
  type: App
  mention_type: CASE_STUDY_NOT_FULL_DEMO
  posts_in_last_30: 2026-10-15, 2026-10-14
  paid: UNKNOWN_NOT_VERIFIED
  note: Classified C - revenue case-study, not a demo of using Nutria itself
- entity_id: brand:github
  type: Platform
  mention_type: TUTORIAL_PLATFORM
  posts_in_last_30: 2026-11-03
  paid: false_per_classification_C
- entity_id: game:gta_6
  type: GameIP
  mention_type: HUSTLE_TOPIC_NOT_TOOL_DEMO
  posts_in_last_30: 2026-11-20, 2026-11-19 x2, 2026-11-18, 2026-11-16
  paid: UNKNOWN_NOT_VERIFIED
```

## 3. Triples - Knowledge Graph

```text
creator:mayank_verma | HAS_INSTAGRAM | @favourite.engineer | Verified | Instagram profile | 2026-11-28
creator:mayank_verma | HAS_YOUTUBE | UNKNOWN | Unknown | Roster blank + web search, no verified handle | 2026-11-28
creator:mayank_verma | BELONGS_TO_TEAM | CAP | Verified | Roster | 2026-11-16
creator:mayank_verma | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:mayank_verma | HAS_ROSTER_CITY | Gurugram | Likely | Roster | 2026-11-16
creator:mayank_verma | IS_MANAGED_BY | org:opraah_in | Verified | Instagram bio | 2026-11-28
creator:mayank_verma | HAS_PUBLIC_BIZ_EMAIL | business.thefavourite@gmail.com | Verified | Public Instagram bio | 2026-11-28
creator:mayank_verma | HAS_WEBSITE | https://thefavourite.in/ | Verified | Instagram profile + YouTube description | 2026-11-28
creator:mayank_verma | CREATES_CATEGORY | AI / Tech | Verified | Bio + content | 2026-11-28
creator:mayank_verma | CREATES_CATEGORY | AI Tools | Verified | Content | 2026-11-28
creator:mayank_verma | CREATES_CATEGORY | Money-Making / Side Hustle | Verified | Content | 2026-11-28
creator:mayank_verma | CREATES_FORMAT | Instagram Reels - AI tool demo / tutorial | Verified | Fetch 50 posts, Reels dominant | 2026-11-28
creator:mayank_verma | CREATES_FORMAT | Instagram Carousel - AI tool listicle / workflow | Verified | Fetch carousels | 2026-11-28
creator:mayank_verma | SPEAKS_LANGUAGE | Hindi + English / Hinglish | Verified | Content narratives | 2026-11-28
creator:mayank_verma | HAS_LIKELY_BRAND_INTEGRATION | brand:claude_anthropic | Likely | Full demo, no disclosure found in available narratives | 2026-11-28
creator:mayank_verma | HAS_LIKELY_BRAND_INTEGRATION | brand:chatgpt_openai | Likely | Full demo, no disclosure found in available narratives | 2026-11-28
creator:mayank_verma | HAS_LIKELY_BRAND_INTEGRATION | brand:gemini_google | Likely | Full demo, no disclosure found | 2026-11-28
creator:mayank_verma | HAS_LIKELY_BRAND_INTEGRATION | brand:gtaclipper | Likely | Full demo, no disclosure found | 2026-11-28
creator:mayank_verma | HAS_LIKELY_BRAND_INTEGRATION | brand:vidrush | Likely | Full demo, no disclosure found | 2026-11-28
creator:mayank_verma | HAS_VERIFIED_PAID_BRAND_DEAL | NONE_FOUND | Likely | No #ad / paid partnership / sponsored / use code in 50 narratives + web search | 2026-11-28
creator:mayank_verma | HAS_BRAND_SAFETY_FLAG | Caution - earnings claims | Likely | See Section 6 | 2026-11-28
creator:mayank_verma | HAS_BRAND_SAFETY_FLAG | Caution - clipping others content / copyright risk | Likely | See Section 6 | 2026-11-28
creator:mayank_verma | HAS_BRAND_SAFETY_FLAG | Caution - synthetic media / face recreation | Likely | See Section 6 | 2026-11-28
creator:mayank_verma | HAS_CREATOR_COLLAB | person:harish_ranveer | Verified | Coauthor 2026-09-28 | 2026-09-28
creator:mayank_verma | IDEAL_FOR_CATEGORY | AI Tools, Productivity, EdTech, Career | Suggestion_NOT_Fact | Pitch suggestion - demo format proves tech tutorial fit | 2026-11-28
creator:mayank_verma | COMPETES_WITH_BRAND | Claude vs ChatGPT vs Gemini - CAUTION | Likely | Demos all three; check exclusivity before pitching any one as exclusive | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_112_mayank_verma",
  "name": "Mayank Verma",
  "aliases": ["Favourite Engineer", "favourite.engineer"],
  "handles": {"instagram": "favourite.engineer", "youtube": "UNKNOWN", "twitter_x": "UNKNOWN", "tiktok": "UNKNOWN"},
  "team": "CAP",
  "roster_type": "Exclusive",
  "city": {"value": "Gurugram", "confidence": "Likely", "source": "roster"},
  "categories": ["AI / Tech", "AI Tools", "Career", "Money-Making / Side Hustle", "Productivity", "Coding"],
  "tags": ["AI", "Tech", "Claude", "ChatGPT", "Gemini", "AI Tools", "Productivity", "Career", "Side Hustle", "Coding"],
  "languages": ["Hindi", "English", "Hinglish"],
  "manager": "@opraah.in",
  "public_biz_email": "business.thefavourite@gmail.com",
  "public_website": "https://thefavourite.in/",
  "instagram": {"followers_roster_2026_11_16": 188083, "followers_2026_11_28": 190000, "following": 370, "posts": 110, "verified": true},
  "youtube": {"handle": "UNKNOWN", "subscribers": "UNKNOWN"},
  "dob": "UNKNOWN",
  "age": "UNKNOWN",
  "pronouns": "UNKNOWN",
  "last_30_instagram": {"A_verified_paid": 0, "B_likely_demo_no_disclosure": 24, "C_not_sponsored": 6, "total": 30},
  "full_50_instagram": {"A_verified_paid": 0, "B_likely_demo_no_disclosure": 41, "C_not_sponsored": 9, "total": 50},
  "verified_paid_brands": [],
  "likely_brands": ["Claude", "ChatGPT", "Gemini", "GTAClipper", "VidRush", "PDF Vault / Truestoo", "OpenShorts", "Higgsfield", "OpusClip"],
  "brand_safety": "Caution",
  "unknown_fields": ["exact_dob", "age", "pronouns", "height", "education", "hometown_verified", "youtube_handle", "youtube_subscribers", "rates", "audience_demographics", "deal_terms", "whether_B_posts_were_paid"]
}
```

## 4. LAST 30 COLLABORATIONS - Full Audit

### 4A. Definition - 3 layers
- Layer A - PAID BRAND COLLAB: Disclosure like #ad, paid partnership, sponsored, use code. Verified paid.
- Layer B - LIKELY BRAND INTEGRATION: Full product demo / instructional, hero product shown / interface walked through / use encouraged, but NO disclosure found in available data. Mark B-VERIFY, do NOT count as A.
- Layer C - NOT SPONSORED: Organic, general / multi-topic, case-study / news, platform tutorial, festive / generic-AI, or game-IP hustle topic with no single hero tool demo. Brand mention alone is NOT B - B requires a full demo.

### 4B. Layer A + B - Paid / Likely - History + Last 30
| Date | Platform | Brand | Title / Evidence | Type | Disclosure |
|---|---|---|---|---|---|
| NONE | Instagram / YouTube | NONE | No #ad / paid partnership / sponsored / use code found in 50 IG narratives + web search | A - NONE FOUND | None found |

**Note:** No Verified Paid deal found. The 24 B posts below are Likely demos, NOT proof of payment. Do not pitch as "he was paid by Claude / ChatGPT / Gemini" - payment is UNKNOWN.

### 4C. Layer A/B/C - Last 30 Instagram - DATE | URL | BRAND | TYPE
**Method:** Fetch 50 Instagram posts, sorted creation_time DESC, since 2024-01-01. First 30 = 2026-11-25 to 2026-10-09. Regex for paid partnership, #ad, sponsored, #collab, paid collab, use code / discount code = 0 hits in narratives + the 1 available caption.
**Result for first 30:** A = 0, B = 24, C = 6, Total = 30, Match = YES.
**Confidence:** Likely, not Verified, because full captions were empty in fetch for 49/50 posts; classification is on narratives + the 1 caption. Manual caption check + creator confirmation needed to confirm whether any B was paid.

- 2026-11-25 | https://www.instagram.com/reel/DgKC3uxTZuZ/ | Gemini | B - full demo, LinkedIn headshot prompt, no disclosure found
- 2026-11-24 | https://www.instagram.com/reel/DgHg_N1NgZ6/ | Gemini | B - full demo, LinkedIn headshot prompt, no disclosure found
- 2026-11-22 | https://www.instagram.com/reel/DgCOPuOT3Q2/ | OpenShorts + Claude Code | B - full demo, OpenShorts install + clipping, no disclosure found
- 2026-11-22 | https://www.instagram.com/reel/DgCMwJVtrAf/ | Claude - YouTube Agents | B - full demo, 11 agents, no disclosure found
- 2026-11-22 | https://www.instagram.com/reel/DgBwFCuNeVx/ | Claude - YouTube Agents | B - full demo, 11 agents, no disclosure found
- 2026-11-20 | https://www.instagram.com/reel/Df9tosDzzbi/ | GTAClipper + Claude + OpusClip | B - full demo, GTA 6 clipping, no disclosure found
- 2026-11-20 | https://www.instagram.com/reel/Df9rsSazDwF/ | ChatGPT | B - full demo, ChatGPT mentor prompt for clipping, no disclosure found
- 2026-11-19 | https://www.instagram.com/reel/Df6v0baTlw7/ | GTAClipper + Claude + OpusClip | B - full demo, GTA 6 clipping, no disclosure found
- 2026-11-19 | https://www.instagram.com/p/Df6M9zgE0oX/ | GTA 6 - game IP | C - general GTA 6 editing hustle carousel, no single hero tool demo
- 2026-11-19 | https://www.instagram.com/reel/Df6HM98TfL4/ | GTAClipper | B - full demo, GTAClipper homepage + campaigns, no disclosure found
- 2026-11-18 | https://www.instagram.com/reel/Df4umdwxxtU/ | GTA 6 - game IP | C - general GTA 6 clipping methods, no single hero tool demo
- 2026-11-16 | https://www.instagram.com/reel/DfyldFMTN74/ | Higgsfield + Claude | B - full demo, Claude + Higgsfield clipping, no disclosure found
- 2026-11-15 | https://www.instagram.com/reel/Dfv8VR0TDua/ | Claude Code | B - full demo, Claude Code mods / setup, no disclosure found
- 2026-11-12 | https://www.instagram.com/reel/DfphDP8Tx-j/ | PDF Vault / Truestoo | B - full demo / case-study, PDF Vault metrics + products, no disclosure found
- 2026-11-09 | https://www.instagram.com/reel/DfhvBsjT6RO/ | VidRush | B - full demo, VidRush auto-editing, no disclosure found
- 2026-11-08 | https://www.instagram.com/p/Dfd1s_Ok4_b/ | Generic AI | C - Diwali rangoli AI workflow carousel, no hero brand
- 2026-11-06 | https://www.instagram.com/reel/DfZaPTQzhpB/ | ChatGPT | B - full demo, ChatGPT haircut / hairstyle workflow, no disclosure found
- 2026-11-03 | https://www.instagram.com/reel/DfRzX34TaVO/ | GitHub | C - GitHub profile tutorial, platform tutorial, not a commercial hero-product pitch
- 2026-10-31 | https://www.instagram.com/reel/DfJ8qwuTFyb/ | ChatGPT | B - full demo, ChatGPT professional DP prompt, no disclosure found
- 2026-10-28 | https://www.instagram.com/reel/DfCfb0Uz_77/ | Claude | B - full demo, Claude resume / ATS workflow, no disclosure found
- 2026-10-26 | https://www.instagram.com/reel/De9cIGWzFWh/ | n8n + ElevenLabs + HeyGen | B - full demo, automation stack, no disclosure found
- 2026-10-24 | https://www.instagram.com/reel/De3VdpPz54J/ | ChatGPT | B - full demo, ChatGPT cafe website workflow, no disclosure found
- 2026-10-23 | https://www.instagram.com/reel/De1XXwfTGbw/ | ChatGPT | B - full demo, ChatGPT photo-recreate workflow, no disclosure found
- 2026-10-20 | https://www.instagram.com/reel/Detegu3z1A2/ | ChatGPT | B - full demo, ChatGPT LinkedIn headshot prompt, no disclosure found
- 2026-10-19 | https://www.instagram.com/reel/DerSUl0TYL7/ | ChatGPT | B - full demo, ChatGPT Dussehra carousel workflow, no disclosure found
- 2026-10-15 | https://www.instagram.com/reel/DefO03Rz9bH/ | Nutria | C - Nutria revenue case-study, caption present, not a demo of using Nutria; CTA is comment "App" for tools to build apps
- 2026-10-14 | https://www.instagram.com/reel/DeeEUHSTVff/ | Nutria | C - Nutria revenue case-study, tracker / App Store screens, not a demo of using Nutria
- 2026-10-12 | https://www.instagram.com/reel/DeY15uNzpSj/ | Claude - Instagram Agent | B - full demo, Claude Instagram Agent skills, no disclosure found
- 2026-10-10 | https://www.instagram.com/reel/DeUZAw2TMyn/ | Claude - YouTube Agent | B - full demo, Claude YouTube Agent skills, no disclosure found
- 2026-10-09 | https://www.instagram.com/reel/DeRlHgozdjZ/ | Claude - YouTube Agent | B - full demo, Claude YouTube Agent skills, no disclosure found

**Extra rows 31-50, also checked, for completeness:**
- 2026-10-03 to 2026-08-30 - 20 more posts: B = 17, C = 3, A = 0. C rows: 2026-09-28 AI-film generic + coauthor Harry Ranveer, 2026-09-10 retro Bollywood photo dump, 2026-08-31 paid-vs-free AI tools comparison carousel. All other 31-50 rows are B hero demos (Claude, ChatGPT, Gemini, NotebookLM, Canva, Emergent, faceless.video, Claude + n8n agent carousel).
- Full 50: A = 0, B = 41, C = 9, Total = 50, Match = YES. Own-authored / coauthored = 50 in fetch; coauthors present on 3 rows (see Section 2.5).

### 4D. Layer A - YouTube - PARTIAL
**Method:** Web search for favourite.engineer + YouTube + #ad / sponsored; opened one YouTube video description.
**Result:** 0 verified paid found. One video found: "I Tested 5 Viral Instagram Money Making Methods (Do They Work?)" - description links https://thefavourite.in + /favourite.engineer, hashtags #MakeMoneyOnline etc., NO #ad / sponsored / use code in the description shown. Channel handle, subscribers, and full Last 30 YouTube descriptions NOT verified - mark PARTIAL. Do not count YouTube as 0 paid with full confidence.
**Historical Paid outside Last 30 IG:** NONE FOUND - no Historical Paid deal verified in any window searched.

### 4E. Brand History Summary for Pitching
- Past PAID: NONE VERIFIED. Do not claim any paid deal.
- Likely: Claude, ChatGPT, Gemini are the most-demoed tools - if any B was paid, it would prove AI-tool fit; if organic, it still proves he can demo tech naturally, but also creates competitor-conflict risk if you pitch one AI brand as exclusive.
- Platform / funnel: thefavourite.in is linked in bio + YouTube - likely a tools / resources funnel, terms UNKNOWN.
- Competitor conflict: Do NOT pitch Claude / ChatGPT / Gemini / any AI tool as exclusive without checking whether a B post was paid + exclusive. Same for GTAClipper / VidRush / other hero tools.

## 5. Content DNA - For Chatbot Retrieval

- Instagram: AI-tool demo / tutorial Reels dominant, plus carousel listicles / workflows. Signature: "Power of [Tool]", "Comment [KEYWORD] for prompt / guide", split-screen face + screen recording, Hindi/English mix, "Jai Mata Di" sign-off in some narratives.
- Formats: Reels, Carousels (7-slide workflows, free-vs-paid comparisons), comment-keyword lead capture ("Comment AI / PROMPT / GUIDE / DP / App").
- Topics in fetch: AI headshots / DPs, resume / ATS, job search, YouTube / Instagram automation, AI agents / skills, clipping / GTA 6 clipping, website building, photo recreation, festive AI (Diwali rangoli, Dussehra carousel), hackathon / vibe-coding, astrology via Claude, faceless video.
- Posting: Fetch 50 posts from 2026-08-30 to 2026-11-25, dense Oct-Nov 2026. Top engagement in fetch (narrative counts, not Verified totals): 2026-09-02 Gemini NotebookLM reel 36,000 likes / 100,000 comments in narrative, 2026-09-08 NotebookLM reel 8,300 likes / 23,000 comments, 2026-11-15 Claude Code reel 180 comments, 2026-11-09 VidRush reel 10,000 comments - treat comment/like numbers as fetch-narrative values, not independently Verified totals.
- Audience: Hindi + Hinglish tech / student / early-career audience seeking AI tools, jobs, side income. Comment summaries in content_search show tool-request / tutorial-request behaviour and tool-comparison debate.
- Follower discrepancy: Roster 188,083 (2026-11-16) vs Profile 190,000 (2026-11-28) vs Content-search author line 210,000 - use Profile 190,000 as primary; 210,000 is UNVERIFIED / conflicting, do not use as Verified.

## 6. Brand Safety - Structured

```yaml
brand_safety: Caution
flags:
  - id: flag_001
    date: multiple_2026-09_to_2026-11
    issue: Earnings / income claims - e.g. "Earn 50K Extra Monthly", "AI Blueprint to 10 Crore", "GTA 6 will create millionaires", "earn lakhs from GTA 6 without playing", "$40,000 revenue in one month" case-study
    impact: HIGH for finance / jobs / education brands - claims need substantiation review; do not repeat claims as facts
  - id: flag_002
    date: multiple_2026-09_to_2026-11
    issue: Clipping / repurposing others' content - tutorials to clip MrBeast / GTA 6 / streamer videos and monetise via clipping networks
    impact: Copyright + platform-policy review for any brand; check permission / rights workflow before pitch
  - id: flag_003
    date: multiple_2026-10_to_2026-11
    issue: Synthetic media - recreate any photo with your face, AI headshots / DPs, AI-generated Dussehra / Diwali visuals, faceless AI video
    impact: Review for brands with likeness / deepfake / disclosure policies; require AI disclosure
  - id: flag_004
    date: 2026-10-03
    issue: Astrology via AI - Claude asked to generate birth chart / 5-year career + love forecast from birth details
    impact: Encourages sharing birth details with AI; sensitive for privacy / astrology claims - review
  - id: flag_005
    date: 2026-08-30_to_2026-11-25
    issue: Undisclosed product demos - 24/30 Last 30 and 41/50 full fetch are B Likely demos with no disclosure found in available data
    impact: Disclosure / ASCI / FTC-style review needed before any paid deal; confirm in writing whether B posts were paid
  - id: flag_006
    date: 2026-11-19_to_2026-11-20
    issue: GTA 6 clipping hype tied to unreleased / launch window - earnings tied to a game launch
    impact: Game-IP / launch-timing review; do not promise launch earnings
controversies_found: NONE in news / web search
apologies_found: NONE
sexual_violence_hate_found: NONE in sampled narratives
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Exact DOB / Age | UNKNOWN | Web search Mayank Verma favourite.engineer + bio + content | No DOB / age publicly stated. Do not infer from appearance. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated. Do not assume. |
| Height | UNKNOWN | Web search + bio + content | No height stated. |
| Education / College | UNKNOWN | Web search + bio + content | No education stated by this creator. Other Mayank Verma resumes / profiles REJECTED - no link to @favourite.engineer. |
| Hometown verified | UNKNOWN | Bio + content + roster | Roster gives Gurugram as roster location, not hometown. No hometown stated. |
| Rates / Availability | UNKNOWN | Bio + descriptions | Only public biz email + thefavourite.in found. No rate card published. |
| Audience demographics | UNKNOWN | Profile + fetch + content_search | Follower counts only, no age/gender/city split. Comment read gives language / intent only. |
| TikTok / X / Snapchat | UNKNOWN | Web search + profile | No verified handles found. |
| YouTube handle / subs / videos | UNKNOWN | Web search "favourite.engineer YouTube", "Mayank Verma favourite.engineer YouTube", YouTube description open | One video links IG, but channel handle / subs not shown in sources searched. Do not invent @handle. |
| YouTube Last 30 paid audit | PARTIAL | 1 video description + web search #ad | Full 30 YouTube descriptions not scraped. |
| Instagram full captions | PARTIAL | Fetch + content_search | Captions empty in fetch for 49/50; only 2026-10-15 Nutria caption present. Narratives used as proxy. Manual caption check needed for B-VERIFY. |
| Deal terms / whether B was paid | UNKNOWN | Narratives + web search #ad / sponsored | No disclosure found, but absence in narrative != proof of no payment. Needs creator confirmation. |
| thefavourite.in terms / funnel | UNKNOWN | Profile + YouTube description | Link only, no terms / pricing / ownership verified. |
| @favourite.ai relationship | UNKNOWN - Likely associated | Fetch coauthors / tags | Tagged / coauthor on 2 carousels, but personal vs brand account not stated. |
| Other Mayank Verma candidates | REJECTED | Web search | @an.idiotic_soul "Mayank Verma | Tech | AI | Career" (different handle, corporate creator list), @mayankverma109, @iimayank_, @errmayank, TV artist @mayankvermaofficial_, Nike / Fiverr / Behance Mayank Vermas, mayankverma.dev Senior UI Engineer resume, aspireias Mayank Verma Frontend Developer Gurugram (phone/email in that result NOT used - no link to @favourite.engineer, do not merge). All REJECTED as different / unlinked persons. |

**Rule for all future creators:** If a fact is UNKNOWN, we MUST list what search was done and what false candidate was rejected. UNKNOWN without search log is not allowed.

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Mayank worked with any brand before? A: No VERIFIED PAID brand deal found in Last 30 Instagram + YouTube sample checked 2026-11-28. 24/30 Instagram posts are Likely demos (Claude, ChatGPT, Gemini, GTAClipper, VidRush, etc.) with no disclosure found - payment UNKNOWN, needs creator confirmation.
- Q: Who is he? A: Mayank Verma, @favourite.engineer, Exclusive, Team CAP, roster city Gurugram (Likely), managed by @opraah.in, bio "Simplifying AI & Tech".
- Q: What is his best content for an AI brand? A: AI-tool demo Reels - Claude / ChatGPT / Gemini workflows, resume / job, headshot / DP, automation agents - format proves tutorial fit, but check exclusivity + disclosure before pitch.
- Q: Is he safe for a family / finance brand? A: Caution - review earnings claims, clipping/copyright tutorials, synthetic-media demos, and undisclosed demos before pitch.
- Q: Where is he based? A: Gurugram - Likely, from roster only; no city in public bio.
- Q: How to contact? A: Public biz email in bio, plus managed by @opraah.in, plus website thefavourite.in. Internal roster contact is internal only.
- Q: What is his YouTube? A: UNKNOWN handle / subs - one YouTube video links his IG, but channel not verified. Do not invent a handle.
- Q: What is his follower count? A: Roster 188,083 on 2026-11-16, profile 190,000 on 2026-11-28. Content-search line showing 210,000 is conflicting / unverified.

## 9. Audit + Counts

- Instagram fetch: Fetched = 50, Own/coauthored in fetch = 50, A = 0, B = 41, C = 9, Total = 50, Match = YES.
- First 30 IG: A = 0, B = 24, C = 6, Total = 30, Match = YES.
- YouTube paid sample: Checked = 1 video description + web search #ad / sponsored, Paid = 0 verified, Confidence = Partial.
- Historical Paid outside Last 30: A = 0 verified in any window searched.
- Creator collabs distinct in Instagram fetch: 1 verified coauthor (Harish Ranveer, 2026-09-28) + 1 associated account (@favourite.ai, 2 carousels).
- Organic / case-study distinct: Nutria x2 (C), GTA 6 game-IP x2 (C), generic AI x1 (C), GitHub x1 (C).
- COUNT_MISMATCH_FLAG: NONE for IG counts. FLAG for follower count conflict (188,083 vs 190,000 vs 210,000) + YouTube Last 30 PARTIAL + Instagram captions PARTIAL.
- Changed counts: First run for this creator, no re-run. If second run differs, log both, do not overwrite.
- Missing / UNKNOWN list: See Section 7.
- MISSING_URL_TO_VERIFY: Full Instagram captions for all 30, creator confirmation whether any B was paid, YouTube channel handle + Last 30 descriptions, city confirmation.

## 10. Sources

- Roster baseline 16 Nov 2026 - as provided in assignment: Exclusive, Team CAP, Gurugram, IG @favourite.engineer, IG followers 188,083, YT blank.
- Instagram profile fetched 28 Nov 2026 - 190K followers, 370 following, 110 posts, verified, bio, public email, manager @opraah.in, website thefavourite.in, country India.
- Instagram fetch 50 posts - since 2024-01-01, sorted creation_time DESC, 2026-08-30 to 2026-11-25.
- Content search - @favourite.engineer posts, AI-tools carousel 2026-07-07, AI-tools ranking reel 2026-08-07, plus other Mayank Verma candidates rejected.
- Web search - 2-4+ searches: "Mayank Verma favourite.engineer Instagram", "\"favourite.engineer\" Instagram Mayank Verma", "\"favourite.engineer\" #ad sponsored", "favourite.engineer YouTube", "\"favourite engineer\" YouTube #ad sponsored" - 0 verified paid results, 1 YouTube video linking IG.
- Web search - other Mayank Verma profiles rejected as different / unlinked persons (see Section 7).
- YouTube video description opened 2026-11-28 - "I Tested 5 Viral Instagram Money Making Methods", links thefavourite.in + /favourite.engineer, no #ad shown.

---
# END OF FILE - This file is the single source of truth for Creator 112 for chatbot ingestion.
# Next creator: Do NOT copy this file. Create new file with same structure.
