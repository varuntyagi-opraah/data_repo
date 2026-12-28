---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 105
# File format: Markdown + YAML frontmatter + Triples + JSON. Designed for RAG / chatbot ingestion.
# Rule: UNKNOWN = searched, not found, or found candidate REJECTED as different person. Never invented.
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_105_garvit_arora
id: creator_105_garvit_arora
type: creator
name: Garvit Arora
stage_names: []
handles:
  instagram: "@garvitaroraa"
  youtube: UNKNOWN
  twitter_x: UNKNOWN
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: OpenAI
  location_roster: Ahmedabad
  instagram_followers_roster_2026_11_16: 31554
  youtube_subscribers_roster: UNKNOWN
  management: UNKNOWN
  dedup_status: NO_OVERLAP_IN_NON_EXCLUSIVE
  dedup_checked: 2026-11-28
current_metrics_checked_2026_11_28:
  instagram_followers: 31000
  instagram_following: 370
  instagram_posts: 78
  instagram_bio: "what if~for once i was a poem . ahm | alwar dm/mail for collabs/ PRs - garvittaroraa@gmail.com"
  youtube_subscribers: UNKNOWN
confidence_policy: "Verified = roster or own post/profile. Likely = bio + content + roster agree, or full brand demo with no disclosure found. Unknown = searched, no verified source, or candidate rejected as different person."
team_note: "Roster team label is 'OpenAI'. This is a roster team label only. No evidence found that the creator works for OpenAI Inc. Do NOT claim OpenAI employment."
---

# Creator 105 - Garvit Arora - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_105_garvit_arora | Verified | roster | 2026-11-16 |
| real_name | Garvit Arora | Verified | roster + Instagram profile @garvitaroraa | 2026-11-28 |
| instagram_handle | @garvitaroraa | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | UNKNOWN | Unknown | Roster YT blank + web search found no verified channel | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | OpenAI (roster team label only, NOT OpenAI Inc. employment) | Verified | roster | 2026-11-16 |
| current_city | Ahmedabad (roster) / Alwar (bio) - BOTH mentioned, not resolved to one | Likely | Roster Ahmedabad + bio "ahm | alwar" | 2026-11-28 |
| hometown | UNKNOWN | Unknown | Bio gives ahm | alwar, but hometown != current city, no hometown stated | 2026-11-28 |
| age_dob | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| languages | Hindi + English / Hinglish | Likely | Hindi songs + English on-screen text + Hinglish captions in content | 2026-11-28 |
| primary_category | Fashion / Lifestyle | Likely | Content: menswear, ethnic wear, modelling, aesthetic reels | 2026-11-28 |
| secondary_categories | Modelling, Menswear, Ethnic Wear, Travel, Aesthetic / Poetic Reels | Likely | Content narratives | 2026-11-28 |
| manager | UNKNOWN | Unknown | No manager named in bio; bio says dm/mail for collabs/PRs | 2026-11-28 |
| public_biz_email | garvittaroraa@gmail.com | Verified | Public Instagram bio | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | Low - no flags in Last 30 | Likely | See Section 6 | 2026-11-28 |
| instagram_followers_roster | 31554 | Verified | roster | 2026-11-16 |
| instagram_followers_checked | 31000 | Verified | Instagram profile fetch | 2026-11-28 |

## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:garvit_arora_105
type: Creator
name: Garvit Arora
aliases: []
handles:
  instagram: garvitaroraa
  youtube: UNKNOWN
team_roster_label: OpenAI
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: garvitaroraa
  followers_2026_11_16: 31554
  followers_2026_11_28: 31000
  following_2026_11_28: 370
  posts_2026_11_28: 78
- entity_id: platform:youtube
  type: Platform
  handle: UNKNOWN
  subscribers: UNKNOWN
