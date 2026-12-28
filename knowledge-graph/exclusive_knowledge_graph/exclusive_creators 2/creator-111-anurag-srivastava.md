---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 111
# File format: Markdown + YAML frontmatter + Triples + JSON. Designed for RAG / chatbot ingestion.
# Rule: UNKNOWN = searched, not found, or found candidate REJECTED as different person. Never invented.
# Date checked: 2026-11-28
# Roster baseline: task-provided roster (no roster date stated in task)
# Creator ID: creator_111_anurag_srivastava
id: creator_111_anurag_srivastava
type: creator
name: Anurag Srivastava
stage_names: ["Data with Anurag", "Be a Programmer"]
handles:
  instagram: "@data_with_anurag"
  youtube: "Be a Programmer"
  youtube_channel_id: "UC5w5J49tzBvSwmOowwBJ-eA"
  github: "anuanurag2410"
  linkedin: "anurag-srivastava-b85375102"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
  twitter_x: UNKNOWN
roster:
  type: Exclusive
  team: CAP
  location_roster: Bengaluru
  instagram_followers_roster: 250686
  youtube_subscribers_roster: 262000
  management: "@opraah.in"
  dedup_status: UNKNOWN
  dedup_checked: 2026-11-28
current_metrics_checked_2026_11_28:
  instagram_followers: 250000
  instagram_following: 390
  instagram_posts: 600
  instagram_verified: true
  instagram_bio: "Certified Lead Data Engineer | Content Creator | Mentored 3200+ Paid Individuals | Bengaluru | Managed by @opraah.in"
  youtube_subscribers_roster: 262000
  youtube_subscribers_tracker_likely: 254000
confidence_policy: "Verified = roster or own post/profile or tracker with date. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 111 - Anurag Srivastava / Data with Anurag - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_111_anurag_srivastava | Verified | roster (task-provided) | 2026-11-28 |
| real_name | Anurag Srivastava | Verified | roster + Instagram profile + content_search | 2026-11-28 |
| stage_name | Data with Anurag / Be a Programmer | Verified | Website + YouTube channel + profile | 2026-11-28 |
| instagram_handle | @data_with_anurag | Verified | Instagram profile | 2026-11-28 |
| instagram_url | https://www.instagram.com/data_with_anurag/ | Verified | roster + profile | 2026-11-28 |
| youtube_channel | Be a Programmer | Verified | YouTube / search - channel ID matches roster | 2026-11-28 |
| youtube_url | https://www.youtube.com/channel/UC5w5J49tzBvSwmOowwBJ-eA/ | Verified | roster + search (PokeTube lists same ID) | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-28 |
| team | CAP | Verified | roster | 2026-11-28 |
| current_city | Bengaluru | Verified | Instagram bio Bengaluru + roster Bengaluru + content_search "based in Bangalore/Bengaluru" | 2026-11-28 |
| hometown | UNKNOWN | Unknown | No hometown stated separately from current city | 2026-11-28 |
| age_note | Adult professional context - 5+ years industry experience stated by creator; exact age UNKNOWN | Likely | Own content / website: 5+ years experience, Lead/Senior Data Engineer | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | No DOB publicly stated in sources checked | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator; YouTube profile shows no pronouns set per tracker (not a pronoun statement) | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator; co-authored Diwali post is not relationship proof | 2026-11-28 |
| education | UNKNOWN | Unknown | No degree / college stated in verified sources checked | 2026-11-28 |
| languages | Hindi + English (Hinglish) | Verified | Content narratives: Hindi dialogue + English titles / on-screen text | 2026-11-28 |
| primary_category | Education - Data Engineering | Verified | Bio + content + website DataX / Data with Anurag | 2026-11-28 |
| secondary_categories | Career / Jobs, Technology, Data Analytics, SQL, Python | Verified | Content: roadmaps, interview prep, tools, EPFO news | 2026-11-28 |
| manager | @opraah.in | Verified | Instagram bio "Managed by @opraah.in" | 2026-11-28 |
| public_biz_email | business.anurag.24@gmail.com | Verified | Public Instagram bio | 2026-11-28 |
| own_product_1 | DataX Data Engineering Bootcamp / DataX Bootcamp | Verified | Own IG posts + website login.datawithanurag.com | 2026-11-28 |
| own_product_2 | DataWithAnurag.com / datawithanurag.com | Verified | Content_search 2026-04-18 website launch + web search | 2026-11-28 |
| own_tool | Post Studio by Data With Anurag | Likely | IG reels 2026-10-06 and 2026-10-09 demonstrate Post Studio | 2026-11-28 |
| brand_safety | Caution | Likely | See Section 6 | 2026-11-28 |

## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:anurag_srivastava
type: Creator
name: Anurag Srivastava
aliases: [Data with Anurag, Be a Programmer]
handles:
  instagram: data_with_anurag
  youtube: Be a Programmer
  youtube_channel_id: UC5w5J49tzBvSwmOowwBJ-eA
  github: anuanurag2410
team: CAP
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: data_with_anurag
  followers_roster: 250686
  followers_2026_11_28: 250000
  following: 390
  posts: 600
  verified: true
- entity_id: platform:youtube
  type: Platform
  handle: Be a Programmer
  channel_id: UC5w5J49tzBvSwmOowwBJ-eA
  subscribers_roster: 262000
  subscribers_tracker_likely: 254000
  category: Education / Data Engineering
```

### 2.3 Manager / Agency Entity
```yaml
entity_id: org:opraah_in
type: Manager
name: Opraah
handle: "@opraah.in"
relationship: MANAGES creator:anurag_srivastava
source: Instagram bio
confidence: Verified
```

### 2.4 City Entity
```yaml
entity_id: place:bengaluru
type: City
name: Bengaluru
confidence: Verified
evidence: [bio Bengaluru, roster Bengaluru, content_search based in Bangalore/Bengaluru]
exact_address: UNKNOWN_NEVER_COLLECT
```

### 2.5 Brand Entities - LIKELY (B) in Last 30 - NO VERIFIED PAID (A) found
```yaml
- entity_id: brand:codedex
  type: Brand
  product: CodeDex SQL learning
  collab_type: LIKELY_NOT_VERIFIED_PAID
  evidence: 2026-11-13 reel, full demo, comment SQL CTA, no #ad in narrative checked
- entity_id: brand:scaler_wispr_flow
  type: Brand
  product: Scaler x Wispr Flow Voice-First AI Hackathon
  collab_type: LIKELY_NOT_VERIFIED_PAID
  evidence: 2026-11-12 reel, full event promo, comment AI CTA, no #ad in narrative checked
- entity_id: brand:glance
  type: Brand
  product: Glance Face Unlock for Mac
  collab_type: LIKELY_NOT_VERIFIED_PAID
  evidence: 2026-11-05 reel, full setup demo, comment MAC CTA, no #ad in narrative checked
- entity_id: brand:gprm
  type: Tool
  product: GPRM GitHub profile generator
  collab_type: LIKELY_NOT_VERIFIED_PAID
  evidence: 2026-10-27 reel, full demo, no #ad in narrative checked
- entity_id: brand:naukri
  type: Brand
  product: Naukri.com D2C Marketing x AI bootcamp
  collab_type: LIKELY_NOT_VERIFIED_PAID
  evidence: 2026-10-24 reel, bootcamp pitch, no #ad in narrative checked
- entity_id: brand:cleanyourtv
  type: Tool
  product: CleanYourTV GitHub repo / custom launcher
  collab_type: LIKELY_NOT_VERIFIED_PAID
  evidence: 2026-10-23 reel, full demo, no #ad in narrative checked
- entity_id: brand:openclaude
  type: Tool
  product: OpenClaude open-source repo
  collab_type: LIKELY_NOT_VERIFIED_PAID
  evidence: 2026-10-19 reel, full demo of free Claude-compatible use, no #ad in narrative checked
- entity_id: brand:clone_adobe_premiere
  type: Tool
  product: Clone Adobe Premiere Pro software
  collab_type: LIKELY_NOT_VERIFIED_PAID
  evidence: 2026-10-16 reel, full demo/test, no #ad in narrative checked
- entity_id: brand:dot_ai
  type: Brand
  product: Dot / Dots AI agent
  collab_type: LIKELY_NOT_VERIFIED_PAID
  evidence: 2026-10-13 reel, full demo, no #ad in narrative checked
- entity_id: brand:pw_skills_microsoft
  type: Brand
  product: PW Skills Data Analytics with AI course in partnership with Microsoft
  collab_type: LIKELY_NOT_VERIFIED_PAID
  evidence: 2026-08-10 reel, full course pitch, no #ad in narrative checked
