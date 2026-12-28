---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 106
# File format: Markdown + YAML frontmatter + Triples + JSON. Designed for RAG / chatbot ingestion.
# Rule: UNKNOWN = searched, not found, or found candidate REJECTED as different person. Never invented.
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_106_kratika_moyal
id: creator_106_kratika_moyal
type: creator
name: Kratika Moyal
stage_names: ["Kratika Moyal", "Relatable Didi"]
handles:
  instagram: "@kratikamoyalshorts"
  youtube: "@thekratikamoyal"
  youtube_extra: "@kratikamoyalextra"
  instagram_related: "@kratikamoyal"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
  twitter_x: UNKNOWN
roster:
  type: Exclusive
  team: OpenAI
  location_roster: Indore
  instagram_followers_roster_2026_11_16: 635400
  youtube_subscribers_roster_2026_11_16: 7850000
  management: UNKNOWN
  dedup_status: UNKNOWN
  dedup_checked: 2026-11-28
current_metrics_checked_2026_11_28:
  instagram_followers: 650000
  instagram_posts: 460
  instagram_following: 18
  instagram_bio: "🎀 Your “Relatable Didi” | ✨ YouTube - 8 Million+ | 💌 Managed By - @opraah.in | • For Business - kratikamoyal.queries@gmail.com"
  instagram_verified: true
  youtube_subscribers_tracker_2026_11_22: 7960000
  youtube_total_views_tracker_2026_11_22: 10096974936
  youtube_videos_tracker_2026_11_22: 473
  youtube_joined_tracker: "2024-06-21"
  youtube_extra_subscribers_tracker_2026_11_22: 3430000
  youtube_extra_videos_tracker_2026_11_22: 260
confidence_policy: "Verified = roster or own post/profile or tracker with date. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 106 - Kratika Moyal - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_106_kratika_moyal | Verified | roster | 2026-11-16 |
| real_name | Kratika Moyal | Verified | roster + Instagram profile | 2026-11-28 |
| stage_name | Kratika Moyal / Relatable Didi | Verified | Instagram bio: Your “Relatable Didi” | 2026-11-28 |
| instagram_handle | @kratikamoyalshorts | Verified | Instagram profile fetch | 2026-11-28 |
| youtube_handle | @thekratikamoyal | Verified | Instagram bio website link + YouTube trackers | 2026-11-28 |
| youtube_extra_handle | @kratikamoyalextra | Likely | vidIQ tracker, same Relatable Didi branding | 2026-11-22 |
| instagram_related_handle | @kratikamoyal | Likely | Content search: author of one fashion reel, tagged in many Kratika posts, 260K followers | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | OpenAI | Verified | roster | 2026-11-16 |
| current_city | Indore | Verified | roster Indore | 2026-11-16 |
| current_city_support | Indore | Likely | Garba carousel place-tagged Sheraton Grand Palace Indore, 2026-10-18 | 2026-10-18 |
| hometown | UNKNOWN | Unknown | No hometown publicly stated; roster city != hometown proof | 2026-11-28 |
| age_note | Turned 18 in Nov 2026 window: 18th-birthday carousel posted 2026-11-03; 18th Birthday Mini Vlog Part 3 dated 2026-11-07 on EXTRA; adult 18 as of Nov 2026, minor before that window | Likely | Own IG post narrative 2026-11-03 + vidIQ EXTRA listing 2026-11-07 | 2026-11-03 |
| exact_dob | UNKNOWN | Unknown | Post date is NOT proof of birthday date; no exact DOB publicly stated | 2026-11-28 |
| height | UNKNOWN | Unknown | No public source found; commenters ask height, creator does not state it | 2026-11-28 |
| education | UNKNOWN | Unknown | No school / college / degree publicly stated; school-uniform content is roleplay, not education proof | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator; do not assume | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator; skit roles are not relationship proof | 2026-11-28 |
| languages | Hindi + English / Hinglish | Verified | Content narratives: Hindi dialogue + English titles | 2026-11-28 |
| primary_category | Comedy | Verified | YouTube tracker niche Comedy + IndiTubeDb Entertainment/Comedy | 2026-11-27 |
| secondary_categories | Entertainment, Lifestyle, Family, Sketch Comedy, Daily Lifestyle, Women Lifestyle | Verified | Trackers: Entertainment, Comedy, Daily Lifestyle, Sketch Comedy, Women Lifestyle | 2026-11-27 |
| manager | @opraah.in | Verified | Instagram bio: Managed By - @opraah.in | 2026-11-28 |
| public_biz_email | kratikamoyal.queries@gmail.com | Verified | Public Instagram bio | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | Caution - recently turned 18, see Section 6 | Likely | See Section 6 | 2026-11-28 |

## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:kratika_moyal
type: Creator
name: Kratika Moyal
aliases: [Kratika Moyal, Relatable Didi]
handles:
  instagram: kratikamoyalshorts
  youtube: thekratikamoyal
  youtube_extra: kratikamoyalextra
team: OpenAI
roster_type: Exclusive
city: Indore
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: kratikamoyalshorts
  followers_2026_11_16: 635400
  followers_2026_11_28: 650000
  posts_2026_11_28: 460
  following_2026_11_28: 18
  verified: true
- entity_id: platform:youtube
  type: Platform
  handle: thekratikamoyal
  subscribers_2026_11_16: 7850000
  subscribers_2026_11_22: 7960000
  total_views_2026_11_22: 10096974936
  videos_2026_11_22: 473
  joined: 2024-06-21
- entity_id: platform:youtube_extra
  type: Platform
  handle: kratikamoyalextra
  subscribers_2026_11_22: 3430000
  total_views_2026_11_22: 3487472930
  videos_2026_11_22: 260
  joined: 2025-10-19
```

### 2.3 Manager / Agency Entity
```yaml
entity_id: org:opraah_in
type: Manager
name: Opraah
handle: "@opraah.in"
relationship: MANAGES creator:kratika_moyal
source: Instagram bio
confidence: Verified
```

### 2.4 City Entity
```yaml
entity_id: place:indore
type: City
name: Indore
confidence: Verified
evidence: [roster Indore, Garba carousel place-tag Sheraton Grand Palace Indore 2026-10-18]
exact_address: UNKNOWN_NEVER_COLLECT
```

### 2.5 Related Person Entities (Content Appearances Only)
```yaml
- entity_id: person:ansh_moyal
  type: Person
  name: Ansh Moyal
  relationship_to_creator: UNKNOWN - appears in content as "Ansh bhaiya"
  evidence: "YouTube title: Trampoline Park me maze aa gaye - Ansh bhaiya got injured; tagged Ansh Moyal in fan-art post"
  confidence: Likely appearance only
- entity_id: person:chandrakant_moyal
  type: Person
  name: Chandrakant Moyal
  relationship_to_creator: UNKNOWN
  evidence: Tagged @chandrakantmoyal in fan-art post summary
  confidence: Unverified
```

### 2.6 Product / Brand Entities (Organic / Incidental, NOT Paid)
```yaml
- entity_id: product:maggi
  type: Product
  mention_type: ORGANIC_MENTION_IN_SKIT
  post: 2026-11-24 reel - child faking fever asks for Maggi
  paid: false
- entity_id: product:iphone_18_pro_max
  type: Product
  mention_type: INCIDENTAL_BIRTHDAY_GIFT_CLOSEUP
  post: 2026-10-28 highlight - gift close-up, no demo, no disclosure
  paid: false
- entity_id: product:sprite
  type: Product
  mention_type: INCIDENTAL_VISIBLE_IN_TRAVEL_SKIT
  post: 2026-10-24 reel (outside Last 30, in 50 fetched) - buys chips / soft drinks incl. Sprite at highway shop
  paid: false
- entity_id: product:spider_man_tshirt
  type: Product
  mention_type: ORGANIC_VISIBLE_CLOTHING
  post: 2026-10-25 reel (outside Last 30) - dark grey Spider-Man t-shirt
  paid: false
- entity_id: product:hp_laptop_apple_phone
  type: Product
  mention_type: INCIDENTAL_VISIBLE
  post: 2025-11-23 reel in content search - HP laptop, Apple phone / earbuds visible
  paid: false
