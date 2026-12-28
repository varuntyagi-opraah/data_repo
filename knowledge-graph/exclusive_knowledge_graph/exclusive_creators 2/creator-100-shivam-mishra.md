---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 100
# File format: Markdown + YAML frontmatter + Triples + JSON. Designed for RAG / chatbot ingestion.
# Rule: UNKNOWN = searched, not found, or found candidate REJECTED as different person. Never invented.
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_100_shivam_mishra
id: creator_100_shivam_mishra
type: creator
name: Shivam Mishra
stage_names: ["MicrooTech007", "Microotech007", "MicrooTech"]
handles:
  instagram: "@microotech007"
  youtube: "@microotech007"
  threads: "@microotech007"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
  facebook: UNKNOWN
roster:
  type: Exclusive
  team: CAP
  location_roster: Indore
  instagram_followers_roster_2026_11_16: 1205498
  youtube_subscribers_roster_2026_11_16: 805000
  management: Independent
  dedup_status: NO_OVERLAP_IN_NON_EXCLUSIVE
  dedup_checked: 2026-11-28
current_metrics_checked_2026_11_28:
  instagram_followers: 1200000
  instagram_following: 540
  instagram_posts: 550
  instagram_verified: true
  instagram_bio: "Tech And AI Insights | Tech Creator 2025 | NavaBharat | shivam@microotech007.com | You Create We Review"
  instagram_bio_link: "Airth clean-air ecosystem collection (link in bio, UTM microotech_video)"
  youtube_subscribers_roster: 805000
  youtube_subscribers_own_site: "806K+"
  youtube_category: Tech
confidence_policy: "Verified = roster or own post/profile/site or fetch narrative stating sponsored/advertisement/sponsor with date. Likely = bio + content + roster/site agree, or full commercial demo with no disclosure found. Unknown = searched, no verified source, or candidate rejected. B = Likely commercial, NOT proof of payment."
---

# Creator 100 - Shivam Mishra / MicrooTech007 - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_100_shivam_mishra | Verified | roster | 2026-11-16 |
| real_name | Shivam Mishra | Verified | roster + Instagram profile + own site | 2026-11-28 |
| stage_name | MicrooTech007 / MicrooTech | Verified | Instagram profile + own site + YouTube | 2026-11-28 |
| instagram_handle | @microotech007 | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | @microotech007 | Verified | Own site + roster | 2026-11-28 |
| threads_handle | @microotech007 | Verified | Content search - Threads posts under same handle | 2026-11-28 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | CAP | Verified | roster | 2026-11-16 |
| current_city | CONFLICT - Roster Indore vs HashFame Delhi, Delhi | Conflict | See Section 7 | 2026-11-28 |
| hometown | UNKNOWN | Unknown | No hometown publicly stated | 2026-11-28 |
| age_dob | UNKNOWN | Unknown | No DOB/age publicly stated by creator. Vision-model age claim rejected, see Section 7 | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| education | UNKNOWN | Unknown | No education publicly stated | 2026-11-28 |
| height | UNKNOWN | Unknown | No public source found | 2026-11-28 |
| languages | Hindi + English + Hinglish | Verified | Content narratives: Hindi narration + English titles/specs | 2026-11-28 |
| primary_category | Tech / Gadgets | Verified | Roster team CAP + bio Tech And AI Insights + content | 2026-11-28 |
| secondary_categories | Smartphones, AI Tools, Smart Home, EV Mobility, Laptops, TVs & Audio | Verified | Own site What We Test + content | 2026-11-28 |
| award | Tech Creator 2025 - NavaBharat | Verified as bio claim | Instagram bio | 2026-11-28 |
| manager | UNKNOWN - Self Managed per HashFame | Unverified | HashFame listing says Self Managed; no manager in bio | 2026-11-28 |
| public_biz_email | shivam@microotech007.com | Verified | Public Instagram bio | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | Caution | Likely | See Section 6 | 2026-11-28 |
| youtube_created | UNKNOWN | Unknown | No tracker date verified in this run | 2026-11-28 |

## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:shivam_mishra
type: Creator
name: Shivam Mishra
aliases: [MicrooTech007, Microotech007, MicrooTech]
handles:
  instagram: microotech007
  youtube: microotech007
  threads: microotech007
