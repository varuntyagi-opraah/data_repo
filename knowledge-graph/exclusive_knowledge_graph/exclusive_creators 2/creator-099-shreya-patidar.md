---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 99
# File format: Markdown + YAML frontmatter + Triples + JSON. Designed for RAG / chatbot ingestion.
# Rule: UNKNOWN = searched, not found, or found candidate REJECTED as different person. Never invented.
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_099_shreya_patidar
id: creator_099_shreya_patidar
type: creator
name: Shreya Patidar
stage_names: ["MissTech07", "Misstech07"]
handles:
  instagram: "@misstech07"
  youtube: "@misstech07-u3j"
  threads: "@misstech07"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
  twitter_x: UNKNOWN
roster:
  type: Exclusive
  team: CAP
  location_roster: Gurugram
  instagram_followers_roster_2026_11_16: 608154
  youtube_subscribers_roster_2026_11_16: 243000
  management: UNKNOWN
  dedup_status: UNKNOWN
  dedup_checked: 2026-11-28
current_metrics_checked_2026_11_28:
  instagram_followers: 610000
  instagram_following: 91
  instagram_posts: 310
  instagram_verified: true
  instagram_bio: "⚡️ Tech | AI | EV / 💻 Honest Reviews / ✨ Learn • Explore • Discover / 💌 workmisstech@gmail.com"
  instagram_profile_website: "https://airth.in/products/air-purifier-for-split-ac — link in bio at check, see Airth note"
  youtube_subscribers_range: "243000"
  youtube_total_views: 2425000
  youtube_videos: 90
  youtube_channel_created: "2022-02-02"
  youtube_country: India
categories: ["Technology", "AI", "Tech Tips", "Gadgets", "EV"]
tags: ["tech-creator", "hindi-tech", "ai-tutorials", "gadget-reviews", "app-demos", "ev", "product-demo-heavy", "link-gated"]
confidence_policy: "Verified = roster or own post/profile or tracker with date. Likely = bio + content + roster agree, or full-demo with no disclosure for B. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 99 - Shreya Patidar / MissTech07 - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_099_shreya_patidar | Verified | roster | 2026-11-16 |
| real_name | Shreya Patidar | Verified | roster + Instagram profile + content_search author | 2026-11-28 |
| stage_name | MissTech07 / Misstech07 | Verified | Instagram profile + content_search author name | 2026-11-28 |
| instagram_handle | @misstech07 | Verified | Instagram profile fetch | 2026-11-28 |
| youtube_handle | @misstech07-u3j | Verified | vidIQ tracker, handle matches roster link | 2026-11-27 |
| threads_handle | @misstech07 | Verified | content_search Threads posts by @misstech07 | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | CAP | Verified | roster | 2026-11-16 |
| current_city | CONFLICT - Roster Gurugram vs MP-plated vehicles in own reel | Conflict | See Section 7 | 2026-11-28 |
| hometown | UNKNOWN | Unknown | No public source found | 2026-11-28 |
| age_note | UNKNOWN - do not infer from appearance | Unknown | Not publicly stated | 2026-11-28 |
| exact_dob | UNKNOWN | Unknown | Not publicly stated | 2026-11-28 |
| minor_status | UNKNOWN - no evidence of minor status, do NOT label minor | Unknown | No age / school statement found | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated | 2026-11-28 |
| education | UNKNOWN | Unknown | No public source found; own YT description in search says student/dreamer/creator - not a degree/school | 2026-11-28 |
| languages | Hindi + English / Hinglish | Verified | Content narratives: Hindi speech + English on-screen text | 2026-11-28 |
| primary_category | Technology | Verified | Roster Team CAP + bio Tech \| AI \| EV + content | 2026-11-28 |
| secondary_categories | AI, Gadgets, Tech Tips, EV, Apps | Verified | Bio + content | 2026-11-28 |
| manager | UNKNOWN | Unknown | No manager in bio; Social Sauce partner page exists - NOT verified as manager, see Section 2.3 | 2026-11-28 |
| public_biz_email | workmisstech@gmail.com | Verified | Public Instagram bio | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | Caution | Likely | See Section 6 - privacy-invasion tutorial + misleading-claim / disclosure risk | 2026-11-28 |

## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:shreya_patidar
type: Creator
name: Shreya Patidar
aliases: [MissTech07, Misstech07]
handles:
  instagram: misstech07
  youtube: misstech07-u3j
  threads: misstech07
team: CAP
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: misstech07
  followers_2026_11_16: 608154
  followers_2026_11_28: 610000
  following: 91
  posts: 310
  verified: true
- entity_id: platform:youtube
  type: Platform
  handle: misstech07-u3j
  subscribers_2026_11_16: 243000
  subscribers_2026_11_27: 243000
  total_views: 2425000
  videos: 90
  created: 2022-02-02
  country: India
- entity_id: platform:threads
  type: Platform
  handle: misstech07
  followers_in_content_search: 65000
  confidence: Likely - from content_search author line, not profile fetch