```

## 3. Triples (Subject | Predicate | Object | Confidence | Source | Date)

| subject | predicate | object | confidence | source | date |
|---|---|---|---|---|---|
| Kratika Moyal | has_instagram_handle | @kratikamoyalshorts | Verified | Instagram profile | 2026-11-28 |
| Kratika Moyal | has_youtube_handle | @thekratikamoyal | Verified | Instagram bio link + trackers | 2026-11-28 |
| Kratika Moyal | has_manager | @opraah.in | Verified | Instagram bio | 2026-11-28 |
| Kratika Moyal | has_public_biz_email | kratikamoyal.queries@gmail.com | Verified | Instagram bio | 2026-11-28 |
| Kratika Moyal | based_in_city | Indore | Verified | roster | 2026-11-16 |
| Kratika Moyal | has_roster_type | Exclusive | Verified | roster | 2026-11-16 |
| Kratika Moyal | has_roster_team | OpenAI | Verified | roster | 2026-11-16 |
| Kratika Moyal | creates_content | Hindi comedy skits, mother-daughter / family roleplay | Verified | IG fetch narratives | 2026-11-28 |
| Kratika Moyal | turned_18_in | Nov 2026 window | Likely | Own 18th-birthday post 2026-11-03 + EXTRA vlog 2026-11-07 | 2026-11-03 |
| Kratika Moyal | has_exact_dob | UNKNOWN | Unknown | No public statement | 2026-11-28 |
| Kratika Moyal | has_paid_deal_in_last30_ig | NONE_FOUND | Verified | IG fetch first 30, 0 disclosure terms | 2026-11-28 |
| Kratika Moyal | has_youtube_paid_deal_verified | NONE_FOUND | Likely | Web search #ad / sponsored, 0 relevant verified | 2026-11-28 |

## 4. JSON (machine-readable)

```json
{
  "creator_id": "creator_106_kratika_moyal",
  "name": "Kratika Moyal",
  "stage_names": ["Kratika Moyal", "Relatable Didi"],
  "handles": {"instagram": "@kratikamoyalshorts", "youtube": "@thekratikamoyal", "youtube_extra": "@kratikamoyalextra", "instagram_related": "@kratikamoyal", "tiktok": "UNKNOWN", "snapchat": "UNKNOWN", "twitter_x": "UNKNOWN"},
  "roster": {"type": "Exclusive", "team": "OpenAI", "location_roster": "Indore", "instagram_followers_roster_2026_11_16": 635400, "youtube_subscribers_roster_2026_11_16": 7850000},
  "current_metrics_checked_2026_11_28": {"instagram_followers": 650000, "instagram_posts": 460, "youtube_subscribers_tracker_2026_11_22": 7960000, "youtube_total_views_tracker_2026_11_22": 10096974936, "youtube_videos_tracker_2026_11_22": 473},
  "city": "Indore",
  "age_note": "Turned 18 in Nov 2026 window; exact DOB UNKNOWN",
  "exact_dob": "UNKNOWN",
  "gender_pronouns": "UNKNOWN",
  "languages": ["Hindi", "English", "Hinglish"],
  "categories": ["Comedy", "Entertainment", "Lifestyle", "Family", "Sketch Comedy", "Daily Lifestyle", "Women Lifestyle"],
  "tags": ["comedy", "relatable-didi", "family-skits", "mother-daughter", "hindi-comedy", "indore", "sketch-comedy", "festival-content", "school-skits"],
  "manager": "@opraah.in",
  "public_biz_email": "kratikamoyal.queries@gmail.com",
  "brand_safety": "Caution - recently turned 18, see Section 6",
  "last30_ig": {"A_verified_paid": 0, "B_likely": 0, "C_not_sponsored": 30, "total": 30, "match": true},
  "fetched_50_ig": {"A_verified_paid": 0, "B_likely": 0, "C_not_sponsored": 50, "total": 50, "match": true},
  "verified_paid_brands": [],
  "historical_paid": "NONE_FOUND - web search #ad / sponsored returned 0 verified paid deals; absence in search is not proof of zero"
}
```

## 5. Last 30 Instagram - DATE | URL | BRAND | TYPE

Method: First 30 entries returned by fetch_posts for @kratikamoyalshorts, INSTAGRAM, since 2024-01-01, limit 50, sorted newest first. That return includes 22 feed items (20 reels + 2 carousels) + 8 Highlights in positions 23-30. TYPE: A=Verified Paid (#ad / paid partnership / sponsored / use code), B=Likely (full demo, no disclosure), C=Not Sponsored. Captions were largely empty in fetch; classification used narrative + disclosure-term scan across full record (0 hits for #ad / paid partnership / sponsored / use code / promo code / discount / brand in all 50).

| DATE | URL | BRAND | TYPE |
|---|---|---|---|
| 2026-11-25 | https://www.instagram.com/reel/DgK7ec8qhih/ | NONE | C |
| 2026-11-24 | https://www.instagram.com/reel/DgIai8aIitB/ | NONE | C |
| 2026-11-23 | https://www.instagram.com/reel/DgFzKN3IM7g/ | NONE | C |
| 2026-11-21 | https://www.instagram.com/reel/DgAthurI819/ | NONE | C |
| 2026-11-20 | https://www.instagram.com/reel/Df-FhOaitYr/ | NONE | C |
| 2026-11-19 | https://www.instagram.com/reel/Df7gD-oILbY/ | NONE | C |
| 2026-11-18 | https://www.instagram.com/reel/Df46iB5Ib5s/ | NONE | C |
| 2026-11-17 | https://www.instagram.com/reel/Df2WyzaIlJz/ | NONE | C |
| 2026-11-16 | https://www.instagram.com/reel/Dfzt6apIqVo/ | NONE | C |
| 2026-11-15 | https://www.instagram.com/reel/DfxI6GrIpgA/ | NONE | C |
| 2026-11-14 | https://www.instagram.com/reel/Dfull1VIS0i/ | NONE | C |
| 2026-11-11 | https://www.instagram.com/reel/Dfm1OM2oF73/ | NONE | C |
| 2026-11-10 | https://www.instagram.com/p/Dfj5Q8RCHba/ | NONE | C |
| 2026-11-09 | https://www.instagram.com/reel/DfhtYfUIfLT/ | NONE | C |
| 2026-11-06 | https://www.instagram.com/reel/DfZ_-Ogo_O1/ | NONE | C |
| 2026-11-04 | https://www.instagram.com/reel/DfU15oTIwUk/ | NONE | C |
| 2026-11-03 | https://www.instagram.com/p/DfRuyFEiHtA/ | NONE | C |
| 2026-11-02 | https://www.instagram.com/reel/DfPsMqSo5NH/ | NONE | C |
| 2026-11-01 | https://www.instagram.com/reel/DfNLWKloxvW/ | NONE | C |
| 2026-10-31 | https://www.instagram.com/reel/DfKcGWvIawX/ | NONE | C |
| 2026-10-29 | https://www.instagram.com/reel/DfFPy0xoOXA/ | NONE | C |
| 2026-10-29 | https://www.instagram.com/reel/DfEDKG8IBtP/ | NONE | C |
| 2026-10-28 | https://www.instagram.com/stories/highlights/18496456696101523/?story_media_id=4017772025912787074 | NONE | C |
| 2026-10-28 | https://www.instagram.com/stories/highlights/18496456696101523/?story_media_id=4017771971831411885 | NONE | C |
| 2026-10-28 | https://www.instagram.com/stories/highlights/18496456696101523/?story_media_id=4017771912641440297 | iPhone 18 Pro Max - incidental birthday gift, no demo, no disclosure | C |
| 2026-10-28 | https://www.instagram.com/stories/highlights/18496456696101523/?story_media_id=4017771869691748311 | NONE | C |
| 2026-10-28 | https://www.instagram.com/stories/highlights/18496456696101523/?story_media_id=4017771831523542363 | NONE | C |
| 2026-10-28 | https://www.instagram.com/stories/highlights/18496456696101523/?story_media_id=4017771797583263707 | NONE | C |
| 2026-10-28 | https://www.instagram.com/stories/highlights/18496456696101523/?story_media_id=4017771372884832511 | NONE | C |
| 2026-10-27 | https://www.instagram.com/stories/highlights/18496456696101523/?story_media_id=4016639106158745769 | NONE | C |

Verified Paid in Last 30: NONE.
Historical Paid (outside Last 30): NONE_FOUND - see Section 9.

## 5b. Content DNA - For Chatbot Retrieval

- Instagram: Hindi solo multi-character comedy. Signature: playing both mother and daughter, Every Indian Mother / Family, Kids Then vs Kids Now, exam mornings, Diwali / Karwa Chauth / Navratri / Bhai Dooj festival skits, lazy / home-alone / school skits.
- YouTube: Same comedy Shorts engine + vlogs on main / EXTRA: Diwali Celebration, Surprised KRATIKA on her birthday, Celebrated Kratika's Birthday with Special People, Garba Night with friends, Trampoline Park, QnA.
- EXTRA channel: Relatable Didi branding, relatable / storytime videos, 18th Birthday Mini Vlog Parts 1-3.
- Tone: Exaggerated facial expressions, rapid costume / role swaps, Hindi dialogue, meme-format titles (POV, Every..., Things only Indians will understand).
- Audience signals in content search: Fans call creator didi, request replies / follow-backs, ask for product links / location / age - parasocial, high engagement. Do not treat commenter questions as creator facts.
- Organic brand visibility is incidental (Maggi mention, Sprite / chips in travel skit, iPhone gift close-up, Spider-Man tee) - NONE classified as paid.

## 6. Brand Safety - Structured

```yaml
brand_safety: Caution
flags:
  - id: flag_001
    date: 2026-11-03
    url: https://www.instagram.com/p/DfRuyFEiHtA/
    issue: Creator turned 18 in Nov 2026 window - most pre-Nov 2026 content was created while under 18. Brand deals / usage must apply adult / age-transition review and do not reuse child-role school-uniform skits as adult endorsement without review.
    impact: Age-transition review required; do not treat pre-Nov 2026 content as adult-creator content.
  - id: flag_002
    date: 2026-06-23
    url: https://www.instagram.com/reel/DZ73El3o6mh/
    issue: Comment section on a third-party / fan-adjacent post contained one explicit sexual harassment comment targeting the creator, amid otherwise supportive comments.
    impact: Commenter misconduct, not creator misconduct. Moderate / monitor comment sections for brand-safe placements.
  - id: flag_003
    date: 2026-10-06
    url: https://www.instagram.com/reel/DeJ-cthMyVp/
    issue: Related account @kratikamoyal fashion reel used a pop track whose lyrics were summarised as sexually suggestive innuendo; confident fashion posing, no nudity / explicit content in summary.
    impact: Tone check for family brands; this post is from related @kratikamoyal, NOT primary @kratikamoyalshorts - do not attribute to primary without verification.
  - id: flag_004
    date: 2026-11-28
    url: N/A - pattern across Last 30
    issue: Frequent school-uniform / child-role skits (e.g. Me as a kid having fever, Kids Then vs Kids Now, exam skits) - roleplay by a newly-18 creator.
    impact: Some family / education brands may want context review; content itself is non-sexual comedy in summaries reviewed.