team: CAP
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: microotech007
  followers_2026_11_16: 1205498
  followers_2026_11_28: 1200000
  following: 540
  posts: 550
  verified: true
- entity_id: platform:youtube
  type: Platform
  handle: microotech007
  subscribers_2026_11_16: 805000
  subscribers_own_site: 806000_plus
  total_views: UNKNOWN
  videos: UNKNOWN
- entity_id: platform:threads
  type: Platform
  handle: microotech007
  followers_content_search: 280000
  confidence: Likely
```

### 2.3 City Entity - CONFLICT
```yaml
entity_id: place:indore_vs_delhi
type: CityConflict
roster_value: Indore
web_value: Delhi, Delhi - HashFame listing
confidence: Conflict
action: NEEDS_MANUAL_CHECK - do not use either as Verified for shoot planning
exact_address: UNKNOWN_NEVER_COLLECT
```

### 2.4 Brand Entities - VERIFIED PAID (A, Last 30)
```yaml
- entity_id: brand:lenovo
  type: Brand
  product: Lenovo Yoga Slim 7X
  collab_type: VERIFIED_PAID
  evidence: Fetch narratives state "sponsored promotional video" and "sponsored product review video"; Indian Express co-branding in one
  platform: Instagram
  dates: [2026-10-23, 2026-10-15]
  confidence: Verified
```

### 2.5 Brand Entities - HISTORICAL PAID (outside Last 30, narrative wording)
```yaml
- entity_id: brand:hp
  type: Brand
  product: HP OmniBook 3 / Windows 11
  collab_type: HISTORICAL_PAID_LIKELY_VERIFIED_BY_WORDING
  evidence: Fetch narratives call 2026-09-30 reel "an HP advertisement" and 2026-09-29 carousel a "promotional advertisement" for HP OmniBook 3
  platform: Instagram
  dates: [2026-09-30, 2026-09-29]
  confidence: Likely
  note: Full caption not retrieved; wording in fetch is the evidence, not a #ad screenshot
- entity_id: brand:bluehost
  type: Brand
  product: Bluehost AI website builder
  collab_type: HISTORICAL_PAID_LIKELY_VERIFIED_BY_WORDING
  evidence: Fetch narrative says Bluehost "is shown as a sponsor" in kirana-store website-builder reel
  platform: Instagram
  date: 2026-09-15
  confidence: Likely