```

### 2.3 City Entities - BOTH MENTIONED
```yaml
entity_id: place:ahmedabad_vs_alwar
type: CityMention
roster_value: Ahmedabad
bio_value: "ahm | alwar"
confidence: Likely_both_mentioned_not_resolved
exact_address: UNKNOWN_NEVER_COLLECT
action: Do NOT use either as Verified single base for shoot planning without creator confirmation
```

### 2.4 Brand Entities - LIKELY (B), NO VERIFIED PAID (A) FOUND
```yaml
- entity_id: brand:rare_rabbit
  type: Brand
  product: Rare Rabbit menswear / (BLACK) FRIDAY SALE
  collab_type: B_LIKELY_INTEGRATION
  evidence: Full sale promo, 2 looks, 50% off + extra 7% prepaid, Nov 25-30, RARE.IN end card, tagged @rarerabbit_in in content_search
  platform: Instagram
  date: 2026-11-24
  disclosure_found: NONE - no #ad / paid partnership / sponsored / use code in available data
  confidence: Likely, not Verified paid
- entity_id: brand:blue_buddha
  type: Brand
  product: Blue Buddha denims + shirt kurtas
  collab_type: B_LIKELY_INTEGRATION_HISTORICAL
  evidence: Denim reel 2026-11-11 coauthored @bebluebuddha, 3 fits Dakota/Soho/Ollie; kurta reel 2026-11-03, 5 shirt kurtas, NEW ARRIVALS end card
  platform: Instagram
  dates: 2026-11-11 and 2026-11-03
  disclosure_found: NONE in available data
  confidence: Likely, not Verified paid
- entity_id: brand:dabur_honey
  type: Brand
  product: Dabur Honey in kadha / home-remedy skit
  collab_type: B_LIKELY_INTEGRATION_HISTORICAL
  evidence: Hostel skit, ginger/cloves/tulsi + Dabur Honey drink served, tagged @daburhoneyofficial
  platform: Instagram
  date: 2026-11-03
  disclosure_found: NONE in available data
  confidence: Likely, B-VERIFY
- entity_id: brand:forest_hill_co
  type: Brand
  product: Forest Hill Co grooming
  collab_type: B_LIKELY_HISTORICAL
  evidence: Caption explicitly references collaboration with @foresthillco.in, 5 tips for men
  platform: Instagram
  date: 2025-11-20
  disclosure_found: Collaboration word only - NO #ad / paid partnership / sponsored / use code found, so NOT counted as A
  confidence: Likely, B-VERIFY
- entity_id: brand:avvatar_protein
  type: Brand
  product: AVVATAR Protein Wafer Bar
  collab_type: B_LIKELY_HISTORICAL
  evidence: Full demo, empty whey tub to AVVATAR bar, CTA Get Yours Now, tagged @avvatarindia, commenters perceived sponsorship
  platform: Instagram
  date: 2025-08-01
  disclosure_found: NONE in available data
  confidence: Likely, B-VERIFY
- entity_id: brand:bla_bla_blu
  type: Brand
  product: Bla Bla Blu fragrance
  collab_type: B_LIKELY_HISTORICAL_THIN
  evidence: Tagged @blabliblu.official, product-focused cinematic reel
  platform: Instagram
  date: 2025-09-06
  confidence: Likely, thin evidence - B-VERIFY
- entity_id: brand:defend_defi100
  type: Brand
  product: DEFEND / DEFI100 / DEFK100 tees
  collab_type: B_LIKELY_HISTORICAL_THIN
  evidence: 6-slide carousel, logo tees prominent, brand showcase framing
  platform: Instagram
  date: 2026-04-22
  confidence: Likely, thin evidence - B-VERIFY
```

### 2.5 Organic / Endorsement Entities - NOT Paid
```yaml
- entity_id: product:coca_cola_zero_sugar
  type: Product
  mention_type: ORGANIC_ENDORSEMENT_VISIBLE
  evidence: 2026-01-22 reel, holding Coca-Cola Zero Sugar bottle, caption "my endless love for @cocacola @cocacola_india"
  paid: false - NOT full demo, no disclosure, do NOT count as B
