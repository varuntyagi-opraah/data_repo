---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 104
# File format: Markdown + YAML frontmatter + Triples + JSON. Designed for RAG / chatbot ingestion.
# Rule: UNKNOWN = searched, not found, or found candidate REJECTED as different person/entity. Never invented.
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_104_codvyn
id: creator_104_codvyn
type: creator
name: Codvyn
stage_names: ["Codvyn"]
handles:
  instagram: "@codvyn"
  youtube: "@codvyn"
  twitter_x: UNKNOWN
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: CAP
  location_roster: Nagpur
  instagram_followers_roster_2026_11_16: 261048
  youtube_subscribers_roster_2026_11_16: 378
  management: UNKNOWN
  dedup_status: UNKNOWN
  dedup_checked: 2026-11-28
current_metrics_checked_2026_11_28:
  instagram_followers: 260000
  instagram_following: 81
  instagram_posts: 270
  instagram_bio: "I talk about coding , tech , AI and more.. | business.codvyn@gmail.com | @opraah.in"
  instagram_website: "https://codvyn.in"
  instagram_verified: true
  youtube_subscribers_roster: 378
  youtube_subscribers_current: UNKNOWN
confidence_policy: "Verified = roster or own post/profile. Likely = bio + content + roster agree, or full single-brand demo with no disclosure (B). Unknown = searched, no verified source, or candidate rejected."
---

# Creator 104 - Codvyn - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_104_codvyn | Verified | roster | 2026-11-16 |
| real_name | UNKNOWN | Unknown | No real name publicly stated in bio / posts / search results found | 2026-11-28 |
| stage_name | Codvyn | Verified | Instagram profile | 2026-11-28 |
| instagram_handle | @codvyn | Verified | Instagram profile + fetch_posts | 2026-11-28 |
| youtube_handle | @codvyn | Likely | Roster URL https://www.youtube.com/@codvyn ; web search did not independently verify channel metrics | 2026-11-28 |
| twitter_x_handle | UNKNOWN | Unknown | Own X profile @codyyn appears in own TweetyTweets demo content, but no verified @codvyn X handle found; do not merge @codyyn as verified handle | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | CAP | Verified | roster | 2026-11-16 |
| current_city | Nagpur | Likely | Roster says Nagpur; Instagram profile gives Country India only, no city in bio; no independent city corroboration in posts found | 2026-11-28 |
| hometown | UNKNOWN | Unknown | No hometown publicly stated | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| age | UNKNOWN | Unknown | Not publicly stated by creator; do not infer from appearance/content | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator; third-party tracker label Male REJECTED as not creator-stated | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| education | UNKNOWN | Unknown | No education / college publicly stated | 2026-11-28 |
| languages | Hindi + English / Hinglish | Verified | Content narratives: Hindi voiceover + English titles / on-screen text | 2026-11-28 |
| primary_category | Tech / Coding / AI | Verified | Instagram profile bio + content | 2026-11-28 |
| secondary_categories | Education, Career, AI Tools, Programming | Verified | Content: DSA, AI projects, internships, job platforms, career PDFs | 2026-11-28 |
| manager | @opraah.in | Verified | Instagram bio | 2026-11-28 |
| public_biz_email | business.codvyn@gmail.com | Verified | Public Instagram bio | 2026-11-28 |
| public_website | https://codvyn.in | Verified | Instagram profile website | 2026-11-28 |
| other_domain_seen | codvy.in / codvyn.in | Likely | Content summaries show codvy.in for 30-day Web Dev Challenge and codvyn.in for profile; treat as separate strings seen, do not merge without creator confirmation | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | High Risk - See Section 6 | Likely | Piracy promotion + trial-loophole + promo-code complaints in historical posts | 2026-11-28 |

## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:codvyn
type: Creator
name: Codvyn
aliases: [Codvyn]
handles:
  instagram: codvyn
  youtube: codvyn
team: CAP
roster_type: Exclusive
location_roster: Nagpur
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: codvyn
  followers_2026_11_16: 261048
  followers_2026_11_28: 260000
  following_2026_11_28: 81
  posts_2026_11_28: 270
  verified: true
  country_account_based_in: India