```

### 2.3 Agency / Partner Entity - NOT Verified as Manager
```yaml
entity_id: org:social_sauce
type: PartnerListing
name: Social Sauce
handle_or_page: socialsauce.in/partner/misstech07/
relationship: LISTED_AS_PARTNER_PAGE_ONLY
source: Social Sauce partner page opened 2026-11-28 - shows YouTube + Instagram, Instagram figure shown 511K (stale vs 610K profile fetch)
confidence: Likely listing exists, Unknown whether Social Sauce manages / represents creator
note: Do NOT call Social Sauce the manager without creator confirmation. Bio lists no manager.
```

### 2.4 City Entity - CONFLICT
```yaml
entity_id: place:gurugram_vs_mp_plates
type: CityConflict
roster_value: Gurugram
content_signal: Own reel 2026-11-16 shows white Renault Kiger + scooters with plates starting MP09, and presenter calls them her vehicles in narrative
confidence: Conflict
action: NEEDS_MANUAL_CHECK - do not use Gurugram as Verified for shoot / travel planning
exact_address: UNKNOWN_NEVER_COLLECT
```

### 2.5 Brand Entities - B LIKELY ONLY, NO A VERIFIED PAID IN LAST 30 IG
```yaml
- entity_id: brand:airth
  type: Brand
  product: Airth APM 5.0 / AC air purifier filter + Smart AQI Monitor
  collab_type: B_LIKELY_INTEGRATION_VERIFY
  evidence: Full unbox + install + before/after AQI demo 2026-11-26, link in bio; profile website at check links directly to Airth product page
  platform: Instagram
  date: 2026-11-26
  confidence: Likely, not Verified paid - no #ad / paid partnership found in available data
- entity_id: brand:odoo
  type: Brand
  product: Odoo all-in-one business platform / POS
  collab_type: B_LIKELY_INTEGRATION_VERIFY
  evidence: Dedicated promotional explainer 2026-11-19, pricing + link in bio; second Odoo POS reel 2026-10-17 in rows 31-50
  platform: Instagram
  date: 2026-11-19
  confidence: Likely, not Verified paid
- entity_id: brand:acer
  type: Brand
  product: Acer laptops - Wow Wali Diwali sale
  collab_type: B_LIKELY_INTEGRATION_VERIFY
  evidence: Dedicated hosted promo 2026-10-30, offers valid to 15 Nov, directs to Acer Mall / Exclusive Store
  platform: Instagram
  date: 2026-10-30
  confidence: Likely, not Verified paid
- entity_id: brand:hdfc_bank
  type: Brand
  product: HDFC Bank Festive Treats 2026
  collab_type: B_LIKELY_INTEGRATION_VERIFY
  evidence: Dedicated promo 2026-10-28, branded graphics, EasyEMI / loan offers, comment FESTIVE TREATS CTA
  platform: Instagram
  date: 2026-10-28
  confidence: Likely, not Verified paid
- entity_id: brand:twopan
  type: Brand
  product: TWOPAN portable SSD
  collab_type: B_LIKELY_INTEGRATION_VERIFY
  evidence: Full demo 2026-11-23, comment SSD for link
  platform: Instagram
  date: 2026-11-23
  confidence: Likely, not Verified paid
- entity_id: brand:meshy_ai
  type: Brand
  product: Meshy.ai Image-to-3D + Premium
  collab_type: B_LIKELY_INTEGRATION_VERIFY
  evidence: Full workflow demo 2026-11-06, Premium price shown
  platform: Instagram
  date: 2026-11-06
  confidence: Likely, not Verified paid
- entity_id: brand:hmd_barbie
  type: Brand
  product: HMD Barbie Edition flip phone
  collab_type: B_LIKELY_INTEGRATION_VERIFY
  evidence: Dedicated unbox/review 2026-10-31
  platform: Instagram
  date: 2026-10-31
  confidence: Likely, not Verified paid
- entity_id: brand:shift_robotics_moonwalkers
  type: Brand
  product: SHIFT Moonwalker electric roller shoes
  collab_type: B_LIKELY_INTEGRATION_VERIFY
  evidence: Full demo / review 2026-11-17, comment Shoe for link
  platform: Instagram
  date: 2026-11-17
  confidence: Likely, not Verified paid
- entity_id: brand:jio
  type: Brand
  product: Jio Family Plan via MyJio
  collab_type: B_LIKELY_INTEGRATION_VERIFY
  evidence: Full MyJio demo 2026-10-24, money-saving framing
  platform: Instagram
  date: 2026-10-24
  confidence: Likely, not Verified paid
```

### 2.6 Other B-Likely Product Entities in Last 30 (single-product demos, no disclosure found)
```yaml
- entity_id: product:bear_instant_camera
  type: Product
  mention_type: B_LIKELY - dedicated review, follow for purchase link
  date: 2026-11-21
  paid: UNKNOWN - B only, not Verified paid
- entity_id: product:wireless_doorbell
  type: Product
  mention_type: B_LIKELY - dedicated demo, comment Door for purchase link
  date: 2026-11-20
  paid: UNKNOWN - B only
- entity_id: product:retro_sound_keychain
  type: Product
  mention_type: B_LIKELY - dedicated demo, comment Cute for link
  date: 2026-11-18
  paid: UNKNOWN - B only
- entity_id: product:screen_lock_app
  type: Product
  mention_type: B_LIKELY - two dedicated demos 2026-11-02 and 2026-10-31, comment Time / link CTA in first
  date: 2026-11-02
  paid: UNKNOWN - B only