- entity_id: product:amitera_tote
  type: Product
  mention_type: ORGANIC_VISIBLE_SINGLE_SLIDE
  evidence: 2026-02-10 carousel, one slide AMITERA tote bag
  paid: false
- entity_id: product:polo_ralph_lauren_logo
  type: Product
  mention_type: ORGANIC_VISIBLE_CLOTHING
  evidence: Polo player logo on shirts in Last 30 reels, no brand demo
  paid: false
- entity_id: org:viral_hub_media
  type: Platform / Agency affiliation
  handle: "@viralhub.media"
  evidence: 2025-08-18 welcome graphic "OUR NEW CREATOR" @GARVITARORAA
  relationship: Affiliation signal only, NOT Verified manager
  confidence: Likely
- entity_id: person:mahak_arora
  type: Person - Sister (in content)
  handle: "@mahak_arora._"
  evidence: Coauthor on 2026-11-12 sister reel, on-screen text sister, tagged in highlights
  confidence: Likely - sister in content, do NOT infer other family facts
- entity_id: person:aman_rewaria
  type: Person - Photographer collab
  handle: "@aman.picturesin"
  evidence: Coauthor on 2026-11-15 UNTOLD carousel
  confidence: Verified coauthor in fetch
```

### 2.6 REJECTED Candidate - DIFFERENT Garvit Arora - DO NOT MERGE
```yaml
rejected_entity: designer_garvit_arora_daga_label
why_rejected: Different handle, different city, different content
handles_rejected: ["@garrvit.arora", "@garvitofficial"]
brands_rejected: [DAGA LABEL, Divyansh & Garvit India, Karmacode]
evidence_rejected: Web search shows Delhi menswear designer, brother Divyansh Arora, Forbes-style press, @garvitofficial
our_creator: "@garvitaroraa, Ahmedabad/Alwar, 31K, fashion/lifestyle reels, no DAGA LABEL"
action: NEVER attribute DAGA LABEL / Divyansh & Garvit India / Arijit Singh costume work to Creator 105
```

## 3. Triples - Knowledge Graph

```text
creator:garvit_arora_105 | HAS_INSTAGRAM | @garvitaroraa | Verified | Instagram profile | 2026-11-28
creator:garvit_arora_105 | HAS_YOUTUBE | UNKNOWN | Unknown | Roster blank + search no verified channel | 2026-11-28
creator:garvit_arora_105 | BELONGS_TO_TEAM | OpenAI_roster_label_only | Verified | Roster | 2026-11-16
creator:garvit_arora_105 | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:garvit_arora_105 | HAS_LOCATION_MENTION | Ahmedabad | Likely | Roster | 2026-11-16
creator:garvit_arora_105 | HAS_LOCATION_MENTION | Alwar | Likely | Bio ahm | alwar | 2026-11-28
creator:garvit_arora_105 | HAS_PUBLIC_BIZ_EMAIL | garvittaroraa@gmail.com | Verified | Public bio | 2026-11-28
creator:garvit_arora_105 | CREATES_CATEGORY | Fashion | Likely | Content | 2026-11-28
creator:garvit_arora_105 | CREATES_CATEGORY | Lifestyle | Likely | Content | 2026-11-28
creator:garvit_arora_105 | CREATES_FORMAT | Instagram Reels | Verified | Fetch 50, reels dominant | 2026-11-28
creator:garvit_arora_105 | CREATES_FORMAT | Fashion / Ethnic-wear transition reel | Verified | Content | 2026-11-28
creator:garvit_arora_105 | HAS_LIKELY_BRAND_INTEGRATION | brand:rare_rabbit | Likely | Full sale demo 2026-11-24, no #ad found | 2026-11-24
creator:garvit_arora_105 | HAS_LIKELY_BRAND_INTEGRATION | brand:blue_buddha | Likely | Denim + kurta demos Nov 2026, no #ad found | 2026-11-11
creator:garvit_arora_105 | HAS_LIKELY_BRAND_INTEGRATION | brand:dabur_honey | Likely | Kadha skit 2026-11-03, tagged, no #ad found | 2026-11-03
creator:garvit_arora_105 | HAS_LIKELY_BRAND_INTEGRATION | brand:forest_hill_co | Likely | Caption collaboration 2025-11-20, no #ad token | 2025-11-20
creator:garvit_arora_105 | HAS_LIKELY_BRAND_INTEGRATION | brand:avvatar_protein | Likely | Full demo + CTA 2025-08-01, no #ad found | 2025-08-01
creator:garvit_arora_105 | HAS_VERIFIED_PAID_BRAND_DEAL | NONE_FOUND | Unknown | No #ad / paid partnership / sponsored / use code in Last 30 + searches | 2026-11-28
creator:garvit_arora_105 | HAS_ORGANIC_MENTION | product:coca_cola_zero_sugar | Verified | Holding bottle 2026-01-22, NOT paid | 2026-01-22
creator:garvit_arora_105 | IS_NOT | designer_garvit_arora_daga_label | Verified | Different handle/city/content, rejected candidate | 2026-11-28
creator:garvit_arora_105 | HAS_BRAND_SAFETY_FLAG | NONE_IN_LAST30 | Likely | See Section 6 | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_105_garvit_arora",
  "name": "Garvit Arora",
  "handles": {"instagram": "garvitaroraa", "youtube": "UNKNOWN", "twitter_x": "UNKNOWN", "tiktok": "UNKNOWN"},
  "team": "OpenAI",
  "team_note": "Roster team label only, NOT OpenAI Inc. employment",
  "roster_type": "Exclusive",
  "roster_location": "Ahmedabad",
  "bio_location": "ahm | alwar",
  "city": {"value": "Ahmedabad_or_Alwar_both_mentioned", "confidence": "Likely"},
  "categories": ["Fashion", "Lifestyle", "Modelling", "Menswear", "Ethnic Wear"],
  "tags": ["fashion", "lifestyle", "menswear", "ethnic-wear", "modelling", "aesthetic-reels", "poetic-reels", "transition-reels"],
  "instagram_followers_roster_2026_11_16": 31554,
  "instagram_followers_checked_2026_11_28": 31000,
  "instagram_posts_checked": 78,
  "public_biz_email": "garvittaroraa@gmail.com",
  "verified_paid_last30": [],
  "likely_brand_last30": ["Rare Rabbit"],
  "likely_brand_historical": ["Blue Buddha", "Dabur Honey", "Forest Hill Co", "AVVATAR Protein", "Bla Bla Blu", "DEFEND"],
  "verified_paid_count_last30": 0,
  "likely_count_last30": 1,
  "not_sponsored_count_last30": 29,
  "brand_safety": "Low_no_flags_in_last30",
  "unknown_fields": ["exact_dob", "age", "pronouns", "hometown", "manager", "youtube", "rates", "audience_demographics"]
}
```

## 4. LAST 30 COLLABORATIONS - Full Audit

### 4A. Definition - 3 layers
- Layer A - PAID BRAND COLLAB: Disclosure like #ad, paid partnership, sponsored, use code. Verified paid.
- Layer B - LIKELY BRAND INTEGRATION: Full product demo / instructional, but NO disclosure found in available data. Mark B-VERIFY, do NOT count as A.
- Layer C - NOT SPONSORED: Organic, personal, fashion showcase without brand demo, creator collab, photographer tag.

### 4B. Layer A + B - Paid / Likely - History + Last 30
| Date | Platform | Brand | Title / Evidence | Type | Disclosure |
|---|---|---|---|---|---|
| 2026-11-24 | Instagram | Rare Rabbit | (BLACK) FRIDAY SALE, 2 looks, 50% + 7% prepaid, Nov 25-30, RARE.IN | B - LIKELY, in Last 30 | NONE FOUND |
| 2026-11-11 | Instagram | Blue Buddha | Denims to live in, Dakota/Soho/Ollie, coauthor @bebluebuddha | B - LIKELY, Historical - just outside Last 30 (31st non-highlight) | NONE FOUND |
| 2026-11-03 | Instagram | Blue Buddha | Shirt kurtas, 5 variations, NEW ARRIVALS | B - LIKELY, Historical | NONE FOUND |
| 2026-11-03 | Instagram | Dabur Honey | Hostel kadha skit, Dabur Honey drink | B - LIKELY, Historical | NONE FOUND |
| 2025-11-20 | Instagram | Forest Hill Co | 5 tips, caption collaboration @foresthillco.in | B - LIKELY, Historical | Collaboration word only, NO #ad token |
| 2025-08-01 | Instagram | AVVATAR Protein | Protein Wafer Bar demo, Get Yours Now | B - LIKELY, Historical | NONE FOUND |
| 2025-09-06 | Instagram | Bla Bla Blu | Fragrance cinematic reel, tagged | B - LIKELY, Historical, thin | NONE FOUND |
| 2026-04-22 | Instagram | DEFEND | Logo tees carousel | B - LIKELY, Historical, thin | NONE FOUND |

**Note:** No A - Verified Paid found. B posts are NOT counted as A. Historical B posts are listed so they are not missed. Last 30 Instagram alone shows 0 A, 1 B.

### 4C. Layer A/B/C - Last 30 Instagram - DATE | URL | BRAND | TYPE
**Method:** fetch_posts @garvitaroraa, INSTAGRAM, limit 50, since 2024-01-01, sorted creation_time DESC. Excluded Highlights (15) from Last 30, as in Creator 1/2. First 30 non-highlight = 2026-11-25 to 2026-11-12. Regex / narrative check for #ad, paid partnership, sponsored, use code, full demo.
**Result for first 30:** A = 0, B = 1, C = 29, Total = 30, Match = YES.
**Confidence:** Likely, not Verified, because full captions empty in fetch for most posts, check on narratives + view_posts for Rare Rabbit + Blue Buddha.

- 2026-11-25 | https://www.instagram.com/reel/DgKvzpaNCFT/ | NONE FOUND | C
- 2026-11-25 | https://www.instagram.com/p/DgI7m5cDjGD/ | NONE FOUND | C - modelling portfolio, photographer tag
- 2026-11-24 | https://www.instagram.com/reel/DgHwLmjOJYR/ | NONE FOUND | C
- 2026-11-24 | https://www.instagram.com/reel/DgHwFROOV2B/ | NONE FOUND | C
- 2026-11-24 | https://www.instagram.com/reel/DgHZeyguG1X/ | Rare Rabbit | B - LIKELY, full sale demo, no #ad found
- 2026-11-21 | https://www.instagram.com/reel/Df_mPlhtCdV/ | NONE FOUND | C - Polo logo visible, organic
- 2026-11-20 | https://www.instagram.com/p/Df9VXfPmlmJ/ | NONE FOUND | C - family brothers carousel
- 2026-11-20 | https://www.instagram.com/reel/Df9JGmwuhHU/ | NONE FOUND | C
- 2026-11-19 | https://www.instagram.com/reel/Df7cyxVtNmU/ | NONE FOUND | C
- 2026-11-18 | https://www.instagram.com/reel/Df49qFVt4sG/ | NONE FOUND | C
- 2026-11-18 | https://www.instagram.com/reel/Df48uO5tUSX/ | NONE FOUND | C
- 2026-11-18 | https://www.instagram.com/reel/Df3-L00ux60/ | NONE FOUND | C
- 2026-11-17 | https://www.instagram.com/reel/Df2F1HbNP7k/ | NONE FOUND | C
- 2026-11-16 | https://www.instagram.com/reel/DfzxMvNNFqx/ | NONE FOUND | C
- 2026-11-16 | https://www.instagram.com/reel/DfzjY3AtdMO/ | NONE FOUND | C
- 2026-11-16 | https://www.instagram.com/reel/DfzQSz5zmgx/ | NONE FOUND | C
- 2026-11-16 | https://www.instagram.com/reel/DfyP_8KKIW-/ | NONE FOUND | C - blindfold still, poetic
- 2026-11-15 | https://www.instagram.com/reel/DfxIZ_VtXe6/ | NONE FOUND | C
- 2026-11-15 | https://www.instagram.com/reel/Dfw-9OMtUq-/ | NONE FOUND | C
- 2026-11-15 | https://www.instagram.com/reel/Dfw-P8etL19/ | NONE FOUND | C
- 2026-11-15 | https://www.instagram.com/p/Dfw4pyRjYHb/ | NONE FOUND | C - UNTOLD, coauthor Aman Rewaria photographer
- 2026-11-14 | https://www.instagram.com/reel/Dfuf-MwNK5W/ | NONE FOUND | C
- 2026-11-14 | https://www.instagram.com/reel/DftgCk9tj60/ | NONE FOUND | C
- 2026-11-14 | https://www.instagram.com/reel/DftPtBONSJk/ | NONE FOUND | C
- 2026-11-13 | https://www.instagram.com/reel/DfrsqdUNsX-/ | NONE FOUND | C
- 2026-11-13 | https://www.instagram.com/reel/DfrajI6txGM/ | NONE FOUND | C
- 2026-11-13 | https://www.instagram.com/reel/Dfq5UsON4zX/ | NONE FOUND | C
- 2026-11-13 | https://www.instagram.com/reel/Dfp9wNCuKKl/ | NONE FOUND | C
- 2026-11-13 | https://www.instagram.com/reel/Dfp8nXEuwvz/ | NONE FOUND | C
- 2026-11-12 | https://www.instagram.com/reel/Dfodwm6OM1b/ | NONE FOUND | C

**Extra rows 31-35 non-highlight, also checked:**
- 2026-11-11 Blue Buddha denim B, 2026-11-11 other C, 2026-11-10 C, 2026-11-09 C, plus 15 Highlights C (no brand demo in highlight captions).
- Full fetch 50: A = 0, B = 2, C = 48, Total = 50, Match = YES. Non-highlight 35: A = 0, B = 2, C = 33, Total = 35, Match = YES.

### 4D. Layer A - YouTube Last 30 - UNKNOWN / PARTIAL
**Method:** Roster YT blank. Web search "garvitaroraa YouTube", "Garvit Arora garvitaroraa YouTube", content_search.
**Result:** No verified YouTube channel found. No YT #ad found. Do NOT invent a YT handle.
**YT #ad:** NONE FOUND - because no verified YT channel to audit.

### 4E. Brand History Summary for Pitching
- Past LIKELY: Rare Rabbit (Nov 2026, sale promo), Blue Buddha (Nov 2026, denim + kurtas, coauthored), Dabur Honey (Nov 2026, skit integration), Forest Hill (Nov 2025, caption collab), AVVATAR (Aug 2025, protein bar demo).
- No Verified Paid (A) to cite as paid proof. Pitch B posts as "likely integration, verify terms / disclosure before citing as paid".
- Competitor conflict: Check Rare Rabbit / Blue Buddha exclusivity before pitching direct menswear / denim competitors. Check Dabur Honey / Forest Hill / AVVATAR terms before pitching direct competitors.
- Strength: Menswear + ethnic wear + denim + grooming + food/home-remedy skit - good fit for fashion, grooming, FMCG skit integrations.

## 5. Content DNA - For Chatbot Retrieval

- Instagram: Fashion + lifestyle + poetic / aesthetic self-presentation. Signature: selfie reels in classroom/office, lip-sync to Hindi romantic songs, ethnic-wear transitions (kurta to sherwani), "what if~for once i was a poem" bio tone, blindfold / UNTOLD cinematic carousel, sister reel, family brothers carousel.
- Formats: Reels dominant, carousels for modelling portfolio / editorial, Highlights for family.
- Posting: Dense Nov 2026 - 35 non-highlight posts in fetch window Nov 9-25, plus earlier brand-pitch reels Aug 2025 ("Brands this is your sign to collab", dashboard view claims 3.0M / 6.2M / 6.6M - creator-claimed, NOT verified).
- Audience: Likely young fashion / lifestyle audience, Hindi + English. No verified demographics.
- Top engagement in fetch sample: Sister reel 2026-11-12 - 4200 likes, 31 comments (in fetch, like_count partial). Other likes mostly not returned in fetch - do NOT invent totals.

## 6. Brand Safety - Structured

```yaml
brand_safety: Low_no_flags_in_last30
flags:
  - id: flag_001
    date: 2026-11-15
    url: https://www.instagram.com/p/Dfw4pyRjYHb/
    issue: UNTOLD carousel - blindfolded, burning newspaper, moody/poetic imagery
    impact: Low - symbolic / artistic, no violence shown in narrative, review if brand needs ultra-light tone
  - id: flag_002
    date: 2026-11-14
    url: https://www.instagram.com/reel/DftgCk9tj60/
    issue: Audio trend "called ugly inside/outside" - self-confidence punchline
    impact: Low - playful, no hate, no target