controversies_found: NONE in web search
apologies_found: NONE
creator_misconduct_found: NONE in sources reviewed
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Exact DOB | UNKNOWN | Own 18th-birthday post + web search birthday | 18th-birthday post dated 2026-11-03 and EXTRA vlog 2026-11-07 prove 18th-birthday window, not exact birth date. No exact DOB stated. Never collect. |
| Height | UNKNOWN | Web + content search, comment questions about height | Commenters ask height; creator does not state it. |
| Education / School | UNKNOWN | Bio + content + web search | School-uniform skits are roleplay; no school / college / degree stated. |
| Hometown | UNKNOWN | Bio + content + roster | Roster gives Indore as roster city; hometown not stated. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated. Bio label Relatable Didi is a channel nickname, not a pronoun statement. Do not assume. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated. Skit roles (bahu, mother, daughter) are not relationship proof. |
| Family bereavement claim | UNVERIFIED - DO NOT USE AS FACT | Content search fan-art post 2026-07-08 | A third-party artist account's comment thread claimed mother passed in 2025. That is NOT a creator-own post and was not verified in this research. Do not repeat as fact. |
| Second biz email | UNVERIFIED | Web search / tracker mirror | Invidious mirror listed kratikaworkmail@gmail.com. Current own IG bio lists kratikamoyal.queries@gmail.com. Use bio version only; mirror version not verified on own profile. |
| TikTok / Snapchat / X handles | UNKNOWN | Web search + bio + trackers | No TikTok / Snapchat / X handle found on own profile or trackers. |
| Rates / Availability | UNKNOWN | Bio + descriptions | Only public biz email found. No rate card published. |
| Audience demographics | UNKNOWN | Comment read + trackers | Trackers give subs / views only, no age / gender / city split. |
| Awards / TV / Film | UNKNOWN | Web search | No award / TV / film found. Absence in search != proof of zero. |
| YouTube Last 30 paid audit | PARTIAL | Web search #ad / sponsored / collaboration, 6 browser searches total | Full 30 YouTube descriptions not scraped - YouTube page did not open for description audit. No paid deal verified in search. Needs manual check before claiming zero paid ever. |
| Instagram full captions | PARTIAL | Fetch + view_posts top 2 | Captions empty in fetch for most posts; narratives used as proxy. Manual caption check needed for full disclosure audit. |
| False candidate REJECTED 1 | REJECTED - different person/channel | Web search Kratika Moyal YouTube | A YouTube result describing "I'm 9 year's old" / dance channel is NOT this creator (joined 2024, 8M comedy channel). Rejected - do not merge. |
| False candidate REJECTED 2 | REJECTED - different person | Web search Dear Kratika / Socialveins | "Dear Kratika" / @itsmekratika in Mumbai is a different Kratika. Rejected. |
| False candidate REJECTED 3 | REJECTED - different person | Web search Spoyl / Kritika Khurana | Spoyl collection with Kritika Khurana is a different person (different spelling / person). Rejected. |