- entity_id: platform:youtube
  type: Platform
  handle: codvyn
  subscribers_2026_11_16: 378
  subscribers_current: UNKNOWN
  total_views: UNKNOWN
  videos: UNKNOWN
```

### 2.3 Manager Entity
```yaml
entity_id: org:opraah_in
type: Manager
name: Opraah
handle: "@opraah.in"
relationship: MANAGES creator:codvyn
source: Instagram bio
confidence: Verified
note: Same manager handle as Creator 1; do not assume same deal terms
```

### 2.4 City Entity
```yaml
entity_id: place:nagpur
type: City
name: Nagpur
confidence: Likely
evidence: [roster Nagpur]
exact_address: UNKNOWN_NEVER_COLLECT
note: Himalayan balcony / travel content in posts is travel, NOT proof of residence
```

### 2.5 Own Brand / Product Entities (Self-promotion, NOT third-party paid)
```yaml
- entity_id: product:codvyn_in
  type: OwnWebsite
  relationship_to_creator: OWN
  evidence: Instagram profile website https://codvyn.in
- entity_id: product:codvy_course
  type: OwnCourse
  relationship_to_creator: OWN_PROMOTION
  evidence: 2025-12-29 reel - 30-day Web Dev Challenge, Codvy platform, comment 2026 CTA
- entity_id: product:tweetytweets
  type: OwnTool
  relationship_to_creator: OWN
  evidence: 2026-10-01 / 2026-10-21 posts - TweetyTweets X automation, own tool demo
- entity_id: product:codvyn_community
  type: OwnCommunity
  relationship_to_creator: OWN
  evidence: WhatsApp channel / Telegram channel Codeyn mentions in content; GC community mention 2026-02-04
```

### 2.6 Third-Party Tool / Brand Entities in Last 30 - B = Likely (full demo, no disclosure), NOT Verified Paid
```yaml
- entity_id: brand:munder_difflin_app
  type: Brand
  post: 2026-11-25
  classification: B_Likely
- entity_id: brand:oracle_cloud
  type: Brand
  post: 2026-11-17
  classification: B_Likely
- entity_id: brand:microsoft_skillopt
  type: Brand
  post: 2026-11-15
  classification: B_Likely
- entity_id: brand:liquid_glass_library
  type: Brand
  post: 2026-11-13
  classification: B_Likely
- entity_id: brand:dipsy_casa
  type: Brand
  post: 2026-11-09
  classification: B_Likely
  note: Premium / Pro plan price shown in demo
- entity_id: brand:argo_atlas_andor_atlas
  type: Brand
  post: 2026-11-04
  classification: B_Likely
  note: Narrative says ARGO ATLAS, core insight says ANDOR ATLAS - name spelling conflict, keep both strings
- entity_id: brand:the_rundown
  type: Brand
  post: 2026-11-03
  classification: B_Likely
- entity_id: brand:concat_capcut_alternative
  type: Brand
  post: 2026-10-28
  classification: B_Likely
- entity_id: brand:cloudflare_security_auditor
  type: Brand
  post: 2026-10-27
  classification: B_Likely
- entity_id: brand:nebius_nvidia_hackathon
  type: Brand
  post: 2026-10-23
  classification: B_Likely
- entity_id: brand:tech_domain_hacktoberfest_mlh
  type: Brand
  post: 2026-10-19
  classification: B_Likely
  note: Promo code shown is Hacktoberfest/MLH public offer, NOT creator's own brand code - do not upgrade to A
- entity_id: brand:vizlearn
  type: Brand
  post: 2026-10-16
  classification: B_Likely
- entity_id: brand:rea_reverse_engineer_anything
  type: Brand
  post: 2026-10-14
  classification: B_Likely
- entity_id: brand:omnidimension_tshirtwala
  type: Brand
  post: 2026-10-06
  classification: B_Likely
  note: Coupon TSHIRT30 shown as part of demo story, NOT creator's own code - do not upgrade to A