controversies_found: NONE in web search
apologies_found: NONE
disclosure_risk: MEDIUM - B posts have full brand demos with no #ad / paid partnership found in available data. Verify disclosure + paid terms before citing as paid, and before re-running similar integrations.
minor_note: No minor status stated. Do NOT assume age. Do NOT label as minor or adult.
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Exact DOB / Age | UNKNOWN | Bio + posts + web search Garvit Arora garvitaroraa | Not publicly stated. Do not infer from appearance. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated. Do not assume. |
| Hometown | UNKNOWN | Bio ahm \| alwar + roster Ahmedabad | Bio lists two cities, roster one - hometown != current city, no hometown stated. |
| Current city single | UNKNOWN - both mentioned | Roster + bio + content | Roster Ahmedabad, bio ahm \| alwar, one post says based in Alwar. Conflict, needs creator confirmation. |
| Education / College | UNKNOWN | Bio + content + search | No education stated. Other Garvit Arora student pages are different people. REJECTED. |
| Manager | UNKNOWN | Bio + search | Bio says dm/mail for collabs/PRs, no manager named. Viral Hub welcome is affiliation, not manager proof. |
| YouTube | UNKNOWN | Roster blank + web search garvitaroraa YouTube + content_search | No verified channel. Socialveins 112-follower page with @_garvit.aroraa / __wildmoments is mixed / different - REJECTED as not verified. |
| TikTok / Snapchat / X | UNKNOWN | Search + bio | No verified handles found. |
| Rates / Availability | UNKNOWN | Bio + descriptions | Only public email found. No rate card published. |
| Audience demographics | UNKNOWN | Fetch + trackers | No age/gender/city split available. |
| Awards / TV / Film | UNKNOWN | Web search | No award found for this creator. DAGA LABEL / Arijit Singh costume press is DIFFERENT Garvit - REJECTED, do not merge. |
| Instagram full captions | PARTIAL | Fetch + view_posts for Rare Rabbit + Blue Buddha | Captions empty for most in fetch. Narratives used as proxy. Manual caption check needed for A/B-VERIFY. |
| Paid terms for B posts | UNKNOWN | Narratives + view_posts | No fee, duration, exclusivity disclosed publicly. Do not invent. |
| Follower count discrepancy | CONFLICT - profile 31K vs content_search 36-37K | Profile fetch vs content_search | Use profile fetch 31K as Verified. Content_search follower counts may be stale / cached. |