```

### 2.6 Brand Entities - LIKELY COMMERCIAL (B, Last 30 - full demo, no disclosure found, NOT proof of payment)
```yaml
- brand:airth | product: Clean-air ecosystem | date: 2026-11-23 | note: Bio link is Airth collection at check; link-in-bio CTA in reel
- brand:cricut | product: Crafting machine (Cricut-style) | date: 2026-11-27 | note: Full demo, DM-for-link CTA
- brand:asus | product: ProArt PX13 laptop | date: 2026-11-25
- brand:havells | product: Immersion water heater | date: 2026-11-18
- brand:tecno | product: TECNO store / CAMON 50, SPARK 50 Pro | date: 2026-11-11
- brand:avaada | product: 720 Wp solar panel | date: 2026-11-06
- brand:hisense | product: 75-inch UR8 RGB MiniLED TV | date: 2026-11-01
- brand:acer | product: Diwali laptop sale - Nitro/Predator/Aspire/Swift | date: 2026-10-30
- brand:instamart | product: Diwali electronics / Redmi A7 Pro 5G | date: 2026-10-23
- brand:scapia_axis_bank | product: Scapia Axis Bank Credit Card | date: 2026-10-09 | note: Caption in fetch is promotional travel-card copy
- brand:oneplus | product: OnePlus 15R / Buds 4, Great Indian Festival | date: 2026-10-08
- brand:wondershare | product: MobileTrans | date: 2026-10-04
- brand:nothing | product: Nothing Phone lineup, Flipkart Big Billion Days | date: 2026-10-02
- brand:meshy_ai | product: Meshy.ai 3D | date: 2026-11-04
- brand:kamingo | product: E-bike conversion motor | date: 2026-11-20
- brand:pova | product: POVA AI Buds Pro | date: 2026-10-13
- brand:unnamed_games_apps_gadgets | note: Several B rows are unnamed games / gadgets / apps with full demo + comment-for-link CTA - see Last 30 table
```

### 2.7 Organic / News Entities - NOT Paid (C)
```yaml
- entity_id: topic:apple_iphone_leak | date: 2026-11-21 | paid: false
- entity_id: topic:gta_6_tricks | date: 2026-11-21 | paid: false
- entity_id: topic:jio_ipo_explainer | date: 2026-10-21 | paid: false
- entity_id: topic:tcl_vs_samsung_miniled | date: 2026-10-15 | paid: false
- entity_id: post:personal_photo_carousel | date: 2026-11-09 | paid: false
```

### 2.8 Own-Site Claims - Self-reported, NOT independently verified
```yaml
- claim: "300+ brands & startups" in portfolio, "1000+ videos", "141.6M+ views" - own site, Unverified as independent fact
- claim: Testimonials attributed to Samsung and HP on own site - Unverified, no deal terms, do NOT treat as Verified paid deals
- claim: Audience India 94.0%, aged 25-34 43.8% YouTube; Instagram 18-24 35.0%, 25-34 28.6% - own site dashboard screenshots, Unverified
- claim: Started 2016, first video - own site story, Likely self-reported
```

## 3. Triples - Knowledge Graph

```text
creator:shivam_mishra | HAS_REAL_NAME | Shivam Mishra | Verified | Roster + profile + own site | 2026-11-28
creator:shivam_mishra | HAS_STAGE_NAME | MicrooTech007 | Verified | Instagram profile + own site | 2026-11-28
creator:shivam_mishra | HAS_INSTAGRAM | @microotech007 | Verified | Instagram profile | 2026-11-28
creator:shivam_mishra | HAS_YOUTUBE | @microotech007 | Verified | Own site + roster | 2026-11-28
creator:shivam_mishra | HAS_THREADS | @microotech007 | Verified | Content search Threads posts | 2026-11-28
creator:shivam_mishra | BELONGS_TO_TEAM | CAP | Verified | Roster | 2026-11-16
creator:shivam_mishra | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:shivam_mishra | CREATES_CATEGORY | Tech / Gadgets | Verified | Bio + content | 2026-11-28
creator:shivam_mishra | CREATES_CATEGORY | Smartphones | Verified | Own site + content | 2026-11-28
creator:shivam_mishra | CREATES_CATEGORY | AI Tools | Verified | Bio + content | 2026-11-28
creator:shivam_mishra | CREATES_CATEGORY | Smart Home | Verified | Own site + content | 2026-11-28
creator:shivam_mishra | CREATES_CATEGORY | EV Mobility | Verified | Own site + content | 2026-11-28
creator:shivam_mishra | CREATES_FORMAT | Instagram Reels - Hindi tech demo / review | Verified | Fetch 50 posts, Reels dominant | 2026-11-28
creator:shivam_mishra | CREATES_FORMAT | Comment-word-for-link CTA | Verified | Multiple reels: comment Calendar / recover / Blix / game etc | 2026-11-28
creator:shivam_mishra | HAS_PAID_BRAND_DEAL | brand:lenovo | Verified | Sponsored wording, 2026-10-23 + 2026-10-15 | 2026-10-23
creator:shivam_mishra | HAS_HISTORICAL_PAID_SIGNAL | brand:hp | Likely | Advertisement wording, 2026-09-30 + 2026-09-29 | 2026-09-30
creator:shivam_mishra | HAS_HISTORICAL_PAID_SIGNAL | brand:bluehost | Likely | Sponsor wording, 2026-09-15 | 2026-09-15
creator:shivam_mishra | HAS_LIKELY_BRAND_INTEGRATION | brand:airth | Likely | Full demo + bio link Airth, no #ad found | 2026-11-23
creator:shivam_mishra | HAS_LIKELY_BRAND_INTEGRATION | brand:acer | Likely | Full Diwali sale promo, no #ad found | 2026-10-30
creator:shivam_mishra | HAS_LIKELY_BRAND_INTEGRATION | brand:scapia_axis_bank | Likely | Full travel-card promo caption, no #ad found | 2026-10-09
creator:shivam_mishra | HAS_PUBLIC_BIZ_EMAIL | shivam@microotech007.com | Verified | Public Instagram bio | 2026-11-28
creator:shivam_mishra | HAS_AWARD_CLAIM | Tech Creator 2025 - NavaBharat | Verified as bio claim | Instagram bio | 2026-11-28
creator:shivam_mishra | HAS_BRAND_SAFETY_FLAG | Caution - dangerous DIY, misleading hacks, academic-evasion tool | Likely | See Section 6 | 2026-11-28
creator:shivam_mishra | HAS_CITY_CONFLICT | Indore (roster) vs Delhi (HashFame) | Conflict | See Section 7 | 2026-11-28
creator:shivam_mishra | IDEAL_FOR_CATEGORY | Tech, Smartphones, Gadgets, AI Tools, Smart Home, EV | Suggestion_NOT_Fact | Pitch suggestion - content + Lenovo/Airth signals | 2026-11-28
creator:shivam_mishra | COMPETES_WITH_BRAND | Lenovo competitors - CAUTION | Likely | Lenovo paid Oct 2026, check exclusivity/expiry before pitching HP/Dell/Asus laptop deals | 2026-11-28
```

### JSON for LLM ingestion
```json
{
  "creator_id": "creator_100_shivam_mishra",
  "name": "Shivam Mishra",
  "stage_name": "MicrooTech007",
  "handles": {"instagram": "@microotech007", "youtube": "@microotech007", "threads": "@microotech007"},
  "roster": {"type": "Exclusive", "team": "CAP", "location_roster": "Indore", "instagram_followers_roster_2026_11_16": 1205498, "youtube_subscribers_roster_2026_11_16": 805000},
  "current_metrics_checked_2026_11_28": {"instagram_followers": 1200000, "instagram_posts": 550, "instagram_verified": true, "public_biz_email": "shivam@microotech007.com"},
  "city": {"status": "CONFLICT", "roster": "Indore", "web": "Delhi, Delhi"},
  "categories": ["Tech", "Gadgets", "Smartphones", "AI Tools", "Smart Home", "EV Mobility", "Laptops", "TVs & Audio"],
  "languages": ["Hindi", "English", "Hinglish"],
  "verified_paid_last30": [{"brand": "Lenovo", "product": "Yoga Slim 7X", "dates": ["2026-10-23", "2026-10-15"]}],
  "historical_paid_signals": [{"brand": "HP", "product": "OmniBook 3", "dates": ["2026-09-30", "2026-09-29"]}, {"brand": "Bluehost", "product": "AI website builder", "date": "2026-09-15"}],
  "last30_counts": {"A_verified_paid": 2, "B_likely_commercial_no_disclosure": 23, "C_not_sponsored": 5, "total": 30},
  "brand_safety": "Caution",
  "dob_age_pronouns": "UNKNOWN - not publicly stated"
}
```

## 4. Last 30 Instagram - DATE | URL | BRAND | TYPE
# A=Verified Paid (#ad / paid partnership / sponsored / use code). B=Likely (full demo, no disclosure found - NOT proof of payment). C=Not Sponsored. First 30 from fetch, newest first.

| DATE | URL | BRAND | TYPE |
|---|---|---|---|
| 2026-11-27 | https://www.instagram.com/reel/DgPf3NNxEJ7/ | Cricut (crafting machine) | B |
| 2026-11-25 | https://www.instagram.com/reel/DgKVdUfyPRf/ | ASUS - ProArt PX13 | B |
| 2026-11-25 | https://www.instagram.com/reel/DgJxxivIfY3/ | Unnamed instant hot-water tap | B |
| 2026-11-23 | https://www.instagram.com/reel/DgE6SAPINTI/ | Airth - clean-air ecosystem | B |
| 2026-11-23 | https://www.instagram.com/reel/DgExFVmIN7i/ | Unnamed mafia mobile game | B |
| 2026-11-21 | https://www.instagram.com/reel/DgAOtoqxCg-/ | Apple - iPhone lineup leak / news | C |
| 2026-11-21 | https://www.instagram.com/p/Df_84tYkdMW/ | GTA 6 - tricks carousel | C |
| 2026-11-21 | https://www.instagram.com/reel/Df_jaclS4wP/ | Unnamed mobile game (200 MB) | B |
| 2026-11-20 | https://www.instagram.com/reel/Df85GL3SOEb/ | Kamingo - e-bike motor | B |
| 2026-11-19 | https://www.instagram.com/reel/Df6UD8Iq9sS/ | Unnamed 2TB pocket storage | B |
| 2026-11-18 | https://www.instagram.com/reel/Df4nWpBKBG0/ | Winter gadgets (3 products) | B |
| 2026-11-18 | https://www.instagram.com/reel/Df37bvtKXwT/ | Havells - immersion heater | B |
| 2026-11-17 | https://www.instagram.com/reel/Df16RohRYyC/ | Unnamed keychain lighter | B |
| 2026-11-17 | https://www.instagram.com/reel/Df1UZ91xhZw/ | Unnamed truck / sand-mafia game | B |
| 2026-11-11 | https://www.instagram.com/reel/DfmTmBnR11W/ | TECNO - store / CAMON 50 / SPARK 50 Pro | B |
| 2026-11-09 | https://www.instagram.com/p/DfhuTZYiGhH/ | Personal photo carousel - no brand | C |
| 2026-11-06 | https://www.instagram.com/reel/DfZZYIsx0qF/ | Avaada - 720 Wp solar panel | B |
| 2026-11-04 | https://www.instagram.com/reel/DfTsjYgIMXn/ | Meshy.ai - 3D model tool | B |
| 2026-11-01 | https://www.instagram.com/reel/DfMyhq9RwUc/ | Hisense - 75-inch UR8 TV | B |
| 2026-10-30 | https://www.instagram.com/reel/DfHBm65xqoY/ | Acer - Diwali laptop sale | B |
| 2026-10-23 | https://www.instagram.com/reel/De1RnhFxqkn/ | Instamart / Redmi A7 Pro 5G - Diwali | B |
| 2026-10-23 | https://www.instagram.com/reel/De1L2_aiTJf/ | Lenovo - Yoga Slim 7X | A |
| 2026-10-21 | https://www.instagram.com/reel/DewfoEjIOEa/ | Jio Platforms - IPO explainer | C |
| 2026-10-15 | https://www.instagram.com/reel/Degy4xVCAOk/ | Lenovo - Yoga Slim 7X | A |
| 2026-10-15 | https://www.instagram.com/reel/DegWzZ6onH0/ | TCL / Samsung - Mini LED dispute | C |
| 2026-10-13 | https://www.instagram.com/reel/Deb1tsSonWC/ | POVA - AI Buds Pro | B |
| 2026-10-09 | https://www.instagram.com/reel/DeRR0-gIHXM/ | Scapia / Axis Bank - travel credit card | B |
| 2026-10-08 | https://www.instagram.com/reel/DeO-k07ItT4/ | OnePlus - 15R / Buds 4, Great Indian Festival | B |
| 2026-10-04 | https://www.instagram.com/reel/DeENbU3xTl-/ | Wondershare - MobileTrans | B |
| 2026-10-02 | https://www.instagram.com/reel/Dd_qKZIRSQk/ | Nothing - Phone lineup, Big Billion Days | B |

**Last 30 counts: A = 2, B = 23, C = 5, Total = 30, Match = YES.**
**Verified Paid in Last 30: Lenovo Yoga Slim 7X only (2 posts). All B rows are Likely commercial, NOT Verified payment.**

## 5. Content DNA - For Chatbot Retrieval

- Instagram: Hindi tech demos / reviews, fast spec rundown, sale / launch angle, comment-word-for-link CTA (comment Calendar / game / etc for DM link), link-in-bio CTA.
- Signature formats: Full product demo, sale promo (Diwali / Great Indian Festival / Big Billion Days), app / AI-tool tutorial, phone launch review, game promo.
- Other content in fetch (31-50): HP ad, Bluehost sponsor, StudySolutions / Turnitin-evasion demos, Fulltrack AI cricket, Sony gift unboxing, recharge-hack skits, QR-scam explainer, Meshy, Mercedes e-bike, Apple speculative lineup.
- Content search examples: Never Ending Calendar (2026-04-06), Wondershare Recoverit (2026-03-06), Nothing 4a (2026-03-21), DoorVi QR doorbell (2026-01-19), Samsung voice-input hack (2026-01-22), E-Motorad Doodle e-bike (2025-12-27), Realme P4 Power #unsponsored claim (2026-01-24), Qubo camera - caption said "Unsponsored @myqubo but you can Sponsor us" (2026-05-01), Blix gadget (2026-04-03).
- Note: #unsponsored / Unsponsored claims in individual posts do NOT prove other posts are unsponsored. Each post judged on its own evidence.
- Own site positioning: "I turn Product into Brand", Dedicated Reviews, Viral Reels & Shorts, Integrated Segments, Ambassadorship / category exclusivity - self-reported services, not deal proof.

## 6. Brand Safety - Structured

```yaml
brand_safety: Caution
flags:
  - id: flag_001
    date: 2026-11-25
    url: https://www.instagram.com/reel/DgJxxivIfY3/
    issue: Dangerous DIY - bucket of liquid lit on fire, bathing with heated water, then pivots to hot-water tap promo
    impact: Do not replicate; safety review for home / appliance brands
  - id: flag_002
    date: 2026-09-15
    url: https://www.instagram.com/reel/DdTPoCPI--K/
    issue: Bluehost sponsor in kirana-store website story - commercial, not safety, but disclosure was sponsor-wording only
    impact: Check disclosure compliance
  - id: flag_003
    date: 2026-09-22
    url: https://www.instagram.com/reel/DdliHiAo-fc/
    issue: StudySolutions demo - Turnitin Similarity / AI Check + Humanizer to evade AI detection
    impact: HIGH risk for education / EdTech brands - academic-integrity concern
  - id: flag_004
    date: 2026-09-18
    url: https://www.instagram.com/reel/DdbcxkXoNsh/
    issue: Same StudySolutions / Humanizer theme, second post
    impact: Same as flag_003
  - id: flag_005
    date: 2026-09-15
    url: https://www.instagram.com/reel/DdS6tTCI4vN/
    issue: Recharge-hack skit - USSD codes claimed to give free data / plans on Airtel / Vi / Jio
    impact: Misleading-claim risk for telco / finance brands; verify before pitch
  - id: flag_006
    date: 2026-09-14
    url: https://www.instagram.com/reel/DdQnujpoZfO/
    issue: Same recharge-hack theme, Jio 10 GB claim
    impact: Same as flag_005
  - id: flag_007
    date: 2026-03-20
    url: https://www.instagram.com/reel/DWGOqigCBY1/
    issue: War / internet-shutdown fear framing - Dubai missile-attack visual, "WORLD HAS NO INTERNET!!"
    impact: Anxiety-inducing framing; sensitive for some brands
  - id: flag_008
    date: 2026-11-23
    url: https://www.instagram.com/reel/DgExFVmIN7i/
    issue: Mafia / crime game - gang building, weapons, police chases
    impact: Crime-game content; review for family-friendly brands
