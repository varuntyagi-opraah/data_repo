---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 103
# File format: Markdown + YAML frontmatter + Triples + JSON. Designed for RAG / chatbot ingestion.
# Rule: UNKNOWN = searched, not found, or found candidate REJECTED as different person. Never invented.
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16 (as supplied in task)
# Creator ID: creator_103_manshika_ghai
id: creator_103_manshika_ghai
type: creator
name: Manshika Ghai
stage_names: ["Manshika ghai", "Noor"]
handles:
  instagram: "@manshika.ghai.06"
  youtube: "@manshikaghai"
  snapchat: "manshikaghai.30"
  tiktok: UNKNOWN
  twitter_x: UNKNOWN
roster:
  type: Exclusive
  team: OpenAI
  location_roster: Jalandhar
  instagram_followers_roster_2026_11_16: 92062
  youtube_subscribers_roster_2026_11_16: 165
  management: UNKNOWN
  dedup_status: UNKNOWN
  dedup_checked: 2026-11-28
current_metrics_checked_2026_11_28:
  instagram_followers: 91000
  instagram_following: 320
  instagram_posts_profile_count: 45
  instagram_bio: "ੴ"
  instagram_website: "http://wishlink.com/manshikaghai"
  instagram_country_account_based_in: India
  youtube_subscribers_current: UNKNOWN
  youtube_total_views: UNKNOWN
  youtube_videos: UNKNOWN
confidence_policy: "Verified = roster or own post/profile or tracker with date. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 103 - Manshika Ghai - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_103_manshika_ghai | Verified | roster (task) | 2026-11-16 |
| real_name | Manshika Ghai | Verified | roster + Instagram profile | 2026-11-28 |
| display_name | Manshika ghai | Verified | Instagram profile | 2026-11-28 |
| alias | Noor | Likely | Socialveins result lists display name Noor for @manshika.ghai.06; also content_search author display | 2026-11-28 |
| instagram_handle | @manshika.ghai.06 | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | @manshikaghai | Verified | roster (task) | 2026-11-16 |
| snapchat_handle | manshikaghai.30 | Likely | Wishlink page lists Snapchat handle | 2026-11-28 |
| wishlink_handle | @manshikaghai | Verified | Wishlink page + Instagram bio link | 2026-11-28 |
| type | Exclusive | Verified | roster (task) | 2026-11-16 |
| team | OpenAI | Verified | roster (task) - roster team label only, NOT proof of employment by OpenAI | 2026-11-16 |
| current_city | CONFLICT - Roster Jalandhar vs Socialveins Delhi | Conflict | See Section 7 | 2026-11-28 |
| hometown | UNKNOWN | Unknown | No verified hometown stated | 2026-11-28 |
| age_note | Adult - own post says 2005 baby turning 21 in Oct 2026 post | Likely | Own Instagram reel 2026-10-03 narrative | 2026-10-03 |
| exact_dob | UNKNOWN | Unknown | Post date is NOT proof of birthday date; two birthday posts on different dates in Oct 2026 | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| languages | Hindi + English + Punjabi/Hinglish | Likely | Content narratives: Hindi, English, Punjabi audio/captions | 2026-11-28 |
| primary_category | Fashion | Verified | Roster-adjacent content: fashion hauls, ethnic wear, GRWM, outfit showcases | 2026-11-28 |
| secondary_categories | Beauty, Makeup, Skincare, Lifestyle | Verified | Content narratives: makeup tutorials, skincare routines, lip-combo series | 2026-11-28 |
| manager | UNKNOWN | Unknown | No manager in bio/profile found | 2026-11-28 |
| public_biz_contact | Wishlink - DM for paid collaboration & shoots | Verified | Wishlink page, public | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier, not reproduced here | 2026-11-16 |
| brand_safety | Caution | Likely | See Section 6 | 2026-11-28 |
| minor_status | NOT MINOR - adult per own turning-21 post | Likely | Own post 2026-10-03 | 2026-10-03 |

## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:manshika_ghai
type: Creator
name: Manshika Ghai
aliases: [Manshika ghai, Noor]
handles:
  instagram: manshika.ghai.06
  youtube: manshikaghai
  snapchat: manshikaghai.30
  wishlink: manshikaghai