```

### 2.7 Historical Brand Entities (Outside Last 30)
```yaml
- entity_id: brand:lovable
  type: Brand
  post: 2025-12-23
  classification: A_Verified_Paid_by_task_rule
  evidence: Promo-code distribution - LIKE AND COMMENT FOR PROMO CODE, Lovable Pro free 2 months
  caveat: No #ad / paid-partnership label seen in content summary; A follows task rule promo-code = A
- entity_id: brand:skilluprise
  type: Brand
  post: 2025-12-14
  classification: B_Likely_Historical
  evidence: Full demo, pricing tiers shown, comment-for-link CTA, no disclosure seen
- entity_id: brand:cursor
  type: Brand
  post: 2026-08-12
  classification: B_Likely_Historical
  evidence: Full demo, Cursor India Only plan price shown, comment Cursor for link, no disclosure seen
- entity_id: brand:higgsfield_seedance
  type: Brand
  post: 2026-04-03
  classification: B_Likely_Historical
  evidence: Sale / discount pitch, 70% off tiers shown, comment-for-link, no disclosure seen
- entity_id: brand:nimrobo_lovable
  type: Brand
  post: 2026-01-14
  classification: B_Likely_Historical
  evidence: Full tutorial using Nimrobo + Lovable, comment Nimrobo for prompt, no disclosure seen