controversies_found: NONE in news search for THIS creator - Kanpur Lamborghini Shivam Mishra news is a DIFFERENT person, REJECTED, see Section 7
apologies_found: NONE
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Exact DOB / Age | UNKNOWN | Bio + own site + web search + content | No DOB/age publicly stated by creator. One fetch narrative called presenter "28-year-old" and another called him a "28-year-old South Asian male" - that is vision-model / unconfirmed inference, NOT a creator statement. REJECTED as age proof. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated. Do not assume from content. |
| Current city | CONFLICT | Roster Indore vs HashFame Delhi | Roster says Indore, HashFame listing says Delhi, Delhi. No city in bio. Do not use either as Verified. |
| Hometown / Education / Height | UNKNOWN | Bio + own site + search | No hometown, degree, or height stated. Own site story mentions 2016 start, no school/college. |
| Manager | UNKNOWN | Bio + HashFame | Bio has no manager. HashFame says Self Managed - Unverified third-party, not creator statement. |
| TikTok / Snapchat / Facebook | UNKNOWN | Search + profile | No verified handles found. Do not invent. |
| YouTube Last 30 paid audit | PARTIAL | Web search MicrooTech #ad / sponsored | No specific YouTube #ad found in web search. Full YouTube 30 descriptions not scraped. Historical Paid for YouTube = UNKNOWN, not zero. |
| Instagram full captions | PARTIAL | Fetch + view_posts sample | Captions largely not returned in fetch; narratives used as proxy. Lenovo sponsored wording came from narratives, not caption screenshots. Manual caption check needed for B rows to upgrade/downgrade. |
| Kanpur Lamborghini Shivam Mishra | REJECTED - DIFFERENT PERSON | Web search Shivam Mishra | News about Shivam Mishra, son of KK Mishra, tobacco businessman, Kanpur Lamborghini crash, is a DIFFERENT Shivam Mishra. Do NOT attach to this creator. No link in bio / content / own site. |
| Other Shivam Mishra profiles | REJECTED | Web search | @shi.vammishra97, @05_shivam, @mshivam259, CA Shivam Mishra, etc are different people. REJECTED. |
| Income / Net worth trackers | UNVERIFIED | Hafi / Branzly / Klip Kanvas | Estimates ($10k-$14k IG income, sponsorship per video estimates) are tracker estimates, NOT reported income. Do NOT quote as fact. |
| Audience demographics | UNVERIFIED | Own site only | Own site claims India 94%, age splits - self-reported dashboard screenshots, not independent. Mark Unverified. |
| Rates / Availability | UNKNOWN | Bio + own site | Own site says "Book Your Dates" but no rate card published. Only public biz email found. |