**Rule:** If a fact is UNKNOWN, list what search was done and what false candidate was rejected. UNKNOWN without search log is not allowed.

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Kratika worked with any brand before? A: No PAID brand deal verified in last 30 Instagram (A=0) + 50 fetched (A=0) + YouTube web search (0 verified) checked 2026-11-28. Organic / incidental Maggi, Sprite, iPhone gift, Spider-Man tee are NOT paid.
- Q: Who has she collabed with? A: No brand collab verified. Content appearances: Ansh Moyal as Ansh bhaiya in titles / tags. Fan-art / tribute collabs by third parties (artist sketches) are not brand collabs.
- Q: What is her best content for a comedy / family brand? A: Hindi mother-daughter / Every Indian Family skits, festival skits (Diwali, Navratri, Karwa Chauth), Kids Then vs Kids Now - high relatability, family-safe tone in summaries reviewed, with age-transition review in Section 6.
- Q: Is she safe for a family brand? A: Caution - recently turned 18, pre-Nov 2026 content was as a minor, frequent child-role school skits, one harassing comment in a comment section. Review Section 6 before pitch.
- Q: Where is she based? A: Indore - Verified roster, supported by Indore-tagged Garba post.
- Q: How to contact? A: Public biz email in bio + managed by @opraah.in. Internal roster contact is internal only.
- Q: How old is she? A: Turned 18 in Nov 2026 window per own 18th-birthday posts; exact DOB UNKNOWN, do not state a date.