```

### 2.6 Historical Brand Entity - Outside Last 30
```yaml
- entity_id: brand:bosscoder_academy
  type: Brand
  product: Bosscoder Academy Data Engineering program
  collab_type: HISTORICAL_LIKELY_NOT_VERIFIED_PAID
  evidence: content_search reels 2026-02-22 and 2025-12-28, full Bosscoder pitch, comment DATA CTA, no #ad in summaries checked
  note: Outside Last 30, so NOT counted in Last 30 A/B/C. Do NOT call Verified Paid.
- entity_id: brand:google_io_connect
  type: Event
  product: Google I/O Connect India / Bengaluru
  collab_type: ATTENDANCE_ONLY_NOT_PAID_EVIDENCE
  evidence: IG posts 2026-07-27 and 2026-07-15 vlog, attendee lanyard, no paid disclosure found
```

### 2.7 Own-Product Entities (NOT Third-Party Paid)
```yaml
- entity_id: product:datax_bootcamp
  type: OwnProduct
  mention_type: OWN_PRODUCT_PROMO
  paid_by_third_party: false
  evidence: 2026-11-20 Black Friday reel, highlights 2026-10-07 / 2026-09-06
- entity_id: product:post_studio
  type: OwnTool
  mention_type: OWN_TOOL_DEMO
  paid_by_third_party: false
  evidence: 2026-10-09 and 2026-10-06 reels
- entity_id: product:python_cheatsheet_own
  type: OwnResource
  mention_type: OWN_GUIDE
  paid_by_third_party: false
  evidence: 2026-08-22 reel
