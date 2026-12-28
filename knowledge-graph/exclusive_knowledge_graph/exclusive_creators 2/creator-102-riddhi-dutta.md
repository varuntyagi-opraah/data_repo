---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 102
# File format: Markdown + YAML frontmatter + Triples + JSON. Designed for RAG / chatbot ingestion.
# Rule: UNKNOWN = searched, not found, or found candidate REJECTED as different person. Never invented.
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_102_riddhi_dutta
id: creator_102_riddhi_dutta
type: creator
name: Riddhi Dutta
stage_names: ["Riddhi Dutta", "rite2riddhi", "code.blooded.voyager"]
handles:
  instagram: "@code.blooded.voyager"
  youtube: "@rite2riddhi"
  twitter_x: UNKNOWN
  tiktok: UNKNOWN
  snapchat: UNKNOWN
  linkedin: UNKNOWN_HANDLE
  medium: UNKNOWN_HANDLE
roster:
  type: Exclusive
  team: CAP
  location_roster: Bangalore
  instagram_followers_roster_2026_11_16: 66954
  youtube_subscribers_roster_2026_11_16: 105000
  management: UNKNOWN
  dedup_status: UNKNOWN_NOT_CHECKED_IN_THIS_FILE
  dedup_checked: 2026-11-28
current_metrics_checked_2026_11_28:
  instagram_followers: 67000
  instagram_following: 750
  instagram_posts: 460
  instagram_verified: true
  instagram_bio: "Software Engineer @google, ex- @amazon | 25+ Countries and Counting! | 100K+ on YouTube! 140k+ on Linkedin"
  instagram_website: "https://youtube.com/@rite2riddhi"
  youtube_subscribers_roster: 105000
  youtube_subscribers_tracker: 105000
  youtube_total_views_tracker: 3000000
  youtube_first_upload_tracker: "2012-07-16"
confidence_policy: "Verified = roster or own post/profile or own bio. Likely = bio + content + roster/trackers agree, or own-content description via secondary mirror. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 102 - Riddhi Dutta / @code.blooded.voyager / @rite2riddhi - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_102_riddhi_dutta | Verified | Roster prompt | 2026-11-16 |
| real_name | Riddhi Dutta | Verified | Roster + Instagram profile + YouTube | 2026-11-28 |
| stage_name | rite2riddhi / code.blooded.voyager | Verified | Instagram profile + YouTube handle | 2026-11-28 |
| instagram_handle | @code.blooded.voyager | Verified | Instagram profile fetch | 2026-11-28 |
| youtube_handle | @rite2riddhi | Verified | Instagram bio website + YouTube / trackers | 2026-11-28 |
| twitter_x_handle | UNKNOWN | Unknown | No verified X handle found | 2026-11-28 |
| tiktok_handle | UNKNOWN | Unknown | No verified TikTok found | 2026-11-28 |
| type | Exclusive | Verified | Roster | 2026-11-16 |
| team | CAP | Verified | Roster | 2026-11-16 |
| current_city | Bangalore / Bengaluru | Verified | Roster Bangalore + Google BLR / Bangalore content + Socialveins Bengaluru | 2026-11-28 |
| hometown | UNKNOWN | Unknown | Kolkata is education / origin signal, not a stated hometown | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | Not publicly stated | 2026-11-28 |
| age | UNKNOWN | Unknown | Not publicly stated; do not infer from 2019 graduation | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator in bio / profile | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| education | UEM Kolkata, Computer Science, graduated 2019 | Likely | Own YouTube story description via ViewTube mirror + podcast descriptions | 2026-11-28 |
| class_12_marks | About 60% in Class 12, failed JEE twice | Likely | Own YouTube story description via ViewTube mirror | 2026-11-28 |
| employment_current | Software Engineer at Google | Verified | Instagram bio | 2026-11-28 |
| employment_previous | Amazon, Salesforce | Likely | Own YouTube story description + bio ex-Amazon | 2026-11-28 |
| employment_previous_detail | Amazon SDE-1 joined 2020, left Oct 2022; also Arcesium mentioned in podcast descriptions | Likely | Own video description via mirror + podcast descriptions | 2026-11-28 |
| competitive_coding | 5-star CodeChef competitive coder | Likely | Podcast descriptions | 2026-11-28 |
| languages | English + Hindi / Hinglish | Verified | Content narratives: English + Hindi-English explainers | 2026-11-28 |
| primary_category | Technology / Tech Education | Verified | Roster Team CAP + Socialveins Technology + content | 2026-11-28 |
| secondary_categories | Education, Career, Travel, Lifestyle | Verified | Socialveins Lifestyle/Technology/Education + content | 2026-11-28 |
| manager | UNKNOWN | Unknown | No manager in Instagram bio | 2026-11-28 |
| public_biz_email | UNKNOWN | Unknown | No biz email in Instagram bio | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| travel_claim | 25+ countries and counting | Verified | Instagram bio | 2026-11-28 |
| linkedin_claim | 140k+ on LinkedIn | Verified | Instagram bio claim, handle not verified in this file | 2026-11-28 |
| brand_safety | Caution | Likely | See Section 6 | 2026-11-28 |

## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:riddhi_dutta
type: Creator
name: Riddhi Dutta
aliases: [rite2riddhi, code.blooded.voyager]
handles:
  instagram: code.blooded.voyager
  youtube: rite2riddhi
team: CAP
roster_type: Exclusive
city: Bangalore
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: code.blooded.voyager
  followers_2026_11_16: 66954
  followers_2026_11_28: 67000
  following: 750
  posts: 460
  verified: true
- entity_id: platform:youtube
  type: Platform
  handle: rite2riddhi
  subscribers_2026_11_16: 105000
  subscribers_tracker: 105000
  total_views_tracker: 3000000
  first_upload_tracker: 2012-07-16
```

### 2.3 Employer Entities - NOT Paid Brand Deals
```yaml
- entity_id: org:google
  type: Employer
  relationship_to_creator: CURRENT_EMPLOYER
  evidence: Instagram bio Software Engineer @google
  paid_brand_deal: false
- entity_id: org:amazon
  type: FormerEmployer
  relationship_to_creator: FORMER_EMPLOYER
  evidence: Instagram bio ex- @amazon
  paid_brand_deal: false
- entity_id: org:salesforce
  type: FormerEmployer
  relationship_to_creator: FORMER_EMPLOYER_REPORTED
  evidence: Own story description
  confidence: Likely
  paid_brand_deal: false
```

### 2.4 Education Entity
```yaml
entity_id: org:uem_kolkata
type: University
name: University of Engineering and Management, Kolkata
field: Computer Science
graduation: 2019
confidence: Likely
evidence: Own YouTube story description + podcast descriptions
```

### 2.5 Brand Entities - LIKELY (B), NOT Verified Paid
```yaml
- entity_id: brand:notebooklm
  type: Brand
  product: NotebookLM
  collab_type: LIKELY_INTEGRATION_VERIFY
  evidence: Full 4-step demo in 2026-07-25 reel, no #ad found in fetch
  platform: Instagram
  date: 2026-07-25
  confidence: Likely, not Verified paid
- entity_id: brand:claude_anthropic
  type: Brand
  product: Claude
  collab_type: LIKELY_INTEGRATION_VERIFY
  evidence: Full demo alongside NotebookLM in 2026-07-25 reel, no #ad found
  platform: Instagram
  date: 2026-07-25
  confidence: Likely, not Verified paid
- entity_id: brand:university_of_aberdeen_mumbai
  type: Brand
  product: University of Aberdeen Mumbai campus + Aberdeen Pioneer Scholarship
  collab_type: LIKELY_PROMOTION_VERIFY
  evidence: Coauthored reel with University of Aberdeen - Mumbai, scholarship CTA, link-in-bio / comment Mumbai, no #ad found in fetch
  platform: Instagram
  date: 2026-05-26
  confidence: Likely, not Verified paid
```

### 2.6 Organic / News Mention Entities - NOT Paid
```yaml
- entity_id: brand:anthropic
  type: Company
  mention_type: NEWS_EXPLAINER_NOT_PAID
  posts: 2026-11-24, 2026-11-23, 2026-09-14
  paid: false