**Rule:** If a fact is UNKNOWN, we MUST list what search was done and what false candidate was rejected. UNKNOWN without search log is not allowed.

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Garvit worked with any brand before? A: No Verified Paid (A) found. Likely integrations (B): Rare Rabbit Nov 2026, Blue Buddha Nov 2026, Dabur Honey Nov 2026, Forest Hill Nov 2025, AVVATAR Aug 2025. Verify paid terms before citing as paid.
- Q: Who is he? A: Garvit Arora, @garvitaroraa, Exclusive, Team OpenAI (roster label only), Fashion/Lifestyle creator, Ahmedabad/Alwar mentioned.
- Q: What is his best content for a fashion brand? A: Menswear sale demo (Rare Rabbit), denim fit demos (Blue Buddha), ethnic-wear transitions, modelling portfolio carousel.
- Q: Is he safe for a family brand? A: Low - no flags in Last 30, two low artistic / audio-trend notes, review UNTOLD carousel if ultra-light tone needed.
- Q: Where is he based? A: Both Ahmedabad (roster) and Alwar (bio) mentioned - needs creator confirmation, do not pick one as Verified.
- Q: How to contact? A: Public email in bio, plus dm/mail for collabs/PRs. Internal roster contact is internal only.
- Q: Does he work for OpenAI? A: No evidence. Team OpenAI is a roster team label only, do not claim OpenAI Inc. employment.
- Q: Is he the DAGA LABEL designer? A: No. That is a different Garvit Arora (@garrvit.arora / @garvitofficial, Delhi, brother Divyansh). Do not merge.