team: OpenAI
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: manshika.ghai.06
  followers_2026_11_16: 92062
  followers_2026_11_28: 91000
  following_2026_11_28: 320
  posts_profile_count_2026_11_28: 45
  bio: "ੴ"
  website: http://wishlink.com/manshikaghai
  country_account_based_in: India
- entity_id: platform:youtube
  type: Platform
  handle: manshikaghai
  subscribers_2026_11_16: 165
  subscribers_current: UNKNOWN
  total_views: UNKNOWN
  videos: UNKNOWN
- entity_id: platform:wishlink
  type: Platform
  handle: manshikaghai
  followers_on_wishlink_page: 93
  products_listed_on_wishlink_page: 92
  shoppers_on_wishlink_page: 55
  note: Wishlink figures are page figures at check, not Instagram followers
```

### 2.3 City Entity - CONFLICT
```yaml
entity_id: place:jalandhar_vs_delhi
type: CityConflict
roster_value: Jalandhar
web_value: Delhi - Socialveins lists creator as based in Delhi, India
confidence: Conflict
action: NEEDS_MANUAL_CHECK - do not use either as Verified for shoot planning
exact_address: UNKNOWN_NEVER_COLLECT
```

### 2.4 Brand Entities - LIKELY PAID (B), NO VERIFIED PAID (A) FOUND
```yaml
- entity_id: brand:samsung
  type: Brand
  product: Samsung Galaxy Z Fold8 Ultra / Galaxy Z Fold8
  collab_type: LIKELY_PAID_B
  evidence: Full in-store promotional walkthrough, tagged @unicomretail32 in content_search, no #ad found in available caption/narrative
  post: 2026-11-10 https://www.instagram.com/reel/DfjQzSbSnhz/
- entity_id: brand:novology
  type: Brand
  product: Novology Acne Deep Cleansing Cleanser
  collab_type: LIKELY_PAID_B
  evidence: Full single-brand testimonial, before/after, comment-for-link, no #ad found
  post: 2026-11-06 https://www.instagram.com/reel/DfZ6Zg2v87T/
- entity_id: brand:dove
  type: Brand
  product: Dove Nourishing Bodywash
  collab_type: LIKELY_PAID_B
  evidence: Full single-brand testimonial, time-stamped hydration shots, comment-for-link, no #ad found
  post: 2026-10-09 https://www.instagram.com/reel/DeRvVF6JSrV/
- entity_id: brand:solved_skin
  type: Brand
  product: SOLVED Skin Rapid Clear Facewash
  collab_type: LIKELY_PAID_B_HISTORICAL
  evidence: Single-brand testimonial, Day 1-3 clips, outside Last 30, no #ad found
  post: 2026-09-02 https://www.instagram.com/reel/DcybyhXPLsS/
- entity_id: brand:house_of_shrusha
  type: Brand
  product: House of Shrusha kurta sets
  collab_type: LIKELY_PAID_B_HISTORICAL
  evidence: Single-brand haul/style video, tagged @houseofshrusha, comment-for-link, no #ad found
  post: 2026-04-07 https://www.instagram.com/reel/DW1a0KEj3Ge/
- entity_id: brand:mars_cosmetics
  type: Brand
  product: MARS lip combo - lip liner + lip gloss
  collab_type: LIKELY_PAID_B_HISTORICAL
  evidence: Dedicated series ep.1, tags marscosmetics, no #ad found
  post: 2025-07-25 https://www.instagram.com/reel/DMiMV5_O3mG/
```

### 2.5 Product Entities - Organic / Multi-Brand Routine, NOT Classified Paid
```yaml
- entity_id: product:multi_brand_makeup_tutorial
  type: ProductGroup
  mention_type: ORGANIC_OR_UNCONFIRMED_ROUTINE
  products_named: [Too Faced, LOreal Paris, Charlotte Tilbury, HUDA BEAUTY, DIOR, Rare Beauty]
  posts: 2026-10-11 soft-glam tutorials - multi-brand, not single-brand dedicated demo, classified C