## 9. Audit + Counts

- Instagram fetch: Fetched = 50, First 30 = 30, Paid A = 0, Paid B = 0, C = 30, Total checked Last 30 = 30, Match = YES.
- Instagram fetch full 50: A = 0, B = 0, C = 50, Total = 50, Match = YES.
- Last 30 composition: 20 reels + 2 carousels + 8 Highlights = 30. Highlights are birthday Highlight items dated 2026-10-27 to 2026-10-28 in fetch return.
- Disclosure-term scan across all 50 fetched records: #ad = 0, paid partnership = 0, sponsored = 0, use code = 0, promo code = 0, discount = 0, brand = 0. Shop-word hits (3) were incidental shopping / shopping-bag visuals, not paid.
- YouTube paid sample: Web search #ad / sponsored / collaboration = 0 verified paid deals, Confidence = Partial (full 30 descriptions not scraped).
- Historical Paid (outside Last 30): NONE_FOUND.
- Creator collabs distinct: 0 brand collabs verified; 1 content appearance (Ansh Moyal) Likely.
- Organic mentions distinct: Maggi, Sprite, iPhone, Spider-Man tee, HP / Apple incidental.
- COUNT_MISMATCH_FLAG: NONE for IG counts. FLAG for YouTube Last 30 - PARTIAL, not full 30.
- Missing / UNKNOWN list: See Section 7.
- MISSING_URL_TO_VERIFY: Full YouTube 30 descriptions, full Instagram captions.

## 10. Sources

- Roster baseline 16 Nov 2026 - internal file: Exclusive, Team OpenAI, Indore, IG 635400, YT 7850000.
- Instagram profile fetched 28 Nov 2026 - bio, 650K followers, 460 posts, verified, Managed By @opraah.in, biz email in bio.
- Instagram fetch 50 posts - 2024-01-01 to 2026-11-25, sorted creation_time DESC, @kratikamoyalshorts.
- Content search 18 results - comedy skits, Garba Indore place-tag, birthday, YORI, Vogue Beauty Awards event carousel.
- Browser search - Kratika Moyal / kratikamoyalshorts / thekratikamoyal / Indore / #ad / sponsored / birthday 18th - 6 searches, 0 verified paid deals.
- YouTube trackers - vidIQ 2026-11-22: 7.96M subs, 10.09B views, 473 videos, joined 2024-06-21; EXTRA 3.43M subs, 260 videos, joined 2025-10-19; youtuber.wiki / IndiTubeDb / TRYIT corroborate 8M / Comedy.
- Web search - height / education / family - no verified facts; false candidates rejected in Section 7.

---
# END OF FILE - This file is the single source of truth for Creator 106 for chatbot ingestion.
# Next creator: Do NOT copy this file. Create new file with same structure.