- entity_id: brand:microsoft
  type: Company
  mention_type: PODCAST_GUEST_EMPLOYER_NOT_PAID
  posts: 2026-09-16, 2026-08-21, 2026-08-17
  paid: false
- entity_id: brand:paypal
  type: Company
  mention_type: PODCAST_GUEST_EMPLOYER_NOT_PAID
  posts: 2026-09-03, 2026-08-28
  paid: false
- entity_id: brand:ibm
  type: Company
  mention_type: PODCAST_GUEST_HISTORY_NOT_PAID
  post: 2026-08-28
  paid: false
- entity_id: brand:claude_anthropic_organic
  type: Brand
  mention_type: JOKE_MENTION_NOT_FULL_DEMO
  post: 2026-06-05 Claude tokens Friday joke
  paid: false
- entity_id: brand:manyavar
  type: Brand
  mention_type: REVERSE_PITCH_NOT_PAID
  post: 2026-03-22 wedding attire post challenging Manyavar to sponsor
  paid: false
```

### 2.7 City Entity
```yaml
entity_id: place:bangalore_bengaluru
type: City
name: Bangalore / Bengaluru
confidence: Verified
evidence: [roster Bangalore, Google BLR content, Bangalore second-home tribute 2026-10-04, Socialveins Bengaluru]
exact_address: UNKNOWN_NEVER_COLLECT
```

## 3. Triples - Knowledge Graph

```text
creator:riddhi_dutta | HAS_NAME | Riddhi Dutta | Verified | Roster + Instagram profile | 2026-11-28
creator:riddhi_dutta | HAS_INSTAGRAM | @code.blooded.voyager | Verified | Instagram profile | 2026-11-28
creator:riddhi_dutta | HAS_YOUTUBE | @rite2riddhi | Verified | Instagram bio website + trackers | 2026-11-28
creator:riddhi_dutta | BELONGS_TO_TEAM | CAP | Verified | Roster | 2026-11-16
creator:riddhi_dutta | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:riddhi_dutta | IS_BASED_IN_CITY | Bangalore | Verified | Roster + content | 2026-11-28
creator:riddhi_dutta | WORKS_AT | org:google | Verified | Instagram bio | 2026-11-28
creator:riddhi_dutta | FORMERLY_WORKED_AT | org:amazon | Verified | Instagram bio ex-Amazon | 2026-11-28
creator:riddhi_dutta | STUDIED_AT | org:uem_kolkata | Likely | Own story description | 2026-11-28
creator:riddhi_dutta | CREATES_CATEGORY | Technology | Verified | Content + Socialveins | 2026-11-28
creator:riddhi_dutta | CREATES_CATEGORY | Education | Verified | Content + Socialveins | 2026-11-28
creator:riddhi_dutta | CREATES_CATEGORY | Career | Verified | Content | 2026-11-28
creator:riddhi_dutta | CREATES_CATEGORY | Travel | Verified | Content + bio 25+ countries | 2026-11-28
creator:riddhi_dutta | CREATES_CATEGORY | Lifestyle | Verified | Content + Socialveins | 2026-11-28
creator:riddhi_dutta | CREATES_FORMAT | Instagram Reels | Verified | Fetch 45 feed posts | 2026-11-28
creator:riddhi_dutta | CREATES_FORMAT | YouTube Tech Education | Verified | Trackers + bio 100K+ | 2026-11-28
creator:riddhi_dutta | CREATES_FORMAT | Career Podcast Interview Clips | Verified | Fetch podcast clips Aug-Sep 2026 | 2026-11-28
creator:riddhi_dutta | HAS_LIKELY_BRAND_INTEGRATION | brand:notebooklm | Likely | Full demo 2026-07-25, no #ad | 2026-07-25
creator:riddhi_dutta | HAS_LIKELY_BRAND_INTEGRATION | brand:claude_anthropic | Likely | Full demo 2026-07-25, no #ad | 2026-07-25
creator:riddhi_dutta | HAS_LIKELY_BRAND_PROMOTION | brand:university_of_aberdeen_mumbai | Likely | Coauthored promo 2026-05-26, no #ad | 2026-05-26
creator:riddhi_dutta | HAS_ORGANIC_MENTION | brand:anthropic | Verified | News explainers, NOT paid | 2026-11-28
creator:riddhi_dutta | HAS_ORGANIC_MENTION | brand:microsoft | Verified | Podcast guests, NOT paid | 2026-11-28
creator:riddhi_dutta | HAS_ORGANIC_MENTION | brand:paypal | Verified | Podcast guests, NOT paid | 2026-11-28
creator:riddhi_dutta | HAS_BRAND_SAFETY_FLAG | Caution - finance-adjacent IPO/ESOP explainers | Likely | Anthropic reels Nov 2026 | 2026-11-28
creator:riddhi_dutta | HAS_BRAND_SAFETY_FLAG | Caution - employer competitor sensitivity | Likely | Google employee + Microsoft/Claude/NotebookLM content | 2026-11-28
creator:riddhi_dutta | IDEAL_FOR_CATEGORY | Tech, EdTech, AI Tools, Career, Interview Prep | Suggestion_NOT_Fact | Pitch suggestion - content fit | 2026-11-28
creator:riddhi_dutta | IDEAL_FOR_CATEGORY | Travel, Lifestyle | Suggestion_NOT_Fact | Pitch suggestion - 25+ countries + travel reels | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_102_riddhi_dutta",
  "name": "Riddhi Dutta",
  "handles": {"instagram": "code.blooded.voyager", "youtube": "rite2riddhi", "twitter_x": "UNKNOWN", "tiktok": "UNKNOWN"},
  "team": "CAP",
  "roster_type": "Exclusive",
  "city": {"value": "Bangalore", "confidence": "Verified"},
  "categories": ["Technology", "Education", "Career", "Travel", "Lifestyle"],
  "tags": ["Software Engineering", "Java", "DSA", "Interview Prep", "Career Guidance", "Big Tech", "Google", "Amazon", "AI", "Travel", "Bangalore", "Hinglish", "Podcast Interviews"],
  "manager": "UNKNOWN",
  "public_biz_email": "UNKNOWN",
  "employment": {"current": "Software Engineer at Google", "previous": ["Amazon", "Salesforce"]},
  "education": {"institution": "UEM Kolkata", "field": "Computer Science", "graduation": "2019", "confidence": "Likely"},
  "metrics": {"instagram_followers_roster_2026_11_16": 66954, "instagram_followers_2026_11_28": 67000, "instagram_posts": 460, "youtube_subscribers_roster_2026_11_16": 105000},
  "paid": {"instagram_last30_A_verified": 0, "instagram_last30_B_likely": 2, "instagram_last30_C_not_sponsored": 28, "youtube_verified_paid_found": 0, "youtube_audit": "PARTIAL"},
  "likely_brands": ["NotebookLM", "Claude", "University of Aberdeen Mumbai"],
  "brand_safety": "Caution",
  "dob": "UNKNOWN",
  "age": "UNKNOWN",
  "pronouns": "UNKNOWN"
}
```

## 4. Paid / Brand Audit

### 4A. Layer A - Verified Paid - All Platforms
| Date | Platform | Brand | Evidence | Type |
|---|---|---|---|---|
| NONE FOUND | Instagram Last 30 + YouTube search | NONE | No #ad / paid partnership / sponsored / use code found in fetch + web search | A = 0 |

**Important:** A = 0 does NOT mean the creator has never been paid. It means no Verified Paid disclosure was found in the checked sample. B items below must be verified with the creator / brand before pitching as paid proof.

### 4B. Layer B - Likely - History + Last 30
| Date | Platform | Brand | Title / Evidence | Type | Disclosure |
|---|---|---|---|---|---|
| 2026-07-25 | Instagram | NotebookLM + Claude | 4-step AI reading system, full demo: upload to NotebookLM or Claude, summary, focus-read, clarify, quiz | B - LIKELY INTEGRATION, VERIFY | NONE FOUND in fetch |
| 2026-05-26 | Instagram | University of Aberdeen - Mumbai | Coauthored reel, Aberdeen Pioneer Scholarship, CTA link-in-bio / comment Mumbai | B - LIKELY PROMOTION, VERIFY | NONE FOUND in fetch, coauthor = university account |

### 4C. Layer A/B/C - Last 30 Instagram - DATE | URL | BRAND | TYPE
**Method:** fetch_posts, authors @code.blooded.voyager, platform INSTAGRAM, limit 50, since 2024-01-01. Fetched 50 rows = 45 feed posts + 5 highlights. First 30 = first 30 FEED posts (reel/post/carousel, highlights excluded), 2026-11-26 to 2026-05-26. Regex / narrative check for #ad, paid partnership, sponsored, use code, discount code, affiliate, collab.
**Result for first 30 feed:** A = 0, B = 2, C = 28, Total = 30, Match = YES.
**Confidence:** Likely, not Verified, because full captions were largely empty in fetch; classification used narratives + core_insight + coauthor data. Manual caption check still needed for B-verify.

- 2026-11-26 | https://www.instagram.com/reel/DgNXC6_SgUY/ | NONE FOUND | C
- 2026-11-24 | https://www.instagram.com/reel/DgIQ2hrSj5z/ | Anthropic | C - IPO/ESOP news explainer, NOT paid
- 2026-11-23 | https://www.instagram.com/reel/DgFKcFpsQ5g/ | Anthropic | C - IPO/ESOP news explainer, NOT paid
- 2026-11-21 | https://www.instagram.com/reel/Df_99pXIyXK/ | NONE FOUND | C - Varkala travel
- 2026-11-14 | https://www.instagram.com/reel/DfuR9Z_oIQZ/ | NONE FOUND | C - Jaipur travel
- 2026-11-08 | https://www.instagram.com/p/DfemayTHze7/ | NONE FOUND | C - City Palace Jaipur carousel
- 2026-11-06 | https://www.instagram.com/reel/DfZHcqnM7vK/ | Google | C - employer Diwali office, NOT paid deal
- 2026-11-01 | https://www.instagram.com/p/DfMQhDGDBsL/ | NONE FOUND | C - Amer Fort Jaipur carousel
- 2026-10-31 | https://www.instagram.com/reel/DfJiXOHok6a/ | NONE FOUND | C - Jaipur diaries
- 2026-10-05 | https://www.instagram.com/reel/DeHk8VUSOEd/ | NONE FOUND | C - workplace FOBI joke; see safety flag for audio profanity
- 2026-10-04 | https://www.instagram.com/reel/DeEREDxyP_v/ | NONE FOUND | C - Bangalore tribute
- 2026-10-01 | https://www.instagram.com/reel/Dd8-3GApjhY/ | Google | C - employer Ananta office tour, NOT paid deal
- 2026-09-27 | https://www.instagram.com/reel/DdzKUoLymLw/ | NONE FOUND | C - Bengaluru lifestyle montage
- 2026-09-26 | https://www.instagram.com/reel/DdvivOUSt_G/ | NONE FOUND | C - Sri Lanka travel essay
- 2026-09-25 | https://www.instagram.com/reel/DduAKr_y1-S/ | NONE FOUND | C - AI writes code, generic
- 2026-09-19 | https://www.instagram.com/reel/DddYykaSV2i/ | NONE FOUND | C - Sri Lanka boys trip
- 2026-09-18 | https://www.instagram.com/reel/DdbDmfoyRoI/ | Google | C - employer Masala Kitchen lunch, NOT paid deal
- 2026-09-17 | https://www.instagram.com/reel/DdY8a7ZSig5/ | Google | C - employer CloudScope event, NOT paid deal
- 2026-09-16 | https://www.instagram.com/reel/DdWheX-yqUC/ | Microsoft | C - podcast guest employer, interview NOT demo/paid
- 2026-09-14 | https://www.instagram.com/reel/DdQfyltyU-O/ | Anthropic | C - Amodei AI-slowdown news, NOT paid
- 2026-09-03 | https://www.instagram.com/reel/Dc0-894ShAm/ | PayPal | C - podcast guest employer, interview NOT demo/paid
- 2026-08-28 | https://www.instagram.com/reel/DclcNwyyW6g/ | IBM / PayPal | C - podcast career history, NOT paid
- 2026-08-21 | https://www.instagram.com/reel/DcTl7-yyoY0/ | Microsoft | C - podcast guest employer, interview NOT demo/paid
- 2026-08-17 | https://www.instagram.com/reel/DcIzxB_ytz8/ | Microsoft | C - podcast AI-jobs interview, NOT paid
- 2026-08-14 | https://www.instagram.com/reel/DcA2nLqS3Az/ | Google | C - employer Independence Day, NOT paid deal
- 2026-07-26 | https://www.instagram.com/p/DbP8k-nEt1F/ | NONE FOUND | C - formal-wear carousel
- 2026-07-25 | https://www.instagram.com/reel/DbNXIjMSwba/ | NotebookLM + Claude | B - LIKELY INTEGRATION, full demo, no #ad found
- 2026-06-05 | https://www.instagram.com/reel/DZNd_6qSplG/ | Claude | C - joke mention of Claude tokens, NOT full demo, NOT paid
- 2026-05-29 | https://www.instagram.com/p/DY7W6gzEgp0/ | NONE FOUND | C - golden-hour portrait carousel
- 2026-05-26 | https://www.instagram.com/reel/DYze-gRSODZ/ | University of Aberdeen - Mumbai | B - LIKELY PROMOTION, coauthored, scholarship CTA, no #ad found

**Extra rows 31-50, also checked:**
- Feed rows 31-45 (2026-05-23 to 2026-02-28): all C. Includes 2026-03-22 Manyavar reverse-pitch post (C, NOT paid - creator asked Manyavar to sponsor, no deal evidence), Google office tour, wedding / Haldi / Hungary travel carousels.
- Highlights rows (5 in fetch): all C, no brand demo found.
- Full 50 fetched: A = 0, B = 2, C = 48, Total = 50, Match = YES.

### 4D. Layer A - YouTube Last 30 - PARTIAL
**Method:** Web search for rite2riddhi + #ad / sponsored / use code, plus ThoughtLeaders / ChannelsLike tracker pages.
**Result:** 0 verified paid found. Search for #ad returned generic / other-creator results, no rite2riddhi deal. Full YouTube Last 30 descriptions not scraped - mark PARTIAL.
**YouTube context:** 105K subs (roster + tracker), ~3M total views per tracker, first upload 2012-07-16 per tracker. Silver Play Button post on Instagram 2025-07-02 documented 100K subs, plaque presented to Riddhi Dutta, letter signed by CEO Neal Mohan. Content: Java, DSA, system design, interview prep, career stories.

### 4E. Brand History Summary for Pitching
- Past Verified Paid: NONE FOUND in checked sample. Do not claim paid history.
- Likely: NotebookLM + Claude (July 2026, full demo), University of Aberdeen Mumbai (May 2026, coauthored promo). If confirmed paid, these prove AI-tool + EdTech fit. If organic, they still prove natural demo / promo ability.
- Employer: Google is current employer - check employer / competitor clearance before pitching Google competitors, AI competitors, or EdTech that conflicts with employer policy.
- Reverse pitch: Manyavar (Mar 2026) - creator publicly asked for sponsorship, no deal evidence. Do not present as a deal.
- Competitor caution: Do NOT pitch Claude / NotebookLM competitors as if no history exists - B items above need clearance. Same for University of Aberdeen competitors.

## 5. Content DNA - For Chatbot Retrieval

- YouTube: Tech education - Java, DSA, system design / LLD, interview prep, career stories from tier-3 college to Big Tech. Signature: 60% in Class 12 to Google/Amazon story, Java crash courses, roadmap videos.
- Instagram: Tech career + travel + lifestyle. Signature: Google office life, Diwali / Independence Day at Google BLR, Anthropic / AI news explainers in Hinglish, podcast interview clips with engineers at Microsoft / PayPal, travel reels (Jaipur, Varkala, Sri Lanka, Europe), Bangalore tributes.
- Formats: Reels dominant on Instagram, carousels for travel / fashion, podcast-style interview clips Aug-Sep 2026.
- Posting: Fetch shows dense May-Nov 2026 feed, 45 feed posts in fetch window, latest 2026-11-26 layoffs explainer.
- Audience: Aspiring engineers, students, early-career tech workers. Comments ask for referrals, roadmaps, interview prep. Language: English + Hinglish.
- Top Instagram signals in content_search: Silver Play Button 2025-07-02 (1.5K likes, 120 comments), Google perks reel 2025-04-18 (77K likes), Schengen visa reel, travel vlog with 18 countries mentioned in comments.

## 6. Brand Safety - Structured

```yaml
brand_safety: Caution
flags:
  - id: flag_001
    date: 2026-10-05
    url: https://www.instagram.com/reel/DeHk8VUSOEd/
    issue: Background hip-hop audio contained one instance of strong profanity per narrative
    impact: Low, audio-only, review for strict family / kids brands
  - id: flag_002
    date: 2026-11-23
    url: https://www.instagram.com/reel/DgFKcFpsQ5g/
    issue: Finance-adjacent IPO / ESOP explainer, no disclaimer seen in narrative
    impact: Finance brands must review compliance / disclaimer before pitch
  - id: flag_003
    date: 2026-11-24
    url: https://www.instagram.com/reel/DgIQ2hrSj5z/
    issue: Same Anthropic IPO / ESOP explainer theme
    impact: Same as flag_002
  - id: flag_004
    date: multiple
    issue: Google employee creating frequent employer-office content + content about competitor AI tools and rival employers
    impact: Check employer / competitor clearance before pitching Google / AI / Big Tech competitors
  - id: flag_005
    date: 2025-07-06
    url: https://www.instagram.com/reel/DLwim08MrSQ/
    issue: Schengen visa frustration / criticism of visa system
    impact: Low, opinion / travel frustration, no hate found in summary