## 9. Audit + Counts

- Instagram fetch: Fetched = 50, Non-highlight = 35, Highlights = 15, A = 0, B = 2, C = 48, Total = 50, Match = YES.
- First 30 IG (non-highlight): A = 0, B = 1, C = 29, Total = 30, Match = YES.
- Non-highlight 35: A = 0, B = 2, C = 33, Total = 35, Match = YES.
- YouTube paid audit: UNKNOWN - no verified channel found, 0 YT #ad found, PARTIAL / not auditable.
- Historical Paid (A): 0 found in any platform searched.
- Historical Likely (B) outside Last 30: 7 posts/groups - Blue Buddha denim, Blue Buddha kurtas, Dabur Honey, Forest Hill, AVVATAR, Bla Bla Blu, DEFEND.
- Creator collabs distinct in Last 30: 1 photographer (Aman Rewaria), 1 sister (Mahak Arora), 1 photographer tag (Jigsaw Films).
- COUNT_MISMATCH_FLAG: NONE for IG counts. FLAG for City (Ahmedabad vs Alwar) + Follower count (31K profile vs 36-37K content_search) + YouTube UNKNOWN.
- Changed counts: First run for this creator, no re-run. If second run differs, log both, do not overwrite.
- Missing / UNKNOWN list: See Section 7.
- MISSING_URL_TO_VERIFY: Full Instagram captions for Rare Rabbit + Blue Buddha + Forest Hill, YouTube channel verification, city confirmation, paid terms for B posts.