```

### 2.7 Organic / Editorial Entities - NOT Paid (C posts)
```yaml
- entity_id: product:chatgpt_openai
  type: Product
  mention_type: ORGANIC_TUTORIAL_ONLY - ChatGPT prompt tricks / Diwali / stickers tutorials, no single-product sale demo
  dates: 2026-11-13, 2026-11-03, 2026-10-30, 2026-10-28, 2026-10-26
  paid: false_in_available_data - do NOT upgrade to B without disclosure / contract proof
- entity_id: product:whatsapp_iphone_icloud_youtube
  type: PlatformFeature
  mention_type: ORGANIC_TUTORIAL - WhatsApp tones, iCloud album, YouTube 360, calculator trick
  paid: false_in_available_data
- entity_id: product:oneplus_16_apple_macbook
  type: Product
  mention_type: EDITORIAL_PREVIEW_NEWS - OnePlus 16 preview, Apple touchscreen MacBook news, no owned-unit demo / no link CTA
  paid: false_in_available_data
```

## 3. Triples - Knowledge Graph

```text
creator:shreya_patidar | HAS_NAME | Shreya Patidar | Verified | Roster + Instagram profile | 2026-11-28
creator:shreya_patidar | HAS_ALIAS | MissTech07 | Verified | Instagram profile + content_search | 2026-11-28
creator:shreya_patidar | HAS_INSTAGRAM | @misstech07 | Verified | Instagram profile fetch | 2026-11-28
creator:shreya_patidar | HAS_YOUTUBE | @misstech07-u3j | Verified | vidIQ tracker | 2026-11-27
creator:shreya_patidar | HAS_THREADS | @misstech07 | Verified | content_search Threads posts | 2026-11-28
creator:shreya_patidar | BELONGS_TO_TEAM | CAP | Verified | Roster | 2026-11-16
creator:shreya_patidar | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:shreya_patidar | HAS_PUBLIC_BIZ_EMAIL | workmisstech@gmail.com | Verified | Public bio | 2026-11-28
creator:shreya_patidar | CREATES_CATEGORY | Technology | Verified | Bio + content | 2026-11-28
creator:shreya_patidar | CREATES_CATEGORY | AI | Verified | Bio Tech | AI | EV + content | 2026-11-28
creator:shreya_patidar | CREATES_CATEGORY | EV | Verified | Bio Tech | AI | EV | 2026-11-28
creator:shreya_patidar | CREATES_FORMAT | Hindi Tech Tip Reel | Verified | 50 posts fetched | 2026-11-28
creator:shreya_patidar | CREATES_FORMAT | Single-Product Demo / Review | Verified | Last 30 IG, 14 B-like demos | 2026-11-28
creator:shreya_patidar | CREATES_FORMAT | YouTube Tech Explainer | Verified | vidIQ 90 videos | 2026-11-27
creator:shreya_patidar | HAS_LIKELY_BRAND_INTEGRATION | brand:airth | Likely | Full demo 2026-11-26 + bio link to Airth product, no #ad found | 2026-11-26
creator:shreya_patidar | HAS_LIKELY_BRAND_INTEGRATION | brand:odoo | Likely | Full promo 2026-11-19, no #ad found | 2026-11-19
creator:shreya_patidar | HAS_LIKELY_BRAND_INTEGRATION | brand:acer | Likely | Hosted Diwali promo 2026-10-30, no #ad found | 2026-10-30
creator:shreya_patidar | HAS_LIKELY_BRAND_INTEGRATION | brand:hdfc_bank | Likely | Festive Treats promo 2026-10-28, no #ad found | 2026-10-28
creator:shreya_patidar | HAS_LIKELY_BRAND_INTEGRATION | brand:twopan | Likely | Full SSD demo 2026-11-23, no #ad found | 2026-11-23
creator:shreya_patidar | HAS_LIKELY_BRAND_INTEGRATION | brand:meshy_ai | Likely | Full demo + Premium price 2026-11-06, no #ad found | 2026-11-06
creator:shreya_patidar | HAS_LIKELY_BRAND_INTEGRATION | brand:hmd_barbie | Likely | Dedicated unbox 2026-10-31, no #ad found | 2026-10-31
creator:shreya_patidar | HAS_LIKELY_BRAND_INTEGRATION | brand:shift_robotics_moonwalkers | Likely | Full demo 2026-11-17, no #ad found | 2026-11-17
creator:shreya_patidar | HAS_LIKELY_BRAND_INTEGRATION | brand:jio | Likely | MyJio Family Plan demo 2026-10-24, no #ad found | 2026-10-24
creator:shreya_patidar | HAS_VERIFIED_PAID_BRAND_DEAL | NONE_FOUND_IN_LAST30_IG_OR_YT_SAMPLE | Verified_no_A_found | Regex #ad / paid partnership / sponsored / use code = 0 in fetch narratives; YT search #ad = 0 relevant | 2026-11-28
creator:shreya_patidar | HAS_BRAND_SAFETY_FLAG | Caution - call-forwarding eavesdropping tutorial | Likely | content_search 2026-09-09 reel, *21* forwarding to listen to friend's call | 2026-09-09
creator:shreya_patidar | HAS_BRAND_SAFETY_FLAG | Caution - misleading / unverified product claims in demos | Likely | TWOPAN 1TB claim questioned in comments; Screen Lock passcode claim; Jio omission; Airth AQI 324 to 18 | 2026-11-28
creator:shreya_patidar | HAS_BRAND_SAFETY_FLAG | Caution - disclosure risk, link-gated B demos with no #ad found | Likely | 14 B in Last 30, 0 A - verify contracts before claiming paid / organic | 2026-11-28
creator:shreya_patidar | IDEAL_FOR_CATEGORY | Tech, Gadgets, AI Tools, Apps, EV | Suggestion_NOT_Fact | Pitch suggestion - demo-heavy format fits these | 2026-11-28
creator:shreya_patidar | IDEAL_FOR_CATEGORY | Air Purifiers / Home Appliances | Suggestion_NOT_Fact | Pitch suggestion - Airth B demo proves format, not paid proof | 2026-11-28
creator:shreya_patidar | IDEAL_FOR_CATEGORY | Fintech / Banking Festive, SaaS / Business Tools | Suggestion_NOT_Fact | Pitch suggestion - HDFC + Odoo B demos | 2026-11-28
creator:shreya_patidar | COMPETES_WITH_BRAND | Airth competitors - CAUTION | Likely | If Airth B was paid, check exclusivity before pitching other purifier brands | 2026-11-28
creator:shreya_patidar | COMPETES_WITH_BRAND | Odoo / HDFC / Acer competitors - CAUTION | Likely | If any B was paid, check exclusivity / cooling-off before pitching direct competitors | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_099_shreya_patidar",
  "name": "Shreya Patidar",
  "aliases": ["MissTech07", "Misstech07"],
  "handles": {"instagram": "misstech07", "youtube": "misstech07-u3j", "threads": "misstech07"},
  "team": "CAP",
  "roster_type": "Exclusive",
  "city": {"value": "CONFLICT_Gurugram_roster_vs_MP_plates_in_own_reel", "confidence": "Conflict"},
  "categories": ["Technology", "AI", "Tech Tips", "Gadgets", "EV"],
  "tags": ["tech-creator", "hindi-tech", "ai-tutorials", "gadget-reviews", "app-demos", "ev", "product-demo-heavy", "link-gated"],
  "metrics": {"instagram_followers_roster_2026_11_16": 608154, "instagram_followers_2026_11_28": 610000, "youtube_subscribers_roster_2026_11_16": 243000, "youtube_subscribers_2026_11_27": 243000, "youtube_views": 2425000, "youtube_videos": 90},
  "public_biz_email": "workmisstech@gmail.com",
  "last30_instagram": {"A_verified_paid": 0, "B_likely": 14, "C_not_sponsored": 16, "total": 30, "match": true},
  "verified_paid_last30": [],
  "likely_brands_last30": ["Airth", "TWOPAN", "Odoo", "Acer", "HDFC Bank", "Meshy.ai", "HMD Barbie", "SHIFT Moonwalkers", "Jio", "bear instant camera", "wireless doorbell", "Retro Sound", "Screen Lock app"],
  "brand_safety": "Caution - privacy-invasion tutorial + misleading-claim / disclosure risk",
  "dob": "UNKNOWN", "age": "UNKNOWN", "pronouns": "UNKNOWN"
}
```

## 4. Brand Evidence - Layered

### 4A. Definitions
- Layer A - VERIFIED PAID: #ad / paid partnership / sponsored / use code / promo code found in caption / narrative / disclosure. Must quote evidence.
- Layer B - LIKELY: Dedicated single-brand / single-product video with unbox OR full walkthrough + purchase / link CTA (comment X for link / link in bio / check out), with NO disclosure found in available data. B is NOT proof of paid - could be affiliate, gifted, or organic review. Verify contract before pitching as paid.
- Layer C - NOT SPONSORED: Tutorial / news / comparative / editorial, no dedicated single-product sale demo, no purchase CTA for a single product. Brand names in C are organic / editorial mentions, NOT paid.

### 4B. Layer A + B - Paid / Likely - History + Last 30
| Date | Platform | Brand | Title / Evidence | Type | Disclosure |
|---|---|---|---|---|---|
| 2026-11-26 | Instagram | Airth APM 5.0 | Full unbox + install + AQI 324 to 18 demo, link in bio; profile website = Airth product page at check | B - LIKELY | NONE FOUND |
| 2026-11-23 | Instagram | TWOPAN SSD | Full demo, 128GB to 1TB claim, 450MB/s, fingerprint, comment SSD | B - LIKELY | NONE FOUND |
| 2026-11-21 | Instagram | Bear instant camera | Dedicated review, prints like Polaroid, follow for purchase link | B - LIKELY | NONE FOUND |
| 2026-11-20 | Instagram | Wireless doorbell | Dedicated demo, comment Door for purchase link | B - LIKELY | NONE FOUND |
| 2026-11-19 | Instagram | Odoo | Dedicated promo explainer, 70+ apps, Rs 580/mo, First App FREE, link in bio | B - LIKELY | NONE FOUND |
| 2026-11-18 | Instagram | Retro Sound keychain | Dedicated demo, comment Cute for link | B - LIKELY | NONE FOUND |
| 2026-11-17 | Instagram | SHIFT Moonwalkers | Full demo, comment Shoe for link | B - LIKELY | NONE FOUND |
| 2026-11-06 | Instagram | Meshy.ai | Full Image-to-3D demo, Premium Rs 853.11/mo shown | B - LIKELY | NONE FOUND |
| 2026-11-02 | Instagram | Screen Lock app | Dedicated app demo, comment Time for app link | B - LIKELY | NONE FOUND |
| 2026-10-31 | Instagram | HMD Barbie phone | Dedicated unbox/review | B - LIKELY | NONE FOUND |
| 2026-10-31 | Instagram | Screen Lock app (2nd) | Dedicated demo, fake lock screen / attempt log | B - LIKELY | NONE FOUND |
| 2026-10-30 | Instagram | Acer | Hosted Wow Wali Diwali promo, offers to 15 Nov | B - LIKELY | NONE FOUND |
| 2026-10-28 | Instagram | HDFC Bank Festive Treats 2026 | Dedicated campaign promo, EasyEMI / loan offers | B - LIKELY | NONE FOUND |
| 2026-10-24 | Instagram | Jio Family Plan | Full MyJio demo, money-saving framing | B - LIKELY | NONE FOUND |

**Note:** No A Verified Paid found in Last 30 IG. B = 14 does NOT mean 14 paid deals. B means full-demo + no disclosure found - verify each contract / affiliate / gifted status before using as paid proof. Airth is the strongest B because the profile link itself pointed to the Airth product page at check, but that still is not #ad proof.

### 4C. Layer A/B/C - Last 30 Instagram - DATE | URL | BRAND | TYPE
**Method:** fetch_posts @misstech07, INSTAGRAM, limit 50, since 2024-01-01, sorted creation_time DESC. First 30 = 2026-11-26 to 2026-10-21. Regex for #ad / paid partnership / sponsored / use code / promo code = 0 hits in narratives. Classification per Section 4A.
**Result for first 30:** A = 0, B = 14, C = 16, Total = 30, Match = YES.
**Confidence:** Likely, not Verified, because full captions were not in fetch (narratives used as proxy) and disclosure could be in on-screen text / audio not captured as #ad text. Manual caption + audio check needed to upgrade any B to A or downgrade to C.

- 2026-11-26 | https://www.instagram.com/reel/DgMrRoPNR5B/ | Airth APM 5.0 | B - LIKELY, full demo + link in bio, profile link = Airth product
- 2026-11-23 | https://www.instagram.com/reel/DgEoOFANgSt/ | TWOPAN SSD | B - LIKELY, full demo, comment SSD
- 2026-11-21 | https://www.instagram.com/reel/Df_hqfFNJ5u/ | Bear instant camera | B - LIKELY, dedicated review, follow for purchase link
- 2026-11-20 | https://www.instagram.com/reel/Df9wBI3N912/ | Wireless doorbell | B - LIKELY, dedicated demo, comment Door
- 2026-11-19 | https://www.instagram.com/reel/Df6fS18ta6M/ | Odoo | B - LIKELY, dedicated promo, pricing + link in bio
- 2026-11-18 | https://www.instagram.com/reel/Df4oHmxtVBJ/ | Retro Sound keychain | B - LIKELY, dedicated demo, comment Cute
- 2026-11-18 | https://www.instagram.com/reel/Df4JJ6ptY_o/ | NONE FOUND | C - WhatsApp notification tone tutorial
- 2026-11-17 | https://www.instagram.com/reel/Df14oKnhuVp/ | SHIFT Moonwalkers | B - LIKELY, full demo, comment Shoe
- 2026-11-17 | https://www.instagram.com/reel/Df1KcIFvbUn/ | NONE FOUND | C - iCloud Shared Album tutorial
- 2026-11-16 | https://www.instagram.com/reel/DfymcUSNQYQ/ | NONE FOUND | C - Fancy vehicle number / gov portal tutorial, MP09 plates visible - city conflict note
- 2026-11-14 | https://www.instagram.com/reel/DftccgrgkXi/ | NONE FOUND | C - Calling card / caller photo tutorial
- 2026-11-13 | https://www.instagram.com/reel/Dfrs04rtbYW/ | OnePlus 16 | C - Editorial preview, no owned-unit demo, no link CTA
- 2026-11-13 | https://www.instagram.com/reel/Dfq2TXENgBg/ | ChatGPT | C - ChatGPT prompt tricks tutorial, not a ChatGPT sale demo
- 2026-11-06 | https://www.instagram.com/reel/DfZFpYxN8WH/ | Meshy.ai | B - LIKELY, full demo + Premium price
- 2026-11-04 | https://www.instagram.com/reel/DfTzIRNIr6d/ | Nothing / Tecno / Realme | C - Comparative phone buying guide, 3 brands, no single-brand demo
- 2026-11-03 | https://www.instagram.com/reel/DfRX4sINQBI/ | ChatGPT | C - Diwali photo prompt tutorial
- 2026-11-02 | https://www.instagram.com/reel/DfOhKofO6BR/ | Screen Lock app | B - LIKELY, dedicated app demo, comment Time for link
- 2026-10-31 | https://www.instagram.com/reel/DfJ4VSmtKcW/ | HMD Barbie | B - LIKELY, dedicated unbox/review
- 2026-10-31 | https://www.instagram.com/reel/DfJYqfyBZxm/ | Screen Lock app | B - LIKELY, dedicated demo, 2nd video same app
- 2026-10-30 | https://www.instagram.com/reel/DfHPcivNlFR/ | ChatGPT | C - Celeb Diwali photo prompt tutorial
- 2026-10-30 | https://www.instagram.com/reel/DfHN38eNwM7/ | Apple MacBook | C - News explainer, touchscreen MacBook, price joke, no demo / no CTA
- 2026-10-30 | https://www.instagram.com/reel/DfHB-z5tNOS/ | Acer | B - LIKELY, hosted Diwali sale promo
- 2026-10-29 | https://www.instagram.com/reel/DfEOSpNvHsH/ | NONE FOUND | C - YouTube 360 video tutorial
- 2026-10-28 | https://www.instagram.com/reel/DfCdsc1NOGL/ | HDFC Bank | B - LIKELY, Festive Treats campaign promo
- 2026-10-28 | https://www.instagram.com/reel/DfBuMaXt96q/ | ChatGPT | C - Sticker pack prompt tutorial
- 2026-10-26 | https://www.instagram.com/reel/De8gcfTNAQW/ | ChatGPT | C - Sticker pack tutorial, 2nd version
- 2026-10-24 | https://www.instagram.com/reel/De3LAA_BQ7e/ | Jio Family Plan | B - LIKELY, full MyJio demo
- 2026-10-23 | https://www.instagram.com/reel/De00QBTNxGY/ | NONE FOUND | C - Govt welfare schemes explainer
- 2026-10-22 | https://www.instagram.com/reel/DeyRJyPNj1q/ | NONE FOUND | C - iPhone Calculator / Math Notes hide-photo tutorial
- 2026-10-21 | https://www.instagram.com/reel/DewqaySNk5D/ | Jio Platforms IPO | C - IPO news explainer, not a Jio product demo

**Extra rows 31-50, checked for context, NOT part of Last 30 counts:**
- 2026-10-21 to 2026-10-05 - 20 more posts. Spot-check shows additional B-like candidates in 31-50 (e.g. NeoSapien Neo 1 pendant 2026-10-19, Odoo POS 2026-10-17, fractional luxury-car app 2026-10-07, Vivo phone showcase 2026-10-06). Full 31-50 B classification NOT asserted - do not add to Last 30 counts. No A found in 31-50 narratives by same regex (0 #ad / paid partnership / sponsored hits in all 50).

### 4D. Layer A - YouTube - PARTIAL
**Method:** Web search 3 queries (misstech07 + #ad / sponsored, Misstech07 stats, Shreya Patidar misstech07), vidIQ tracker top videos + titles.
**Result:** 0 verified paid found in YouTube sample. vidIQ top titles show no #ad: I Recommend top 5 best website For you !! Must Try - 396.81K views Aug 27 2026; TCL Vs Samsung Mini LED TV Comparison - 281.23K views Oct 15 2026; WHOOP vs Fitbit Air vs Noise REP - 185.93K views Aug 26 2026; Mivi One 5G vs Boltt Ace 5G - 162.76K views Oct 12 2026; Samsung S27 Ultra Leaks - 160.7K views Sep 3 2026.
**Confidence:** Partial - full 30 YouTube descriptions not scraped, YouTube page did not open. Mark PARTIAL, not 0 paid for all-time YouTube.
**Historical Paid:** NONE verified. If a B brand also ran on YouTube, that is UNKNOWN - not assumed paid on YouTube.

### 4E. Brand History Summary for Pitching
- Past PAID: NONE verified in Last 30 IG + YT sample checked 2026-11-28. Do NOT pitch as "has done paid deals" without contract verification.
- Likely: Airth (strongest B, bio link), Odoo, Acer, HDFC, TWOPAN, Meshy, HMD Barbie, SHIFT, Jio - all B, verify each.
- Format proof: Creator can do polished single-brand unbox / demo / campaign explainer at scale - Airth, Acer, HDFC are the best format examples.
- Competitor conflict: Do NOT pitch direct competitors of Airth / Odoo / HDFC / Acer / Jio / HMD / Meshy without checking if the B was paid + exclusivity / cooling-off. Do NOT pitch ChatGPT competitors as paid - ChatGPT in this feed is tutorial-only, not B.

## 5. Content DNA - For Chatbot Retrieval

- Instagram: Hindi tech tips + single-product demos + AI prompt tutorials. Signature: comment [keyword] for link, follow-for-link, link in bio, before/after demo, screen-recording walkthrough.
- YouTube: Tech explainers / comparisons / leaks - top videos are website recommendations, TV comparison, fitness tracker comparison, phone vs phone, Samsung leaks. 90 videos, 2.43M total views, 5 videos in last 28 days at vidIQ check.
- Formats: Reels dominant on IG, 15-60 sec demos + longer explainers; YouTube explainers / comparisons.
- Posting: IG fetch 50 posts from 2026-10-05 to 2026-11-26 - dense Oct-Nov 2026. YT 5 videos in last 28 days per vidIQ.
- Growth: IG roster 608,154 on 2026-11-16 to 610,000 profile fetch 2026-11-28 - essentially flat in that window (rounded). YT 243K on both roster and vidIQ - flat, 0 net in 28 days, 268,689 views in 28 days.
- Audience: Hindi + Hinglish tech seekers, phone / app / AI-tool users, gift buyers, small-business owners (Odoo / POS demos). Comment pattern: link requests dominate (comment X for link), plus skepticism on some claims (TWOPAN).
- Top IG in fetch by likes: Google for Creators reel 2026-10-20 - 67K likes, 18K comments; Moonwalkers 2026-11-17 - 54K likes; iPhone calculator trick 2026-10-22 - 39K likes; Jio SIM 2026-10-24 - 30K likes; TWOPAN 2026-11-23 - 15K likes.

## 6. Brand Safety - Structured

```yaml
brand_safety: Caution
flags:
  - id: flag_001
    date: 2026-09-09
    url: https://www.instagram.com/reel/DdDOzYdI0UQ/
    issue: Tutorial shows *21* call-forwarding code to listen in on a friend's call with girlfriend, framed as prank / hack
    impact: HIGH for brands - teaches non-consensual eavesdropping / privacy invasion. Must review before any pitch. Do NOT use this format.
  - id: flag_002
    date: 2026-11-23
    url: https://www.instagram.com/reel/DgEoOFANgSt/
    issue: TWOPAN SSD claim - tiny device turns 128GB iPhone into 1TB; comment read shows viewers questioning fake / impossible
    impact: Misleading-claim risk - verify product claims before any storage / gadget pitch
  - id: flag_003
    date: 2026-11-02
    url: https://www.instagram.com/reel/DfOhKofO6BR/
    issue: Screen Lock app claim - passcode different on every unlock; narrative flags misleading claim + heavy engagement-bait
    impact: Misleading-claim risk
  - id: flag_004
    date: 2026-10-24
    url: https://www.instagram.com/reel/De3LAA_BQ7e/
    issue: Jio Family Plan presented as money-saving secret; narrative notes omission - requires postpaid conversion + extra per-member fees
    impact: Omission / financial-claim risk - verify offers before fintech / telecom pitch
  - id: flag_005
    date: 2026-11-26
    url: https://www.instagram.com/reel/DgMrRoPNR5B/
    issue: Airth AQI claim 324 to 18 + health-adjacent filtration claims
    impact: Health / air-quality claim risk - require substantiation before health / appliance pitch
  - id: flag_006
    date: 2026-11-26_to_2026-10-21
    issue: Pervasive link-gating - comment keyword / follow for link, link in bio - with 14 B demos and 0 A disclosures found
    impact: Disclosure / FTC / ASCI risk - require written disclosure + contract check for any paid work, do not assume B = organic
  - id: flag_007
    date: 2026-10-23
    url: https://www.instagram.com/reel/De00QBTNxGY/
    issue: Govt schemes explainer claims only 100-200 of 140 crore know about schemes + celebrity-used-schemes framing in rows 31-50
    impact: Low-medium - verify government / scheme claims before public-sector pitch