controversies_found: NONE in news / web search
apologies_found: NONE
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Exact DOB / Age | UNKNOWN | Bio + profile + web search | Not publicly stated. Do not infer age from 2019 graduation. |
| Gender / Pronouns | UNKNOWN | Bio + profile | Not publicly stated by creator. Do not assume from third-party wording. |
| Hometown | UNKNOWN | Bio + content + roster | Kolkata appears as college city + travel origin, not a stated hometown. |
| Manager / Biz email | UNKNOWN | Instagram bio | Bio has no manager or biz email, only YouTube link. |
| Rates / Availability | UNKNOWN | Bio + descriptions | No rate card published. |
| TikTok / X / Snapchat / LinkedIn handle | UNKNOWN | Bio + search | No verified handles found; LinkedIn follower claim in bio only, handle not verified. |
| Audience demographics | UNKNOWN | Trackers + fetch | Trackers give subs/views only, no age/gender/city split. |
| YouTube Last 30 paid audit | PARTIAL | Web search #ad / sponsored / use code | Full 30 YouTube descriptions not scraped. 0 verified paid found in search sample. |
| Instagram full captions | PARTIAL | Fetch + content_search | Captions largely empty in fetch, narratives used as proxy. Manual caption check needed for B-verify. |
| Suss It Out! podcast | REJECTED - NOT MERGED | Web search Riddhi Dutta podcaster | Suss It Out! with Riddhi Dutta (sustainability, BFC) has no handle link to @code.blooded.voyager in sources found. Do not merge without creator confirmation. |
| Other Riddhi Duttas | REJECTED | Web search | Child travel / dance Riddhi, Lucknow Riddhi, 5th-birthday Riddhi, and other same-name pages are different people. REJECTED. |
| Data-broker contact pages | REJECTED - DO NOT USE | Web search | RocketReach-style pages list contact / education details. Not used as Verified source; no phone/email copied into this file. |
| Awards | Silver Play Button 100K, 2025-07-02 | Content_search | Verified-ish from own post summary: plaque + Neal Mohan letter. No other award verified. |
| Suss It Out / BFC link | UNKNOWN | Search | No verified link found, see rejected row above. |