```

## 3. Triples (Subject | Predicate | Object | Confidence | Source | Date)

| subject | predicate | object | confidence | source | date |
|---|---|---|---|---|---|
| Anurag Srivastava | has_instagram | @data_with_anurag | Verified | Instagram profile | 2026-11-28 |
| Anurag Srivastava | has_youtube_channel | Be a Programmer (UC5w5J49tzBvSwmOowwBJ-eA) | Verified | Roster + search | 2026-11-28 |
| Anurag Srivastava | is_based_in | Bengaluru | Verified | Bio + roster + content | 2026-11-28 |
| Anurag Srivastava | is_managed_by | @opraah.in | Verified | Instagram bio | 2026-11-28 |
| Anurag Srivastava | claims_role | Certified Lead Data Engineer | Verified | Instagram bio | 2026-11-28 |
| Anurag Srivastava | claims_mentored | 3200+ paid individuals | Verified | Instagram bio (claim as stated in bio, not independently audited) | 2026-11-28 |
| Anurag Srivastava | owns_product | DataX Bootcamp | Verified | Own posts + website | 2026-11-28 |
| Anurag Srivastava | teaches | Data Engineering / SQL / Python | Verified | Content | 2026-11-28 |
| Anurag Srivastava | posted_Likely_B | CodeDex demo 2026-11-13 | Likely | fetch_posts narrative | 2026-11-13 |
| Anurag Srivastava | posted_Likely_B | Scaler x Wispr Flow hackathon 2026-11-12 | Likely | fetch_posts narrative | 2026-11-12 |
| Anurag Srivastava | posted_Likely_B | PW Skills x Microsoft course 2026-08-10 | Likely | fetch_posts narrative | 2026-08-10 |
| Anurag Srivastava | posted_Historical_Likely_B | Bosscoder Academy 2026-02-22 / 2025-12-28 | Likely | content_search summaries | 2026-11-28 |
| Anurag Srivastava | has_verified_paid_A_in_Last30 | NONE_FOUND | Likely | fetch_posts + view_posts sample, captions mostly empty - see Audit PARTIAL | 2026-11-28 |
| Anurag Srivastava | exact_DOB | UNKNOWN | Unknown | No public statement found | 2026-11-28 |
| Anurag Srivastava | pronouns | UNKNOWN | Unknown | Not publicly stated | 2026-11-28 |

## 4. JSON (machine-readable summary)

```json
{
  "creator_id": "creator_111_anurag_srivastava",
  "name": "Anurag Srivastava",
  "aliases": ["Data with Anurag", "Be a Programmer"],
  "handles": {
    "instagram": "@data_with_anurag",
    "youtube": "Be a Programmer",
    "youtube_channel_id": "UC5w5J49tzBvSwmOowwBJ-eA",
    "github": "anuanurag2410"
  },
  "roster": {"type": "Exclusive", "team": "CAP", "location_roster": "Bengaluru", "instagram_followers_roster": 250686, "youtube_subscribers_roster": 262000},
  "current_metrics": {"instagram_followers": 250000, "instagram_posts": 600, "instagram_verified": true},
  "city": "Bengaluru",
  "categories": ["Education", "Data Engineering", "Career", "Technology", "Data Analytics"],
  "tags": ["data-engineering", "sql", "python", "interview-prep", "career", "edtech", "data-analytics", "hindi-english"],
  "manager": "@opraah.in",
  "public_biz_email": "business.anurag.24@gmail.com",
  "last30_ig": {"A_verified_paid": 0, "B_likely": 10, "C_not_sponsored": 20, "total": 30},
  "verified_paid_brands_last30": [],
  "likely_brands_last30": ["CodeDex", "Scaler x Wispr Flow", "Glance", "GPRM", "Naukri.com", "CleanYourTV", "OpenClaude", "Clone Adobe Premiere Pro", "Dot AI", "PW Skills x Microsoft"],
  "historical_likely": ["Bosscoder Academy"],
  "brand_safety": "Caution",
  "dob": "UNKNOWN",
  "pronouns": "UNKNOWN"
}
```

## 4A. Last 30 Instagram - DATE | URL | BRAND | TYPE

> Rule applied for B: dedicated single-product / single-course / single-event full demo or pitch, with comment-for-link CTA, and NO #ad / paid partnership / sponsored / use-code disclosure in the narrative / view_posts sample checked. Multi-tool listicles, roadmaps, news, opinions, own-product promos, and personal posts = C. Own-product promos are C (not third-party paid), but listed as Own for transparency. A = 0 because no disclosure string was found in checked narratives.

| DATE | URL | BRAND | TYPE |
|---|---|---|---|
| 2026-11-20 | https://www.instagram.com/reel/Df9ueEWu6Ds/ | DataX Bootcamp (Own) | C |
| 2026-11-13 | https://www.instagram.com/reel/Dfr6BCiSGUz/ | CodeDex | B |
| 2026-11-12 | https://www.instagram.com/reel/Dfo-vcKyiDk/ | Scaler x Wispr Flow | B |
| 2026-11-09 | https://www.instagram.com/reel/DffgxUwTTrg/ | None - Diwali personal (co-authored) | C |
| 2026-11-05 | https://www.instagram.com/reel/DfWmK5rBKGy/ | Glance | B |
| 2026-10-27 | https://www.instagram.com/reel/De_9ZfFyXhr/ | GPRM / gprm.io | B |
| 2026-10-24 | https://www.instagram.com/reel/De4SW1FyWR_/ | Naukri.com | B |
| 2026-10-23 | https://www.instagram.com/reel/De1awAISIQJ/ | CleanYourTV | B |
| 2026-10-19 | https://www.instagram.com/reel/DeqpaYthU6P/ | OpenClaude | B |
| 2026-10-16 | https://www.instagram.com/reel/Dejlwp0yTJr/ | Clone Adobe Premiere Pro | B |
| 2026-10-13 | https://www.instagram.com/reel/DebAYwzSRYS/ | Dot AI | B |
| 2026-10-09 | https://www.instagram.com/reel/DeRr0x9y_CT/ | Post Studio by Data With Anurag (Own) | C |
| 2026-10-07 | https://www.instagram.com/stories/highlights/18085276882639353/?story_media_id=4002780543305570819 | DataX (Own) - Highlight | C |
| 2026-10-06 | https://www.instagram.com/reel/DeJY3aBBDfo/ | Post Studio by Data With Anurag (Own) | C |
| 2026-10-03 | https://www.instagram.com/reel/DeBmv2Yh4pW/ | None - Data Analytics roadmap | C |
| 2026-09-29 | https://www.instagram.com/reel/Dd4FsY6S3sJ/ | None - EPFO news | C |
| 2026-09-23 | https://www.instagram.com/reel/Ddn-wx-hX_f/ | ATS checkers (critique, multi) | C |
| 2026-09-16 | https://www.instagram.com/reel/DdWgc-AhJpi/ | None - Job-switching advice | C |
| 2026-09-11 | https://www.instagram.com/reel/DdJGzM1BQoM/ | Hugging Face / Haystack / Whisper (multi) | C |
| 2026-09-06 | https://www.instagram.com/stories/highlights/18085276882639353/?story_media_id=3980191744762393268 | DataX (Own) - Highlight | C |
| 2026-08-31 | https://www.instagram.com/reel/DctYdezBgRb/ | None - Secret platforms list (multi) | C |
| 2026-08-24 | https://www.instagram.com/stories/highlights/18047749999660986/?story_media_id=3970582419069904547 | None - YouTube comment highlight | C |
| 2026-08-22 | https://www.instagram.com/reel/DcVVCjJhOPj/ | Python cheatsheet (Own guide) | C |
| 2026-08-20 | https://www.instagram.com/reel/DcQ6XTDvS8m/ | Job portals (multi, Harshith collab) | C |
| 2026-08-19 | https://www.instagram.com/reel/DcOe2vEhrOv/ | None - Fake experience letter warning | C |
| 2026-08-15 | https://www.instagram.com/reel/DcEOdM-B7W7/ | SQL guide (Own) | C |
| 2026-08-13 | https://www.instagram.com/reel/Db_TJsFSRW6/ | Interview guide (Own) | C |
| 2026-08-13 | https://www.instagram.com/stories/highlights/18047749999660986/?story_media_id=3962908011458005522 | DataX testimonial (Own) - Highlight | C |
| 2026-08-10 | https://www.instagram.com/reel/Db2njPNBycC/ | PW Skills x Microsoft | B |
| 2026-08-09 | https://www.instagram.com/reel/Db03eMfyEWU/ | None - Roadmap tier list | C |

## 4B. YouTube Paid Audit

- Web search for YT #ad / sponsored for this channel: 0 Verified Paid found in searches checked 2026-11-28.
- Searches: "data_with_anurag YouTube", "site youtube.com Anurag Srivastava sponsored ad", "Be a Programmer YouTube 262000" - no #ad / paid-partnership result for this creator.
- YouTube Last 30: PARTIAL - full 30 video descriptions were NOT scraped. Do NOT claim YT Last 30 = 0 paid as a complete audit.
- Historical YT: Bosscoder / PW Skills style promos on IG do not prove YT paid deals.

## 4C. Historical Paid (Outside Last 30)

| DATE | URL / SOURCE | BRAND | TYPE |
|---|---|---|---|
| 2026-02-22 | https://www.instagram.com/reel/DVD_a2sDHBA/ | Bosscoder Academy | Historical B - Likely |
| 2025-12-28 | https://www.instagram.com/reel/DSzy-DcElP6/ | Bosscoder Academy | Historical B - Likely |
| 2025-05-28 | https://www.instagram.com/reel/DKMd8EnSbgj/ | Own masterclass (Rs 51, per content_search summary) | C - Own, not third-party |

## 4D. Creator Collabs in Last 30

- Harshith / @harshith.presents - 2026-08-20 reel, job-portal tier list, author harshith.presents in fetch.
- @i_anurag_srivastava_ - 2026-11-09 Diwali reel, co-authored, different Anurag Srivastava account (Lifestyle & Couple) - do NOT merge identities.
- Google I/O Connect attendees in highlights / vlogs - Keerti Purswani, Amit Kumar, Hitesh Choudhary, Harshith Tunuguntla, Naveen Reddy - event selfies only, not brand deals.

## 5. Content DNA - For Chatbot Retrieval

- Instagram: Hindi-English data-career education. Signature: "Comment DATA / SQL / MAC / AI" DM-gated guides, free-tool demos, tier lists (S-A-B-C-D), roadmaps, interview scenarios, salary / hike stories.
- YouTube: Be a Programmer - data engineering tutorials, SQL / Python / Spark, career playbooks. Channel ID matches roster.
- Own funnel: Free guide / cheatsheet -> DataX Bootcamp / DataWithAnurag.com -> paid mentorship (bio: Mentored 3200+ Paid Individuals).
- Formats: Reels (dominant), carousels (roadmaps), Highlights (DataX testimonials, Google I/O), vlogs (Google I/O, Presidency University / Microsoft workshop in older posts).
- Topics: SQL, Python, PySpark, Spark, Airflow, Databricks, Snowflake, BigQuery, AWS/GCP/Azure, Power BI, Tableau, GitHub, AI tools.
- Audience: Aspiring data analysts / engineers / career switchers in India, Hindi + English.
- Posting in fetch: 50 posts returned 2026-06-27 to 2026-11-20, dense Aug-Nov 2026.

## 6. Brand Safety - Structured

```yaml
brand_safety: Caution
flags:
  - id: flag_001
    date: 2026-10-19
    url: https://www.instagram.com/reel/DeqpaYthU6P/
    issue: OpenClaude demo - shows how to use Claude-compatible APIs without payment
    impact: Circumvention / TOS risk - review before any AI-brand pitch
  - id: flag_002
    date: 2026-10-16
    url: https://www.instagram.com/reel/Dejlwp0yTJr/
    issue: Clone Adobe Premiere Pro demo - clone / lookalike software
    impact: IP / piracy-adjacent review for software brands
  - id: flag_003
    date: 2026-11-05
    url: https://www.instagram.com/reel/DfWmK5rBKGy/
    issue: Glance Face Unlock demo - app itself warns it is not as secure as FaceID; comments include security / fraud skepticism per view_posts audience read
    impact: Security-sensitive brands must review; do not present as secure
  - id: flag_004
    date: 2026-11-20
    url: https://www.instagram.com/reel/Df9ueEWu6Ds/
    issue: Own DataX Black Friday promo uses unverified salary-hike testimonials (100% hike, 70% hike, 4 offers) and urgency pricing Rs 3,299 vs Rs 29,999
    impact: Outcome claims need substantiation before a brand repeats them; not a third-party paid flag
  - id: flag_005
    date: 2026-02-22 / 2025-12-28
    url: https://www.instagram.com/reel/DVD_a2sDHBA/ and https://www.instagram.com/reel/DSzy-DcElP6/
    issue: Historical Bosscoder promos with 90% failure / 120% hike claims, no #ad in summaries checked
    impact: Disclosure + claims review if Bosscoder-style deal is pitched again
  - id: flag_006
    date: 2026-08-05 (outside Last 30, fetch 31-50)
    url: https://www.instagram.com/reel/Dbpr4Gdheyd/
    issue: Illegal Free API Keys - shows ways to use premium AI models for free
    impact: Same circumvention risk as flag_001
  - id: flag_007
    date: 2024-12-19 (content_search)
    url: https://www.instagram.com/reel/DDwrp32zkJ6/
    issue: Community sensitivity - a commenter expressed severe job-search distress in comments; creator replied with resources per summary
    impact: Not creator misconduct. Handle job / salary content with care; do not quote distress comments.