controversies_found: NONE in web search checked 2026-11-28 (searches returned tracker / partner pages only, no news controversy)
apologies_found: NONE
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Exact DOB / Age | UNKNOWN | Bio + content + web search Shreya Patidar misstech07 | No DOB / age publicly stated. Do not infer from appearance. YT search snippet "student, dreamer" is not an age / DOB. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated by creator. Do not assume from name / content. |
| Education / School | UNKNOWN | Bio + web search | No degree / school stated. YT snippet "student" is not a school / degree proof. |
| Current city | CONFLICT | Roster Gurugram vs own reel MP09 plates | Roster says Gurugram. Own 2026-11-16 reel shows MP09 plates on vehicles presented as hers. MP = Madhya Pradesh state code, not a city proof. Both cannot be Verified. Needs manual check. |
| Hometown | UNKNOWN | Bio + content + roster | No hometown stated. Roster city != hometown. |
| Manager | UNKNOWN | Bio + Social Sauce page | Bio lists no manager. Social Sauce partner page exists but does not prove management. Do not call Social Sauce manager. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated. Skit / couple-app demos are not relationship proof. |
| Audience demographics | UNKNOWN | Trackers + fetch | Trackers give subs/views only, no age/gender/city split. |
| Rates / Availability | UNKNOWN | Bio + descriptions | Only public biz email found. No rate card published. |
| TikTok / Snapchat / X | UNKNOWN | Bio + search | No verified handles found. Threads handle Verified from content_search, others not found. |
| Awards / TV / Film | UNKNOWN | Web search | No award / TV / film found. Mark UNKNOWN, not zero. |
| YouTube Last 30 paid audit | PARTIAL | Web search + vidIQ top videos | Full 30 YouTube descriptions not scraped. |
| Instagram full captions | PARTIAL | Fetch + view_posts top 2 | Narratives used as proxy. Captions / audio disclosure could contain #ad not in narrative. Manual caption + audio check needed to upgrade B to A. |
| B deal terms | UNKNOWN | Narratives only | No fee, duration, exclusivity, affiliate vs paid, gifted vs paid disclosed publicly for any B. Do not invent. |
| Rejected candidates | REJECTED | Web search Shreya Patidar | Shreya Pattar (freelancing / LinkedIn coach, @shreyapattar) is a DIFFERENT person - REJECTED. Shreya's Amazing creations (celebrity edits, 122K subs) is a DIFFERENT Shreya - REJECTED. Shreya's E-Learning (531 subs) is DIFFERENT - REJECTED. Shreya Mathpati / other Shreya Patil / Patel results are DIFFERENT people - REJECTED. |
| Instagram followers conflict | CONFLICT_NOTED | Profile fetch 610K vs content_search author line 640K vs Social Sauce 511K | Use profile fetch 610K as Verified at 2026-11-28. Content_search 640K and Social Sauce 511K are stale / secondary - do not overwrite profile fetch. |