- entity_id: product:multi_brand_skincare_routine
  type: ProductGroup
  mention_type: ORGANIC_OR_UNCONFIRMED_ROUTINE
  products_named: [The Ordinary, Cetaphil, Bioderma, The Face Shop, Pilgrim, Olay, Vaseline]
  posts: 2026-10-02 festive routine, 2026-08-20 morning routine - multi-brand, classified C
- entity_id: product:itachikankari
  type: BrandTag
  mention_type: TAGGED_ONLY_UNCONFIRMED
  post: 2025-06-27 pink suit reel, tagged @itachikankari.in, brand account answered link questions in comments
  paid: UNKNOWN - not full single-brand demo in narrative, do not count as B
```

### 2.6 Collaborator Entities
```yaml
- entity_id: person:diksha_nailstudio
  type: CreatorCollab
  relationship: TAGGED in Navratri reel 2026-10-14
  paid: UNKNOWN
- entity_id: org:unicomretail32
  type: RetailerTag
  relationship: TAGGED in Samsung reel 2026-11-10
  paid: UNKNOWN - tag alone is not proof of payment
- entity_id: person:naazrahal
  type: PersonTag
  relationship: Tagged in highlight 2026-08-25
  paid: UNKNOWN
```

## 3. Triples (Subject - Predicate - Object | Confidence | Source | Date)

- creator:manshika_ghai - HAS_INSTAGRAM_HANDLE - @manshika.ghai.06 | Verified | Instagram profile | 2026-11-28
- creator:manshika_ghai - HAS_YOUTUBE_HANDLE - @manshikaghai | Verified | Roster | 2026-11-16
- creator:manshika_ghai - IS_TYPE - Exclusive | Verified | Roster | 2026-11-16
- creator:manshika_ghai - IS_TEAM - OpenAI (roster label) | Verified | Roster | 2026-11-16
- creator:manshika_ghai - HAS_ROSTER_CITY - Jalandhar | Verified | Roster | 2026-11-16
- creator:manshika_ghai - HAS_CONFLICT_CITY - Delhi (Socialveins) | Likely | Web search | 2026-11-28
- creator:manshika_ghai - HAS_BIO - ੴ | Verified | Instagram profile | 2026-11-28
- creator:manshika_ghai - LINKS_TO - Wishlink manshikaghai | Verified | Instagram profile + Wishlink | 2026-11-28
- creator:manshika_ghai - SOLICITS - Paid collaboration & shoots via Wishlink DM | Verified | Wishlink page | 2026-11-28
- creator:manshika_ghai - POSTED - Samsung Fold8 reel 2026-11-10 | Verified | Fetch + view_posts | 2026-11-28
- creator:manshika_ghai - POSTED - Novology reel 2026-11-06 | Verified | Fetch + view_posts | 2026-11-28
- creator:manshika_ghai - POSTED - Dove reel 2026-10-09 | Verified | Fetch + view_posts | 2026-11-28
- creator:manshika_ghai - POSTED - Turning-21 reel 2026-10-03 | Likely | Fetch narrative | 2026-10-03
- creator:manshika_ghai - HAS_VERIFIED_PAID_A - NONE_FOUND | Verified (search result) | Fetch 50 + web search #ad | 2026-11-28
- creator:manshika_ghai - HAS_LIKELY_PAID_B_LAST30 - 3 | Verified (classification) | Fetch first 30 | 2026-11-28

## 4. JSON - Machine-Readable Summary

```json
{
  "creator_id": "creator_103_manshika_ghai",
  "name": "Manshika Ghai",
  "handles": {
    "instagram": "@manshika.ghai.06",
    "youtube": "@manshikaghai",
    "snapchat": "manshikaghai.30",
    "wishlink": "@manshikaghai",
    "tiktok": "UNKNOWN",
    "twitter_x": "UNKNOWN"
  },
  "roster": {
    "type": "Exclusive",
    "team": "OpenAI",
    "location_roster": "Jalandhar",
    "instagram_followers_roster_2026_11_16": 92062,
    "youtube_subscribers_roster_2026_11_16": 165
  },
  "current_metrics_checked_2026_11_28": {
    "instagram_followers": 91000,
    "instagram_following": 320,
    "instagram_posts_profile_count": 45,
    "youtube_subscribers_current": "UNKNOWN"
  },
  "categories": ["Fashion", "Beauty", "Makeup", "Skincare", "Lifestyle"],
  "tags": ["fashion", "beauty", "makeup", "skincare", "ethnic-wear", "grwm", "lip-combo", "lifestyle", "festive", "ugc"],
  "city": "CONFLICT_Jalandhar_vs_Delhi",
  "age_note": "Adult - 2005 baby turning 21 in own Oct 2026 post; exact DOB UNKNOWN",
  "gender_pronouns": "UNKNOWN",
  "paid": {
    "verified_paid_A_last30": 0,
    "likely_paid_B_last30": 3,
    "not_sponsored_C_last30": 27,
    "last30_total": 30,
    "verified_paid_A_all_checked": 0,
    "likely_paid_B_all_known": 6,
    "likely_paid_B_brands": ["Samsung", "Novology", "Dove", "SOLVED Skin", "House of Shrusha", "MARS Cosmetics"]
  },
  "brand_safety": "Caution",
  "contact_public": "Wishlink DM for paid collaboration & shoots",
  "sources_checked": "2026-11-28"
}
```

## 4D. Last 30 Instagram - DATE | URL | BRAND | TYPE (A/B/C)

Definition: Last 30 = first 30 records returned by fetch_posts (IG, @manshika.ghai.06, since 2024-01-01, limit 50), in return order. Highlights are included as returned and marked HIGHLIGHT; they carry no brand evidence in available caption/narrative. A = Verified Paid (#ad / paid partnership / sponsored / use code). B = Likely (single-brand full demo, no disclosure found). C = Not Sponsored (no single-brand full demo / no brand evidence).

| DATE | URL | BRAND | TYPE |
|---|---|---|---|
| 2026-11-20 | https://www.instagram.com/stories/highlights/17955530057329950/?story_media_id=4034490949010255048 | None - HIGHLIGHT | C |
| 2026-11-20 | https://www.instagram.com/stories/highlights/17996156803585020/?story_media_id=4034159067073017897 | None - HIGHLIGHT | C |
| 2026-11-20 | https://www.instagram.com/stories/highlights/18034035520397125/?story_media_id=4034154804670161378 | None - HIGHLIGHT | C |
| 2026-11-20 | https://www.instagram.com/stories/highlights/17930068076576341/?story_media_id=4034147468236917964 | None - HIGHLIGHT | C |
| 2026-11-18 | https://www.instagram.com/stories/highlights/17955530057329950/?story_media_id=4033268924652949861 | None - HIGHLIGHT | C |
| 2026-11-10 | https://www.instagram.com/reel/DfjQzSbSnhz/ | Samsung Galaxy Z Fold8 Ultra / Fold8 | B |
| 2026-11-09 | https://www.instagram.com/reel/Dfhe7NLqCEE/ | None | C |
| 2026-11-09 | https://www.instagram.com/stories/highlights/17996156803585020/?story_media_id=4026076068859312322 | None - HIGHLIGHT | C |
| 2026-11-08 | https://www.instagram.com/reel/DfejCl7Bjff/ | None | C |
| 2026-11-08 | https://www.instagram.com/p/DfeUE7GijiD/ | None | C |
| 2026-11-07 | https://www.instagram.com/reel/DfcNdWaPihg/ | None | C |
| 2026-11-06 | https://www.instagram.com/reel/DfZ6Zg2v87T/ | Novology Acne Deep Cleansing Cleanser | B |
| 2026-11-04 | https://www.instagram.com/stories/highlights/17955530057329950/?story_media_id=4022513267297709270 | None - HIGHLIGHT | C |
| 2026-11-01 | https://www.instagram.com/reel/DfMnk2wvjZj/ | None | C |
| 2026-10-30 | https://www.instagram.com/p/DfHyNRBE8cd/ | None - birthday carousel | C |
| 2026-10-29 | https://www.instagram.com/stories/highlights/17955530057329950/?story_media_id=4018212694457007756 | None - HIGHLIGHT | C |
| 2026-10-18 | https://www.instagram.com/reel/Deo5p3qvFVm/ | None | C |
| 2026-10-16 | https://www.instagram.com/reel/DejyZZdvpat/ | None - Garba GRWM | C |
| 2026-10-14 | https://www.instagram.com/reel/Deey74Zvxhi/ | Diksha_nailstudio - tagged only | C |
| 2026-10-11 | https://www.instagram.com/reel/DeW5RbGvtyh/ | Multi-brand makeup tutorial | C |
| 2026-10-11 | https://www.instagram.com/reel/DeW4VxovEQR/ | Multi-brand makeup tutorial | C |
| 2026-10-11 | https://www.instagram.com/reel/DeVVI_Av6uB/ | None | C |
| 2026-10-10 | https://www.instagram.com/p/DeUFmWoDzsJ/ | None | C |
| 2026-10-09 | https://www.instagram.com/reel/DeRvVF6JSrV/ | Dove Nourishing Bodywash | B |
| 2026-10-08 | https://www.instagram.com/reel/DePJ3AKPGH9/ | None | C |
| 2026-10-06 | https://www.instagram.com/reel/DeIEpvYzA6U/ | None | C |
| 2026-10-03 | https://www.instagram.com/reel/DeCWhaTvuuv/ | None - turning-21 birthday | C |
| 2026-10-02 | https://www.instagram.com/stories/highlights/17955530057329950/?story_media_id=3999071823232746523 | None - HIGHLIGHT | C |
| 2026-10-02 | https://www.instagram.com/reel/Dd_X4ygPJSM/ | Multi-brand skincare routine | C |
| 2026-09-29 | https://www.instagram.com/reel/Dd4ODCNvfJl/ | None - letters / gifts | C |

Last 30 counts: A = 0, B = 3, C = 27, Total = 30, Match = YES.

### Historical Paid (Outside Last 30) - B Only, No A
| DATE | URL | BRAND | TYPE |
|---|---|---|---|
| 2026-09-02 | https://www.instagram.com/reel/DcybyhXPLsS/ | SOLVED Skin Rapid Clear Facewash | B |
| 2026-04-07 | https://www.instagram.com/reel/DW1a0KEj3Ge/ | House of Shrusha kurta sets | B |
| 2025-07-25 | https://www.instagram.com/reel/DMiMV5_O3mG/ | MARS Cosmetics lip combo | B |

### YouTube Paid Audit
- YouTube channel @manshikaghai: roster subs 165 on 2026-11-16. Web search for channel + #ad returned no isolatable channel page / no #ad proof. YouTube page did not open in browser tool.
- YouTube Last 30 paid: UNKNOWN / PARTIAL - not scraped, do not claim 0 paid on YouTube.
- No Verified Paid (A) found on YouTube in searches performed.

## 5. Content DNA - For Chatbot Retrieval

- Instagram: Fashion + beauty + lifestyle. Signature: ethnic-wear showcases (lehenga, kurta sets, anarkali), GRWM / festive GRWM (Garba, Navratri, Janmashtami Radha look), makeup tutorials (soft glam), skincare routines, lip-combo series, lip-sync / transition reels, birthday / outing carousels.
- Formats: Reels dominant, carousels, Highlights (9 of first 30 returned were Highlights), lip-sync, testimonials with comment-for-link CTA.
- Commercial pattern: Single-brand testimonial reels end with comment-for-link; Wishlink storefront lists 92 products / 93 followers / 55 shoppers on Wishlink page at check; Wishlink bio says DM for paid collaboration & shoots.
- Audience signals: Comments repeatedly ask for dress / product links, praise looks / styling, ask for outfit sources (H&M, Myntra mentioned in replies in one carousel). No audience demographic split available.
- Top engagement in fetch 50: Dance reel 2026-09-11 (140K likes, 4.5K comments in fetch), lehenga / birthday carousels 3K-6K likes, Samsung reel 1.5K likes.
- YouTube: UNKNOWN content DNA - roster only gives handle + 165 subs. Do not invent YouTube topics from generic search results (those results mixed many unrelated channels).

## 6. Brand Safety - Structured

```yaml
brand_safety: Caution
flags:
  - id: flag_001
    date: 2026-11-10
    url: https://www.instagram.com/reel/DfjQzSbSnhz/
    issue: Samsung full promotional demo with no #ad / paid-partnership disclosure found in available caption/narrative
    impact: Disclosure compliance check before any tech / retail pitch
  - id: flag_002
    date: 2026-11-06
    url: https://www.instagram.com/reel/DfZ6Zg2v87T/
    issue: Skincare efficacy claim - visible difference in 2-4 days, before/after, no disclosure found
    impact: Health/beauty claim + disclosure review for skincare brands
  - id: flag_003
    date: 2026-10-09
    url: https://www.instagram.com/reel/DeRvVF6JSrV/
    issue: Dove testimonial with lasting-hydration claim, comment-for-link, no disclosure found
    impact: Same disclosure review
  - id: flag_004
    date: 2026-10-18
    url: https://www.instagram.com/reel/Deo5p3qvFVm/
    issue: Lighter flame near hand in opening scene
    impact: Fire-safety review for family / kids brands
  - id: flag_005
    date: 2026-10-10
    url: https://www.instagram.com/p/DeUFmWoDzsJ/
    issue: Holds wine glass with reddish cocktail in carousel
    impact: Alcohol-adjacent visual, review for alcohol-free / family brands
  - id: flag_006
    date: 2026-09-10
    url: https://www.instagram.com/reel/DdHHEEuypii/
    issue: Theatrical monologue insulting men, strong language in narrative
    impact: Tone check - insult / profanity, review before pitch
  - id: flag_007
    date: 2026-09-10
    url: https://www.instagram.com/reel/DdHG1lgP3aL/
    issue: Same monologue format while applying makeup, strong language in narrative
    impact: Same as above