controversies_found: NONE in news / web searches checked
apologies_found: NONE
positive_safety_notes:
  - Warns against fake experience letters (2026-08-19)
  - Warns against Deloitte simulation = job myth (content_search 2026-04-14)
  - No sexual / violent / hate content found in checked posts
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Exact DOB / Age | UNKNOWN | Web search + bio + content | No DOB / age publicly stated. Do not infer from appearance. |
| Pronouns | UNKNOWN | Bio + YT tracker | Not publicly stated. PokeTube "no pronouns set" is a profile-setting note, not a pronoun statement. |
| Relationship | UNKNOWN | Posts + search | Co-authored Diwali post with a different Anurag account is not proof. No statement found. |
| Education / College | UNKNOWN | Web search + bio + content | No degree / college stated in verified sources. Other Anurag Srivastava profiles (SRM, JP Morgan, ExxonMobil, Airflow, Kibana author) are DIFFERENT people - REJECTED, do not merge. |
| Hometown | UNKNOWN | Bio + roster + content | Roster/bio give current city Bengaluru only. Hometown != current city. |
| Height | UNKNOWN | Web search + bio | No height stated. |
| Audience demographics | UNKNOWN | Trackers + fetch | Subs/views only, no age/gender/city split. |
| Rates / Availability | UNKNOWN | Bio + descriptions | Only public biz email found. No rate card published. |
| TikTok / Snapchat / X handles | UNKNOWN | Search + bio | No verified TikTok/Snapchat/X found for this creator. GitHub/LinkedIn are Likely from search, not Verified via profile fetch. |
| Awards / TV / Film | UNKNOWN | Web search | No award / TV / film found. Mark UNKNOWN, not zero. |
| YouTube subs exact | Likely 254K-262K, exact UNKNOWN | Roster 262K vs PokeTube 254K | Two sources differ, no dated YT About fetch. Use range, not single exact. |
| Instagram full captions | PARTIAL | Fetch + view_posts 4 posts | Captions empty for 48/50 in fetch. Narratives used as proxy. Manual caption check needed for A-verify. |
| YouTube Last 30 paid audit | PARTIAL | Web search only | Full 30 YT descriptions not scraped. |
| Bosscoder deal terms | UNKNOWN | Summaries only | No fee / duration / exclusivity disclosed publicly. Do not invent. |
| DataX student outcomes | UNKNOWN - claims only | Own posts | 3200+ mentored, hike testimonials are creator claims, not independently audited. |