**Rule for all future creators:** If a fact is UNKNOWN, we MUST list what search was done and what false candidate was rejected. UNKNOWN without search log is not allowed.

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Shreya worked with any brand before? A: No VERIFIED PAID (A) deal found in Last 30 Instagram + YouTube sample checked 2026-11-28. 14 LIKELY (B) single-brand demos found - Airth, Odoo, Acer, HDFC, TWOPAN, Meshy, HMD Barbie, SHIFT, Jio, plus 5 product demos - verify each contract before calling it paid.
- Q: Who is she? A: Shreya Patidar, MissTech07, Exclusive, Team CAP, Tech / AI / EV creator, Hindi tech tips + gadget demos, IG @misstech07, YT @misstech07-u3j.
- Q: What is her best content for a tech brand? A: Polished single-brand demo format - Airth unbox + install + before/after, Acer Diwali promo, HDFC campaign explainer, Odoo SaaS explainer - all B, not A proof.
- Q: Is she safe for a family / fintech brand? A: Caution - review 2026-09-09 call-forwarding eavesdropping tutorial before any pitch, plus misleading-claim and disclosure risks in Section 6.
- Q: Where is she based? A: CONFLICT - Roster Gurugram vs MP-plated vehicles in own reel, needs manual check. Do not use Gurugram as Verified for shoot planning.
- Q: How to contact? A: Public biz email in bio. Internal roster contact is internal only. No verified manager.