```

## 3. Triples (Subject - Predicate - Object)

- Codvyn - has_instagram_handle - @codvyn | Verified | Instagram profile | 2026-11-28
- Codvyn - has_youtube_handle - @codvyn | Likely | Roster URL | 2026-11-16
- Codvyn - roster_type - Exclusive | Verified | roster | 2026-11-16
- Codvyn - roster_team - CAP | Verified | roster | 2026-11-16
- Codvyn - roster_city - Nagpur | Likely | roster only | 2026-11-16
- Codvyn - managed_by - @opraah.in | Verified | Instagram bio | 2026-11-28
- Codvyn - public_biz_email - business.codvyn@gmail.com | Verified | Instagram bio | 2026-11-28
- Codvyn - talks_about - coding / tech / AI | Verified | Instagram bio + content | 2026-11-28
- Codvyn - speaks - Hindi + English | Verified | Content narratives | 2026-11-28
- Codvyn - promoted_with_promo_code - Lovable | A_by_task_rule | Content search 2025-12-23 post | 2025-12-23
- Codvyn - likely_demoed_without_disclosure - Oracle / Microsoft SkillOpt / Liquid Glass / dipsy.casa / Argo Atlas / The Rundown / Concat / Cloudflare / Nebius x NVIDIA / VizLearn / REA / OmniDimension / Munder Difflin / .tech | B_Likely | Last 30 fetch narratives | 2026-10-01 to 2026-11-25
- Codvyn - owns - codvyn.in / Codvy course / TweetyTweets | Likely | Profile + content | 2026-11-28
- Codvyn - real_name - UNKNOWN | Unknown | No public source | 2026-11-28
- Codvyn - age_dob_pronouns - UNKNOWN | Unknown | Not publicly stated | 2026-11-28

## 4. JSON (machine-readable)

```json
{
  "creator_id": "creator_104_codvyn",
  "name": "Codvyn",
  "real_name": "UNKNOWN",
  "handles": {"instagram": "@codvyn", "youtube": "@codvyn", "twitter_x": "UNKNOWN", "tiktok": "UNKNOWN"},
  "roster": {"type": "Exclusive", "team": "CAP", "location_roster": "Nagpur", "instagram_followers_roster_2026_11_16": 261048, "youtube_subscribers_roster_2026_11_16": 378},
  "current_metrics_2026_11_28": {"instagram_followers": 260000, "instagram_following": 81, "instagram_posts": 270, "instagram_verified": true, "youtube_subscribers_current": "UNKNOWN"},
  "manager": "@opraah.in",
  "public_biz_email": "business.codvyn@gmail.com",
  "public_website": "https://codvyn.in",
  "categories": ["Tech", "Coding", "AI", "Education", "Career", "AI Tools", "Programming"],
  "tags": ["coding", "tech", "AI", "programming", "AI tools", "web development", "DSA", "career", "internships", "automation"],
  "languages": ["Hindi", "English"],
  "city": {"value": "Nagpur", "confidence": "Likely", "source": "roster only"},
  "age_dob_pronouns": "UNKNOWN_NOT_PUBLICLY_STATED",
  "last30_instagram": {"A_Verified_Paid": 0, "B_Likely": 14, "C_Not_Sponsored": 16, "total": 30, "match": true},
  "historical_paid": [{"brand": "Lovable", "date": "2025-12-23", "url": "https://www.instagram.com/reel/DSk-6_Ok0g-/", "type": "A_promo_code_by_task_rule"}],
  "historical_likely": ["Skilluprise 2025-12-14", "Cursor 2026-08-12", "Higgsfield Seedance 2026-04-03", "Nimrobo+Lovable 2026-01-14"],
  "youtube_paid": {"found": 0, "confidence": "Partial - web search only, full YT 30 descriptions not scraped"},
  "brand_safety": "High Risk - piracy + trial-loophole + promo-code complaints, see Section 6"
}
```

## 4D. Last 30 Instagram - DATE | URL | BRAND | TYPE (A/B/C)

Classification rule used: A = #ad / paid partnership / sponsored / creator's own use code seen. B = full single-brand/product demo or walkthrough + comment-for-link CTA, no disclosure seen in fetch narrative. C = own content / meme / news explainer / multi-brand list / multi-tool list / own tool / general education, no single commercial brand demo. Captions were NOT in fetch (narratives used as proxy) - see Section 7 PARTIAL.

| DATE | URL | BRAND | TYPE |
|---|---|---|---|
| 2026-11-25 | https://www.instagram.com/reel/DgKj9JrT8bR/ | Munder Difflin | B |
| 2026-11-25 | https://www.instagram.com/reel/DgKEMbvTXzp/ | Working Nomads / We Work Remotely / Wellfound - MULTI | C |
| 2026-11-20 | https://www.instagram.com/reel/Df9noWUq2Kb/ | Gmail - feature tutorial | C |
| 2026-11-19 | https://www.instagram.com/reel/Df7KSxuT4us/ | Claude - meme | C |
| 2026-11-17 | https://www.instagram.com/reel/Df18YVHPu58/ | Oracle Cloud | B |
| 2026-11-15 | https://www.instagram.com/reel/DfxR5OEqpB5/ | Microsoft SkillOpt | B |
| 2026-11-14 | https://www.instagram.com/p/Dfuozb7CsWy/ | OWN - 93 AI Projects roadmap | C |
| 2026-11-13 | https://www.instagram.com/reel/Dfr_Pe5KT6w/ | Liquid Glass | B |
| 2026-11-09 | https://www.instagram.com/reel/DfhUJisq4pR/ | System Design GitHub repo - open resource | C |
| 2026-11-09 | https://www.instagram.com/p/DfhQg8bCv0H/ | dipsy.casa - Premium UI library | B |
| 2026-11-04 | https://www.instagram.com/reel/DfTruZGTKI3/ | Argo Atlas / Andor Atlas | B |
| 2026-11-03 | https://www.instagram.com/reel/DfR1PhCKvR4/ | The Rundown | B |
| 2026-10-31 | https://www.instagram.com/reel/DfJZ3R_Kb3z/ | China AI stocks - news explainer | C |
| 2026-10-30 | https://www.instagram.com/reel/DfIDOvQq_yq/ | NONE - AI meme | C |
| 2026-10-29 | https://www.instagram.com/p/DfFEPJhKlel/ | Claude - meme | C |
| 2026-10-28 | https://www.instagram.com/reel/DfCet-nqD7D/ | Concat - CapCut alternative | B |
| 2026-10-27 | https://www.instagram.com/reel/De_ym2SKHjZ/ | Cloudflare Security Auditor | B |
| 2026-10-23 | https://www.instagram.com/reel/De1lx41K7vg/ | Nebius x NVIDIA Hackathon | B |
| 2026-10-21 | https://www.instagram.com/p/DewY1L7ioDD/ | OWN - TweetyTweets X Automation | C |
| 2026-10-19 | https://www.instagram.com/reel/DerSd05q4jD/ | .tech / Hacktoberfest / MLH | B |
| 2026-10-16 | https://www.instagram.com/reel/DejdRZLqqnG/ | VizLearn | B |
| 2026-10-14 | https://www.instagram.com/p/DeeOJaPCuPJ/ | REA - Reverse Engineer Anything | B |
| 2026-10-11 | https://www.instagram.com/reel/DeWpea-qKOs/ | AnyPS5 / GTA VI - news explainer | C |
| 2026-10-09 | https://www.instagram.com/reel/DeRxL49K0Q2/ | Claude - meme / pier | C |
| 2026-10-07 | https://www.instagram.com/p/DeMG4ICKNeP/ | Remote Job Platforms - MULTI list | C |
| 2026-10-06 | https://www.instagram.com/reel/DeJ7hFRqj1Y/ | OmniDimension / TshirtWala | B |
| 2026-10-04 | https://www.instagram.com/reel/DeEtAFzq8b0/ | Cloudflare / Neon / Clerk / Resend / R2 - MULTI | C |
| 2026-10-03 | https://www.instagram.com/p/DeChE4DChaA/ | 100+ AI Agents GitHub - MULTI | C |
| 2026-10-01 | https://www.instagram.com/reel/Dd9M-h3qxrb/ | OWN - TweetyTweets | C |
| 2026-10-01 | https://www.instagram.com/reel/Dd9MSxQKLLS/ | OWN - TweetyTweets | C |

Counts: A = 0, B = 14, C = 16, Total = 30, Match = YES.

Historical Paid (outside Last 30):
- 2025-12-23 | https://www.instagram.com/reel/DSk-6_Ok0g-/ | Lovable | A_promo_code_by_task_rule
Historical Likely (outside Last 30, no disclosure seen):
- 2025-12-14 | https://www.instagram.com/reel/DSO95lTiAl1/ | Skilluprise | B
- 2026-08-12 | https://www.instagram.com/reel/Db8GhovKpub/ | Cursor | B
- 2026-04-03 | https://www.instagram.com/reel/DWqNcWJCUL1/ | Higgsfield Seedance 2.0 | B
- 2026-01-14 | https://www.instagram.com/reel/DTdgo_6Csg1/ | Nimrobo + Lovable | B

YouTube Paid: 0 found via web search 2026-11-28. Full YouTube Last 30 descriptions NOT scraped - PARTIAL, see Section 7.

## 5. Content DNA - For Chatbot Retrieval

- Instagram: Screen-recorded tech-tool demos + carousels. Signature: "comment anything / comment [word] for link" DM funnel, "G**NDFAAD WEBSITE" series, free resources / PDFs / GitHub repos, AI tools, coding projects.
- Formats: Reels (desk setup, monitor demo, Hindi voiceover), carousels (black/yellow grid, cartoon avatar), memes (Claude / ChatGPT), own course promos (Codvy 30-day Web Dev Challenge, Codvyn.in).
- Topics in Last 30: AI agents, AI tools, cloud free tier, newsletters, hackathons, automation (TweetyTweets), DSA / system design, remote jobs, deployment tools.
- Audience: Indian CS students / freshers / early developers, Hindi + English. Evidence: career carousels (Get Your First Job, Internship Calendar), fresher advice, job platforms.
- Growth signals in content: 50k followers in 50 days claimed in 2026-01-06 post; 250k followers shown in 2026-09-13 highlight; profile 260k on 2026-11-28. Do NOT treat content claims as verified metrics - profile fetch is the verified metric.
- Engagement-bait pattern: Almost every post asks like + comment for a link / PDF / code via DM. This drives comments but also generates complaints about missing / invalid codes (see Lovable, .tech).

## 6. Brand Safety - Structured

```yaml
brand_safety: High_Risk
flags:
  - id: flag_001
    date: 2025-11-23
    url: https://www.instagram.com/reel/DRZoRmtin73/
    issue: Promotion of free movie streaming site, Bollywood/Hollywood movies in HD, comment-for-link distribution
    impact: HIGH - piracy, do not pitch for rights-holder / studio / OTT brands without legal review
  - id: flag_002
    date: 2025-12-16
    url: https://www.instagram.com/reel/DSS1Hv0ih4L/
    issue: Promotion of site offering free downloads of paid software/games (GTA V, Photoshop, CapCut, IDM cited in summary), advice to disable Defender / disconnect internet
    impact: HIGH - cracked software / piracy + unsafe install advice
  - id: flag_003
    date: 2026-10-14
    url: https://www.instagram.com/p/DeeOJaPCuPJ/
    issue: REA reverse-engineering tool promoted with examples Subway Surfers unlimited coins, Adobe / TradingView premium
    impact: HIGH - circumvention / piracy-adjacent, in Last 30
  - id: flag_004
    date: 2026-10-11
    url: https://www.instagram.com/reel/DeWpea-qKOs/
    issue: AnyPS5 PS5-to-PC porting / jailbreak explainer, GTA VI before official release framing
    impact: HIGH - console jailbreak / piracy-adjacent, review before gaming brands
  - id: flag_005
    date: multiple
    issue: Recurring vulgar Hindi slang in series name / narration (g**ndfaad) - e.g. G**NDFAAD WEBSITE series, 2026-10-16, 2025-11-23
    impact: Tone check for family / corporate / education brands
  - id: flag_006
    date: 2025-12-23
    url: https://www.instagram.com/reel/DSk-6_Ok0g-/
    issue: Lovable promo-code comments include invalid-code complaints and scam accusations in comment summary
    impact: Reputational / trust check - promo-code fulfilment risk, not proof creator scammed
  - id: flag_007
    date: 2026-06-04
    url: https://www.instagram.com/reel/DZKcf6XKGNQ/
    issue: Notion trial loophole - free trial workaround to run paid models, comment summary includes misleading / scam accusations
    impact: Trial-abuse framing, review for SaaS brands
  - id: flag_008
    date: 2026-01-06 and others
    issue: Growth / success claims in content (50k in 50 days, 20k followers in one month from prompts PDF) - unverified claims
    impact: Do not reuse claims in brand pitch without verification