**Rule:** If a fact is UNKNOWN, list what search was done and what false candidate was rejected. UNKNOWN without search log is not allowed.

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Riddhi worked with any brand before? A: No VERIFIED paid deal found in Last 30 IG + YouTube search sample. Likely (verify): NotebookLM + Claude full demo July 2026, University of Aberdeen Mumbai coauthored promo May 2026. Do not present B as paid proof.
- Q: Who is Riddhi Dutta? A: Software Engineer at Google, ex-Amazon, UEM Kolkata Computer Science 2019 (Likely), tech educator @rite2riddhi, travel creator, based in Bangalore, Exclusive Team CAP.
- Q: What is his best content for a tech / EdTech brand? A: Do not use pronouns in answer - use name. Best: Java / DSA / interview-prep YouTube, career-story reels, AI-tool demo reel July 2026, podcast interview clips with engineers.
- Q: Is Riddhi safe for a family brand? A: Caution - review 2026-10-05 audio profanity flag and finance-adjacent IPO explainers, plus employer-competitor clearance. No controversy found.
- Q: Where is Riddhi based? A: Bangalore / Bengaluru - Verified from roster + content.
- Q: How to contact? A: No public biz email / manager in bio found. Internal roster contact is internal only. Instagram DM / YouTube link in bio are the only public routes found.
- Q: What brands has Riddhi mentioned but NOT been paid by (in checked sample)? A: Google (employer), Anthropic (news), Microsoft / PayPal / IBM (podcast guests), Claude joke mention, Manyavar reverse-pitch. All C, NOT paid.