**Rule:** If a fact is UNKNOWN, list search + rejected candidate. UNKNOWN without search log is not allowed.

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Shivam worked with any brand before? A: Verified Paid in Last 30 IG: Lenovo Yoga Slim 7X, 2 posts, Oct 2026, sponsored wording. Historical signals: HP OmniBook 3 (Sep 2026, advertisement wording) and Bluehost (Sep 2026, sponsor wording). Many other B posts are Likely commercial demos, NOT Verified payment.
- Q: What is his main content? A: Hindi tech demos / reviews - smartphones, gadgets, AI tools, smart home, EV. Comment-word-for-link CTA is signature.
- Q: Is he safe for a family brand? A: Caution - review dangerous DIY (Nov 2026), recharge-hack claims, StudySolutions academic-evasion posts, mafia-game content before pitch.
- Q: Where is he based? A: CONFLICT - Roster Indore vs HashFame Delhi. Do not use either as Verified.
- Q: How to contact? A: Public biz email in bio. Internal roster contact is internal only.
- Q: Is he the Kanpur Lamborghini Shivam Mishra? A: NO - different person, rejected. Do not attach that news to this creator.
- Q: How old is he? A: UNKNOWN - no DOB/age publicly stated. Do not use vision-model age guess.

## 9. Audit + Counts