controversies_found: NONE in news search - piracy flags are from creator's own posts via content_search, not news
apologies_found: NONE
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Real name | UNKNOWN | Bio + fetch_posts + content_search + web search Codvyn | No real name publicly stated. Do not invent. |
| Exact DOB / Age | UNKNOWN | Bio + posts + search | Not publicly stated. Do not infer from appearance. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated. Feedspot page lists Gender Male - REJECTED as third-party tracker label, not creator-stated. |
| Hometown / Current city verified | Likely Nagpur only | Roster + bio + content | Roster Nagpur, bio Country India only, no city in bio. Himalayan content is travel, not residence. |
| Education / College | UNKNOWN | Bio + search | No education stated. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated. |
| YouTube metrics | UNKNOWN except roster 378 | Roster + web search site:youtube.com codvyn | Web search returned unrelated coding channels, no verified Codvyn YT metrics. Do not use unrelated results. |
| YouTube Last 30 paid | PARTIAL | Web search codvyn #ad / paid partnership / sponsored - 0 relevant; YT search - no #ad | Full 30 YT descriptions not scraped. |
| Instagram full captions | PARTIAL | Fetch 50 - captions not in fetch, narratives used as proxy | Manual caption check needed to confirm no hidden #ad in Last 30. B classification is based on narrative + CTA, not full caption. |
| TikTok / Snapchat / X handles | UNKNOWN | Bio + search | X @codyyn appears in own demo as a profile used for automation, NOT verified as @codvyn X handle. Do not merge. No TikTok/Snapchat found. |
| Rates / Availability | UNKNOWN | Bio + descriptions | Only public biz email found. No rate card published. |
| Audience demographics | UNKNOWN | Profile + fetch | No age/gender/city split publicly available. |
| Awards / TV / Film | UNKNOWN | Web search | No award / TV / film found. Mark UNKNOWN, not zero. |
| CODVYN company @codv.yn | REJECTED - Different entity | Content search returned @codv.yn, 13 followers, web dev company promo | Different handle, different follower count, corporate promo content. Do NOT merge with @codvyn creator. |
| CODVYN / Codeclay Nagpur | REJECTED | Web search Codvyn Nagpur returned Codeclay / Nagpur businesses | No link to @codvyn creator proved. Do not merge. |
| Lovable paid terms | UNKNOWN | Content summary only | Promo-code distribution seen, no fee / affiliate terms disclosed publicly. Do not invent. |