controversies_found: NONE in news/web search performed
apologies_found: NONE
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected |
|---|---|---|---|
| Exact DOB | UNKNOWN | Own turning-21 reel 2026-10-03 + birthday carousel 2026-10-30 | Turning-21 implies birth year ~2005, but post date != birthday date. Two birthday posts on different Oct dates, do not infer exact date. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated by creator. Do not assume. |
| Current city verified | CONFLICT | Roster Jalandhar vs Socialveins Delhi | Both sources disagree. Needs manual check with creator. City-level only, never exact address. |
| Hometown | UNKNOWN | Bio + content + roster | Roster city != hometown proof. No hometown stated. |
| Manager | UNKNOWN | Bio + Wishlink + profile | No manager named. Only Wishlink DM for collabs found. |
| TikTok / X handles | UNKNOWN | Wishlink + web search | Snapchat found via Wishlink, TikTok/X not found. |
| YouTube current subs/views/videos | UNKNOWN | Browser search @manshikaghai + YouTube page open | Search mixed unrelated channels, YouTube page did not open. Roster 165 subs on 2026-11-16 is baseline only. |
| YouTube Last 30 paid | PARTIAL / UNKNOWN | Web search #ad + channel search | Full 30 YouTube descriptions not scraped. Do not claim 0. |
| Instagram full captions | PARTIAL | Fetch + view_posts (Samsung, Novology, Dove, Highlights) | Captions empty for most fetch records. Narratives / view_posts used as proxy. Manual caption check needed to confirm no hidden #ad in full caption text. |
| Rates / Availability | UNKNOWN | Bio + Wishlink | Only DM for paid collab found. No rate card published. |
| Audience demographics | UNKNOWN | Comment summaries + trackers | Comments show link requests + praise only, no age/gender/city split. |
| Awards / TV / Film | UNKNOWN | Web search | No award / TV / film found. Mark UNKNOWN, not zero. |
| Attached images in request | REJECTED - NOT THIS CREATOR | Compared to verified IG profile/posts | Four attached images show a young man in a black sweater at a cafe. Verified @manshika.ghai.06 posts show a different creator. Images NOT used as evidence for this creator. |
| RJPL magazine profile | UNVERIFIED CONTENT | Web search found title only, page blocked by BotBlocker | Title confirms name + content creation theme, but full article text not accessible. Do not quote article claims. |
| Socialveins Delhi claim | UNVERIFIED - CONFLICT | Web search snippet only | Snippet says Delhi, but snippet alone cannot override roster Jalandhar. Listed as conflict. |

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Manshika worked with any brand before? A: No VERIFIED paid (A) found in Last 30 Instagram + searches 2026-11-28. Likely paid (B, full demo, no disclosure found): Samsung (2026-11-10), Novology (2026-11-06), Dove (2026-10-09). Historical B: SOLVED Skin, House of Shrusha, MARS Cosmetics.
- Q: Who is she? A: Manshika Ghai, @manshika.ghai.06 on Instagram, @manshikaghai on YouTube, Exclusive, roster team OpenAI (label only), fashion + beauty + lifestyle.
- Q: What is her best content for a fashion/beauty brand? A: Ethnic-wear showcases, GRWM festive looks, makeup tutorials, skincare testimonials with comment-for-link, plus Wishlink storefront for link-driven sales.
- Q: Is she safe for a family brand? A: Caution - review lighter-flame reel, cocktail-glass carousel, men-insult monologue, and skincare claim + disclosure issues before pitch.
- Q: Where is she based? A: CONFLICT - Roster Jalandhar vs Web Delhi, needs manual check.
- Q: How to contact? A: Public Wishlink - DM for paid collaboration & shoots. Internal roster contact is internal only, not reproduced here.
- Q: What is her YouTube scale? A: Roster only - 165 subs on 2026-11-16. Current YouTube metrics UNKNOWN, search did not isolate channel.