- Instagram fetch: Fetched = 50, Own = 50 (all rows in fetch were @microotech007), Paid A = 2 (both in First 30), Paid B in fetch 50 = see note, C in fetch 50 = not fully classified - only First 30 fully classified.
- First 30 IG: A = 2, B = 23, C = 5, Total = 30, Match = YES.
- YouTube paid sample: Checked = web search only, Paid = 0 found, Confidence = Partial - full YouTube Last 30 NOT scraped.
- Historical Paid (outside Last 30, IG fetch 31-50): HP = 2 posts (2026-09-30, 2026-09-29), Bluehost = 1 post (2026-09-15), Confidence = Likely by narrative wording.
- COUNT_MISMATCH_FLAG: NONE for IG First 30. FLAG for YouTube Last 30 - PARTIAL, not full 30.
- Changed counts: First run for this creator, no re-run.
- Missing / UNKNOWN list: See Section 7.
- MISSING_URL_TO_VERIFY: Full YouTube 30 descriptions, full Instagram captions for all B rows, Airth deal terms, Lenovo deal terms.

## 10. Sources

- Roster baseline 16 Nov 2026 - internal file: Exclusive, Team CAP, Loc Indore, IG 1,205,498, YT 805,000.
- Instagram profile fetched 28 Nov 2026 - 1.2M followers, 540 following, 550 posts, verified, bio with Tech Creator 2025 NavaBharat + public email.
- Instagram fetch 50 posts - 2024-01-01 to 2026-11-27, sorted creation_time DESC, First 30 classified A/B/C.
- Content search - 20 results, incl Airth, Lenovo, HP, Bluehost, StudySolutions, recharge, Qubo Unsponsored claim, Realme #unsponsored claim.
- Web search - microotech007 Instagram / YouTube / #ad / sponsored - own site, Klip Kanvas, HashFame, Afleau, Hafi (estimates).
- Own site microotech007.com - fetched 28 Nov 2026 - Shivam Mishra, "I turn Product into Brand", 806K+ YT, services, Samsung/HP testimonials (self-reported).
- Web search - Kanpur Lamborghini Shivam Mishra - REJECTED as different person.
- YouTube #ad search - 0 specific #ad results found, Partial.

---
# END OF FILE - This file is the single source of truth for Creator 100 for chatbot ingestion.