**Rule:** If a fact is UNKNOWN, list what search was done and what false candidate was rejected. UNKNOWN without search log is not allowed.

## 8. Chatbot Q&A - Retrieval Examples

- Q: Who is Codvyn? A: Codvyn (@codvyn), Tech / Coding / AI creator, Exclusive, Team CAP, roster city Nagpur (Likely), managed by @opraah.in, 260k IG followers on 2026-11-28. Real name UNKNOWN.
- Q: Has Codvyn worked with any brand before? A: Last 30 IG: 0 Verified Paid, 14 Likely (full demos, no disclosure). Historical: Lovable 2025-12-23 with promo-code distribution (A by task rule, no #ad label seen). Historical Likely: Skilluprise, Cursor, Higgsfield, Nimrobo+Lovable.
- Q: What is his best content for a tech brand? A: Screen-recorded single-tool demos with comment-for-link funnel - e.g. Oracle, Cloudflare, Cursor-style demos - but brand safety review required first due to piracy flags.
- Q: Is he safe for a family / education brand? A: High Risk - review piracy posts (2025-11-23, 2025-12-16), REA 2026-10-14, AnyPS5 2026-10-11, plus vulgar slang series, before any pitch.
- Q: Where is he based? A: Nagpur - Likely, roster only, not independently corroborated in bio/posts.
- Q: How to contact? A: Public biz email in bio, plus managed by @opraah.in. Internal roster contact is internal only.
- Q: What does he post? A: Coding / tech / AI tool demos, AI projects, career / job resources, automation, in Hindi + English, with DM link funnel.

## 9. Audit + Counts

- Instagram fetch: Fetched = 50, Own = 50, Other = 0, Total checked (fetch) = 50, Match = YES.
- First 30 IG: A = 0, B = 14, C = 16, Total = 30, Match = YES.
- Historical: A = 1 (Lovable, promo-code, outside Last 30), B Historical = 4 (Skilluprise, Cursor, Higgsfield, Nimrobo+Lovable).
- YouTube paid sample: Checked = web search only, Paid = 0 found, Confidence = Partial.
- Creator collabs distinct in Instagram Last 30: 0 creator collabs found; brand demos are tool demos, not creator collabs.
- COUNT_MISMATCH_FLAG: NONE for IG counts. FLAG for YouTube Last 30 - PARTIAL, and Instagram full captions - PARTIAL.
- Changed counts: First run for this creator, no re-run. If second run differs, log both, do not overwrite.
- Missing / UNKNOWN list: See Section 7.
- MISSING_URL_TO_VERIFY: Full YouTube 30 descriptions, full Instagram captions for Last 30 B posts, Lovable deal terms, city verification with creator.

## 10. Sources

- Roster baseline 16 Nov 2026 - internal file: Exclusive, Team CAP, Nagpur, IG 261048, YT 378.
- Instagram profile fetched 28 Nov 2026 - Codvyn | Tech and AI, 260k followers, 81 following, 270 posts, verified, bio, business.codvyn@gmail.com, @opraah.in, https://codvyn.in, Country India.
- Instagram fetch 50 posts - 2024-01-01 to 2026-11-25, sorted creation_time DESC, first 30 used for Last 30 audit.
- Content search @codvyn - Lovable 2025-12-23, Skilluprise 2025-12-14, Cursor 2026-08-12, Higgsfield 2026-04-03, piracy posts 2025-11-23 / 2025-12-16, Notion trial 2026-06-04, Codvy challenge 2025-12-29, 50k milestone 2026-01-06.
- Web search - Codvyn Instagram / YouTube, Codvyn #ad / paid partnership / sponsored (0 relevant), Codvyn Lovable promo code, Feedspot / iqfluence - manager + bio corroboration, gender tracker label rejected.
- Web search - YT site:youtube.com codvyn - unrelated channels returned, rejected.

---
# END OF FILE - This file is the single source of truth for Creator 104 for chatbot ingestion.