## 9. Audit + Counts

- Instagram fetch: Fetched = 50, Own = 50 (all returned as @manshika.ghai.06), A = 0, B = 4, C = 46, Total = 50, Match = YES.
- Instagram first 30: A = 0, B = 3, C = 27, Total = 30, Match = YES.
- Instagram fetch 31-50: B = 1 (SOLVED Skin 2026-09-02), C = 19, Total = 20, Match = YES (3+1=4 B in fetch 50).
- Historical B outside fetch 50 (via content_search): B = 2 (House of Shrusha, MARS), A = 0.
- Total Known B: 6 (3 Last30 + 1 fetch-historical + 2 content_search-historical). Total Known A: 0.
- YouTube paid audit: PARTIAL / UNKNOWN - channel page did not open, full 30 descriptions not scraped.
- Creator collabs distinct in Last 30: 1 tagged collaborator (Diksha_nailstudio), 1 retailer tag (Unicom Retail), 0 confirmed creator collabs.
- COUNT_MISMATCH_FLAG: NONE for Instagram counts. FLAG for City CONFLICT + YouTube Last 30 PARTIAL.
- Changed counts: First run for this creator, no re-run. If second run differs, log both, do not overwrite.
- Missing / UNKNOWN list: See Section 7.
- MISSING_URL_TO_VERIFY: Full Instagram captions for B posts, full YouTube 30 descriptions, city verification, manager, rates.

## 10. Sources

- Roster baseline 16 Nov 2026 - as supplied in task: Exclusive, Team OpenAI, Loc Jalandhar, IG 92062, YT 165.
- Instagram profile fetched 28 Nov 2026 - 91K followers, 320 following, 45 posts, bio, Wishlink link, India.
- Instagram fetch 50 posts - 2024-01-01 onward, sorted creation_time DESC, first record 2026-11-20.
- Instagram view_posts - Samsung 2026-11-10, Novology 2026-11-06, Dove 2026-10-09 - narratives confirm full demo, no disclosure in available text.
- Content search - House of Shrusha 2026-04-07, MARS 2025-07-25, Samsung 2026-11-10, plus multi-brand routines.
- Web search - Socialveins snippet (Delhi, Noor), Wishlink page (DM for paid collab, Snapchat, 92 products), RJPL title only (blocked).
- Web search - #ad / sponsored / paid partnership for @manshika.ghai.06 - 0 relevant Verified Paid results.
- Web search - YouTube @manshikaghai - no isolatable channel / #ad proof, page did not open.

---
# END OF FILE - Single source of truth for Creator 103 for chatbot ingestion.