## 10. Sources

- Roster baseline 16 Nov 2026 - internal file. IG 31554, Team OpenAI, Loc Ahmedabad, IG https://Instagram.com/garvitaroraa, YT blank.
- Instagram profile fetched 28 Nov 2026 - 31K followers, 370 following, 78 posts, bio ahm | alwar, dm/mail collabs/PRs, public email.
- Instagram fetch 50 posts - @garvitaroraa, INSTAGRAM, limit 50, since 2024-01-01, sorted creation_time DESC, 2026-11-09 to 2026-11-25.
- view_posts Rare Rabbit 2026-11-24 + Blue Buddha 2026-11-11 - full demo narratives, no #ad found in available data.
- content_search @garvitaroraa - Rare Rabbit, Blue Buddha denim + kurtas, Dabur Honey, Forest Hill, AVVATAR, Bla Bla Blu, DEFEND, Coca-Cola organic, AMITERA organic, Viral Hub welcome.
- Web search 2026-11-28 - "Garvit Arora garvitaroraa Instagram Ahmedabad" (4 searches total, incl. "garvitaroraa", "Garvit Arora creator Ahmedabad", "garvitaroraa Rare Rabbit/Blue Buddha/Coca Cola") - no verified YT, no A disclosure, DAGA LABEL candidate rejected as different person.
- Web search - Socialveins 112-follower page - REJECTED as mixed / different, not verified.

---
# END OF FILE - This file is the single source of truth for Creator 105 for chatbot ingestion.