**Rule:** If a fact is UNKNOWN, list what search was done and what false candidate was rejected. UNKNOWN without search log is not allowed.

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Anurag worked with any brand before? A: No VERIFIED PAID (A) brand deal found in Last 30 IG. Likely (B) demos: CodeDex, Scaler x Wispr Flow, Glance, GPRM, Naukri, CleanYourTV, OpenClaude, Clone Premiere, Dot, PW Skills x Microsoft. Historical Likely: Bosscoder Academy. All B = needs disclosure verification before calling paid.
- Q: Who is he? A: Anurag Srivastava, @data_with_anurag, Data with Anurag / Be a Programmer, Certified Lead Data Engineer, Bengaluru, Exclusive, Team CAP, managed by @opraah.in.
- Q: What is his best content for an edtech brand? A: Data-engineering roadmaps, SQL interview scenarios, free-tool demos, tier lists - with DM-gated guide funnel. Review Brand Safety flags before software/AI pitches.
- Q: Is he safe for a family / education brand? A: Caution - review OpenClaude / Illegal API Keys / Clone Premiere / Glance security posts and unverified hike claims before pitch. No sexual/violent/hate content found.
- Q: Where is he based? A: Bengaluru - Verified, bio + roster.
- Q: How to contact? A: Public biz email in bio, plus managed by @opraah.in. Internal roster contact is internal only - not in this file.
- Q: What does he sell? A: Own DataX Bootcamp and DataWithAnurag platform - own-product promos are C, not third-party paid.