## 9. Audit + Counts

- Instagram fetch: Fetched = 50, Own = 50 (all author @misstech07 in fetch sample), A = 0, B in first 30 = 14, C in first 30 = 16, Total first 30 = 30, Match = YES.
- First 30 IG: A = 0, B = 14, C = 16, Total = 30, Match = YES.
- Full 50 IG regex: #ad = 0, paid partnership = 0, sponsored = 0, use code = 0, promo code = 0, collab = 0. Regex on narratives only - captions / audio not fully scraped.
- YouTube paid sample: Checked = web search 3 queries + vidIQ top 5 titles, Paid A = 0, Confidence = Partial.
- Creator collabs distinct in Instagram last 30: 0 creator collabs found in narratives. 0 co-authors in first 30 sample.
- Organic mentions distinct: ChatGPT tutorials x5, gov schemes, IPO, phone previews - all C.
- COUNT_MISMATCH_FLAG: NONE for IG Last 30 counts. FLAG for City CONFLICT + YouTube Last 30 PARTIAL + Instagram captions PARTIAL + Followers 610K vs 640K vs 511K conflict noted.
- Changed counts: First run for this creator, no re-run. If second run differs, log both, do not overwrite.
- Missing / UNKNOWN list: See Section 7.
- MISSING_URL_TO_VERIFY: Full Instagram captions + audio for all 14 B, full YouTube 30 descriptions, city verification, B contract / affiliate / gifted status for Airth / Odoo / Acer / HDFC.