## 9. Audit + Counts

- Instagram fetch: Fetched = 50, Feed = 45, Highlights = 5, A = 0, B = 2, C = 48, Total = 50, Match = YES.
- First 30 IG feed: A = 0, B = 2, C = 28, Total = 30, Match = YES.
- YouTube paid sample: Checked = web search #ad / sponsored / use code + trackers, Paid = 0, Confidence = PARTIAL (full 30 descriptions not scraped).
- Creator collabs distinct in Instagram Last 30: 1 coauthor (University of Aberdeen - Mumbai). Podcast guests are interviewees, not counted as creator collabs.
- Organic mentions distinct: Anthropic, Microsoft, PayPal, IBM, Google employer, Claude, Manyavar.
- COUNT_MISMATCH_FLAG: NONE for IG counts. FLAG for YouTube Last 30 - PARTIAL, and for Instagram captions - PARTIAL.
- Changed counts: First run for this creator, no re-run. If second run differs, log both, do not overwrite.
- Missing / UNKNOWN list: See Section 7.
- MISSING_URL_TO_VERIFY: Full YouTube 30 descriptions, full Instagram captions for 2 B reels, B-deal confirmation from creator/brand, manager / biz contact.

## 10. Sources

- Roster baseline 16 Nov 2026 - prompt: Creator 102, Team CAP, Bangalore, IG 66954, YT 105000.
- Instagram profile fetched 28 Nov 2026 - 67K followers, 750 following, 460 posts, verified, bio Google ex-Amazon, 25+ countries, 100K+ YouTube, 140k+ LinkedIn.
- Instagram fetch 50 posts - since 2024-01-01, sorted creation_time DESC, first feed post 2026-11-26, last feed in fetch 2026-02-28.
- Content_search - Silver Play Button 2025-07-02, Google perks, Schengen visa, travel, podcast clips.
- Content_search second loop - University of Aberdeen Mumbai reel 2026-05-26, scholarship CTA, coauthor confirmed in fetch.
- Web search - Riddhi Dutta / code.blooded.voyager / rite2riddhi, UEM Kolkata, Google/Amazon/Salesforce, ThoughtLeaders 105K subs / 3M views, ChannelsLike 105K, Socialveins Bengaluru 60K snapshot (older snapshot, do not use as current).
- Web search - rite2riddhi #ad / sponsored / use code - 0 relevant deal found.
- Web search - code.blooded.voyager ad / sponsored - 0 relevant deal found, Socialveins directory only.

---
# END OF FILE - This file is the single source of truth for Creator 102 for chatbot ingestion.