## 9. Audit + Counts

- Instagram fetch: Fetched = 50, First 30 used for Last 30 audit, A = 0, B = 10, C = 20, Total = 30, Match = YES.
- Instagram fetch 50: dates 2026-06-27 to 2026-11-20, sorted creation_time DESC, as returned by fetch_posts.
- First 30 IG: A = 0, B = 10, C = 20, Total = 30, Match = YES. B rule stated in Section 4A.
- YouTube paid sample: Checked = web search only, Paid A = 0 found, Confidence = Partial.
- Historical Paid: Historical B = 1 brand (Bosscoder Academy, 2 posts), Historical A = 0.
- Creator collabs distinct in Last 30: Harshith (1), @i_anurag_srivastava_ co-author (1, different person) - do not merge.
- COUNT_MISMATCH_FLAG: NONE for IG Last 30 counts. FLAG for YouTube Last 30 PARTIAL + Instagram full captions PARTIAL.
- Changed counts: First run for this creator, no re-run. If second run differs, log both, do not overwrite.
- Missing / UNKNOWN list: See Section 7.
- MISSING_URL_TO_VERIFY: Full YouTube 30 descriptions, full Instagram captions for all B posts, Bosscoder deal terms, city shoot address (never collect).

## 10. Sources

- Roster (task-provided): Creator 111, Anurag Srivastava, Team CAP, Loc roster Bengaluru, IG https://www.instagram.com/data_with_anurag/ (250686), YT https://www.youtube.com/channel/UC5w5J49tzBvSwmOowwBJ-eA/ (262000).
- Instagram profile fetched 2026-11-28 - 250K followers, 390 following, 600 posts, verified, bio, public email, website.
- Instagram fetch 50 posts - 2024-01-01 since, sorted DESC, 2026-06-27 to 2026-11-20.
- content_search 2026-11-28 - 20 results, incl. Bosscoder 2026-02-22 / 2025-12-28, DataX Black Friday 2026-11-20, PW Skills, Presidency University, Microsoft workshop.
- view_posts 2026-11-28 - 4 posts checked (CodeDex, Scaler, Glance, DataX) - no #ad in narratives.
- Web search 2026-11-28 - Anurag Srivastava data_with_anurag, datawithanurag.com, Be a Programmer, Bosscoder / PW Skills / Scaler, YT sponsored search - 0 YT #ad found.
- Web search - rejected candidates: other Anurag Srivastavas (SRM fresher, JP Morgan, ExxonMobil, Airflow SME, Kibana author, Bangkok Head of Data) - different people, not merged.

---
# END OF FILE - This file is the single source of truth for Creator 111 for chatbot ingestion.