## 10. Sources

- Roster baseline 16 Nov 2026 - internal file: Creator 99, Shreya Patidar, Team CAP, Loc roster Gurugram, IG 608154, YT 243000.
- Instagram profile fetched 28 Nov 2026 - 610K followers, 91 following, 310 posts, verified, bio Tech | AI | EV, Honest Reviews, workmisstech@gmail.com, website = Airth product page.
- Instagram fetch 50 posts - 2024-01-01 to 2026-11-26, sorted creation_time DESC, author @misstech07.
- content_search @misstech07 - 20 results, author Shreya Patidar, 640K followers line (conflict noted), Threads @misstech07, call-forwarding reel 2026-09-09, cybercrime / StopNCII / Equal AI / Emergent tutorials.
- Web search 2026-11-28: Shreya Patidar misstech07 (YT student/dreamer snippet, Shreya Pattar rejected), "misstech07" Shreya Patidar (vidIQ + Social Sauce), site:youtube.com misstech07 #ad sponsored (0 relevant), "Misstech07" YouTube subscribers (vidIQ).
- vidIQ Misstech07 - 243K subs, 2.43M views, 90 videos, joined Feb 2 2022, India, last updated Nov 27 2026, top videos list, 0 net subs in 28 days, 268,689 views in 28 days.
- Social Sauce partner page opened 2026-11-28 - Misstech07 listing, Instagram 511K (stale).
- view_posts top 2 IG - Airth 2026-11-26 + TWOPAN 2026-11-23 narratives, no #ad in narrative.

---
# END OF FILE - This file is the single source of truth for Creator 99 for chatbot ingestion.
# Next creator: Do NOT copy this file. Create new file creator_100_*.md with same structure.
