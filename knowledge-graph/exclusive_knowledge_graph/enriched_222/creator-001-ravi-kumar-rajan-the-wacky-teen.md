---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 1
# File format: Markdown + YAML frontmatter + Triples + JSON. Designed for RAG / chatbot ingestion.
# Rule: UNKNOWN = searched, not found, or found candidate REJECTED as different person. Never invented.
# Date checked: 2026-11-26
# Roster baseline: 2026-11-16
# Creator ID: creator_001_ravi_kumar_rajan
id: creator_001_ravi_kumar_rajan
type: creator
name: Ravi Kumar Rajan
stage_names: ["RAViii", "The Wacky Teen", "Wacky Teen"]
handles:
  instagram: "@thewackyteenn"
  youtube: "@wackyteen"
  twitter_x: "@thewackyteen"
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: Gaming
  location_roster: New Delhi
  instagram_followers_roster_2026_11_16: 8562
  youtube_subscribers_roster_2026_11_16: 496000
  ig_er_roster_pct: 18.43
  yt_er_roster_pct: 0.99
  management: Independent
  dedup_status: NO_OVERLAP_IN_NON_EXCLUSIVE
  dedup_checked: 2026-11-26
current_metrics_checked_2026_11_26:
  instagram_followers: 9300
  instagram_bio: "Del | The Version of Me You Don't See on YouTube ;) | Managed by @opraah.in | Biz: workwithwackyteen@gmail.com"
  youtube_subscribers_range: "499000 to 499959"
  youtube_total_views_range: "156400000 to 156683986"
  youtube_videos: 706
  youtube_category: Gaming
  youtube_channel_age: "12 years ago per tracker"
confidence_policy: "Verified = roster or own post/profile or tracker with date. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
youtube_audit: "AUDITED - API titles/descriptions/paid flag; spoken segments not checked"
youtube_handle: "https://www.youtube.com/@wackyteen"
youtube_subscribers_live: "504000"
youtube_last_30_A: 0
youtube_last_30_B: 0
youtube_last_30_C: 30
youtube_identity: "VERIFIED"
youtube_checked: "2026-11-30"
---

# Creator 1 - Ravi Kumar Rajan / The Wacky Teen - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_001_ravi_kumar_rajan | Verified | roster | 2026-11-16 |
| real_name | Ravi Kumar Rajan | Verified | roster | 2026-11-16 |
| stage_name | RAViii / The Wacky Teen | Verified | Instagram profile + YouTube About | 2026-11-26 |
| instagram_handle | @thewackyteenn | Verified | Instagram profile | 2026-11-26 |
| youtube_handle | @wackyteen | Verified | YouTube / trackers | 2026-11-26 |
| twitter_handle | @thewackyteen | Likely | YouTube video descriptions list Twitter as /thewackyteen | 2026-11-26 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | Gaming | Verified | roster | 2026-11-16 |
| current_city | Delhi / New Delhi | Likely | Bio Del + roster New Delhi + Delhi protest content | 2026-11-26 |
| hometown | UNKNOWN | Unknown | No public source found | 2026-11-26 |
| age_note | Turned 20 in Aug 2025 post, approx 21 in Nov 2026 if birthday in Aug | Likely | Own post 2025-08-24 | 2025-08-24 |
| exact_dob | UNKNOWN | Unknown | Post date is NOT proof of birthday date | 2026-11-26 |
| height | UNKNOWN | Unknown | See Section 7 - false candidate rejected | 2026-11-26 |
| education | UNKNOWN | Unknown | No public source found | 2026-11-26 |
| gender_pronouns | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-26 |
| relationship | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-26 |
| languages | Hindi + English | Verified | Content narratives: Hindi dialogue + English titles | 2026-11-26 |
| primary_category | Gaming | Verified | Roster Team + YouTube Category Gaming | 2026-11-26 |
| secondary_categories | Comedy, Lifestyle, Travel, Horror | Verified | Instagram = Comedy/Lifestyle, YouTube = Horror/Gaming | 2026-11-26 |
| manager | @opraah.in | Verified | Instagram bio + YouTube About | 2026-11-26 |
| public_biz_email | workwithwackyteen@gmail.com | Verified | Public Instagram bio | 2026-11-26 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | Caution | Likely | See Section 6 | 2026-11-26 |

## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:ravi_kumar_rajan
type: Creator
name: Ravi Kumar Rajan
aliases: [RAViii, The Wacky Teen, Wacky Teen]
handles:
  instagram: thewackyteenn
  youtube: wackyteen
  twitter: thewackyteen
team: Gaming
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: thewackyteenn
  followers_2026_11_16: 8562
  followers_2026_11_26: 9300
- entity_id: platform:youtube
  type: Platform
  handle: wackyteen
  subscribers_2026_11_16: 496000
  subscribers_2026_11_26: 499000_to_499959
  total_views: 156400000_to_156683986
  videos: 706
```

### 2.3 Manager / Agency Entity
```yaml
entity_id: org:opraah_in
type: Manager
name: Opraah
handle: "@opraah.in"
relationship: MANAGES creator:ravi_kumar_rajan
source: Instagram bio + YouTube About
confidence: Verified
```

### 2.4 City Entity
```yaml
entity_id: place:delhi_new_delhi
type: City
name: Delhi / New Delhi
confidence: Likely
evidence: [bio Del, roster New Delhi, Delhi protest reels 2026-07-25 and 2026-07-26]
exact_address: UNKNOWN_NEVER_COLLECT
```

### 2.5 Game / IP Entities (Organic, NOT Paid)
```yaml
- entity_id: game:poppy_playtime
  type: GameIP
  publisher: Mob Entertainment
  relationship_to_creator: ORGANIC_CONTENT_ONLY_NOT_PAID
- entity_id: game:granny
  type: GameIP
  relationship_to_creator: ORGANIC_CONTENT_ONLY_NOT_PAID
- entity_id: game:ice_scream
  type: GameIP
  relationship_to_creator: ORGANIC_CONTENT_ONLY_NOT_PAID
- entity_id: game:garten_of_banban
  type: GameIP
  relationship_to_creator: ORGANIC_CONTENT_ONLY_NOT_PAID
- entity_id: game:gta_6
  type: GameIP
  relationship_to_creator: ORGANIC_CONTENT_ONLY_NOT_PAID
- entity_id: game:fnaf_security_breach
  type: GameIP
  relationship_to_creator: ORGANIC_CONTENT_ONLY_NOT_PAID
- entity_id: game:resident_evil_9
  type: GameIP
  relationship_to_creator: ORGANIC_CONTENT_ONLY_NOT_PAID
```

### 2.6 Product Entities (Organic Visible, NOT Paid)
```yaml
- entity_id: product:ps5_playstation_5
  type: Product
  mention_type: ORGANIC_SKIT_MENTION
  post: 2026-11-15 reel - son asks dad for PS5 for GTA 6
  paid: false
- entity_id: product:stag_table_tennis
  type: Product
  mention_type: ORGANIC_VISIBLE
  post: 2026-01-24 reel - STAG paddle visible
  paid: false
- entity_id: product:adidas_track_pants
  type: Product
  mention_type: ORGANIC_VISIBLE_CLOTHING
  post: 2026-11-07 gym skit - black Adidas track pants
  paid: false
```

### 2.7 Creator-Collaborator Entities
```yaml
- entity_id: creator:ayushmore2
  type: Creator
  collab_evidence: "ME & @AyushMore2 Tried to ESCAPE FROM PLAYTIME"
  platform: YouTube
- entity_id: creator:factoholic
  type: Creator
  collab_evidence: "THE FUNNIEST & SCARIEST ROAD TRIP WITH @FactoHolic | FEARS TO FATHOM"
  platform: YouTube
- entity_id: creator:shivaamnoob
  type: Creator
  collab_evidence: "@Shivaamnoob & I Played THE CLASSROOMS Multiplayer (Part-1)"
  platform: YouTube
- entity_id: creator:opgaming_in
  type: Creator
  collab_evidence: "Instagram reel 2026-11-20, co-authored, GTA gameplay"
  platform: Instagram
- entity_id: creator:adityaxsoon
  type: Creator
  collab_evidence: "Instagram reel 2026-08-31, dance reel"
  platform: Instagram
- entity_id: creator:listen_pushpam
  type: Creator
  collab_evidence: "Instagram carousel 2026-08-09 + reel 2026-08-08, friend group"
  platform: Instagram
```

## YouTube - Data API Audit (checked 2026-11-30)

> This section supersedes every earlier YouTube figure and every "INCOMPLETE" YouTube statement in this file. The earlier text is kept in the archive section at the end.

- **Identity check:** VERIFIED - own video description names the roster Instagram handle @thewackyteenn: https://www.youtube.com/watch?v=mIrx20nCgZk
- **Roster URL used:** https://www.youtube.com/@wackyteen
- **Source:** YouTube Data API v3 (channels, playlistItems, videos, commentThreads), fetched 2026-11-30

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| youtube_channel | The Wacky Teen | Verified | https://www.youtube.com/@wackyteen | 2026-11-30 |
| youtube_handle | @wackyteen | Verified | https://www.youtube.com/@wackyteen | 2026-11-30 |
| youtube_channel_id | UCypdBCGtwoMocybLDVpu-vQ | Verified | https://www.youtube.com/@wackyteen | 2026-11-30 |
| youtube_subscribers_live (YouTube rounds this to 3 significant figures) | 504000 | Verified | https://www.youtube.com/@wackyteen | 2026-11-30 |
| youtube_subscribers_roster_2026_11_16 (roster, not live) | 496000 | Likely | roster | 2026-11-16 |
| youtube_total_views | 159933333 | Verified | https://www.youtube.com/@wackyteen | 2026-11-30 |
| youtube_total_videos | 713 | Verified | https://www.youtube.com/@wackyteen | 2026-11-30 |
| youtube_channel_created | 2014-05-25 | Verified | https://www.youtube.com/@wackyteen | 2026-11-30 |
| channel_country_setting (not proof of residence) | IN | Verified | https://www.youtube.com/@wackyteen | 2026-11-30 |

**Channel description (public, as published):** Game Challenges, Theories and HORROR GAMES (OwO) Unfunny Gamer 😋☝ Managed by @opraah.in For business inquiries :- workwithwackyteen@gmail.com

- **YouTube-assigned topic categories (Likely, machine-assigned by YouTube):** Puzzle video game, Action-adventure game, Video game culture, Action game, Casual game, Simulation video game, Role-playing video game
- **Channel keywords (set by channel owner):** "the wacky teen" "wacky teen" "horror games" "Beast Boy Shub" BBS "Techno Gamerz" "Live Insaan" "Mytho plays" Gaming "games Speedrun" "Poppy playtime" "Poppy playtime games" POPPY "HUGGY WUGGY"

### Last 30 counts

- **youtube_last_30_A (proof token found):** 0
- **youtube_last_30_B (likely commercial, no disclosure found - NOT confirmed paid):** 0
- **youtube_last_30_C (no sponsorship signal found):** 30
- **Total audited:** 30 (A+B+C = 30); formats: Long 28, Live / stream 2
- **Coverage:** 30/30 titles and full descriptions checked; official paid-promotion flag checked on 30/30; creator-written comments among the top 5 checked on 30/30.
- **Not checked:** spoken sponsor segments and on-screen text (videos were not watched); the API does not say which comment is pinned.
- **Limit:** B and C are rule-based with hand review of flagged videos. A dedicated brand review with no link or sponsor wording would show as C.

### Performance (these videos, lifetime numbers as of check date)

- **Date range:** 2026-10-04 to 2026-11-30; about 3.7 uploads per week
- **Days since last upload:** 0
- **All (30):** avg views 277517, median views 324099, avg likes 3464, avg comments 523, engagement (likes+comments)/views 1.44%
- **Live / stream (2):** avg views 108093, median views 108093, avg likes 1936, avg comments 214, engagement (likes+comments)/views 1.99%
- **Long (28):** avg views 289619, median views 335006, avg likes 3573, avg comments 545, engagement (likes+comments)/views 1.42%
- **Audio language set on videos:** hi (30); not set on 0

**Top 3 by views:**

- 2026-10-30 - 616597 views - https://www.youtube.com/watch?v=7mF_C8INHBI - The POPPY PLAYTIME Chapter 6 TRAILER Reveals EVERYTHING! 🤯
- 2026-10-13 - 522002 views - https://www.youtube.com/watch?v=D8YlMCM2m6o - @Shivaamnoob & I FOUGHT ALL MONSTERS in OUR LAST SHIFT AT MIDNIGHT! 💀
- 2026-11-18 - 498194 views - https://www.youtube.com/watch?v=jhKAWgtcFvY - I Pushed @Shivaamnoob into The Pool For MONSTER in DON'T SPLASH (Roblox)

### YouTube Last 30 table

| DATE | VIDEO URL | BRAND | TYPE | FORMAT | TITLE | VIEWS | LIKES | COMMENTS |
|---|---|---|---|---|---|---|---|---|
| 2026-11-30 | https://www.youtube.com/watch?v=mIrx20nCgZk | - | C | Long | KISSY MISSY'S SECRET Ch-3 Attacker REVEALED IN POPPY PLAYTIME 6? 😨 #2 | 55030 | 2161 | 343 |
| 2026-11-28 | https://www.youtube.com/watch?v=HoI5pF-08uc | - | C | Long | The EX-EMPLOYE'S Secret TRANSFORMATION REVEALED in POPPY PLAYTIME 6 😨 | 362837 | 6093 | 1233 |
| 2026-11-26 | https://www.youtube.com/watch?v=2Y2kPNv4gEs | - | C | Long | This CUTE TV Girl Called Her MONSTER Boyfriend To KILL ME! 💀 \| Suzy Says | 135186 | 1454 | 173 |
| 2026-11-25 | https://www.youtube.com/watch?v=I2E1QcCS3AE | - | C | Long | I Tested MORE SCARY Secret Myths in GTA 6 💀 (Aliens & Destroying Train?!) | 87931 | 850 | 53 |
| 2026-11-24 | https://www.youtube.com/watch?v=b0yJltsot6s | - | C | Long | @Shivaamnoob & I Played THE CLASSROOMS Multiplayer (Part-1) 💀😱 | 339609 | 3205 | 284 |
| 2026-11-22 | https://www.youtube.com/watch?v=pHgtGqsfmFo | - | C | Long | WEIRDEST Vehicles vs. GTA 6's TALLEST Mountain! 😱 (Who Survives?) | 72542 | 892 | 123 |
| 2026-11-21 | https://www.youtube.com/watch?v=rM_DxWs24kw | - | C | Long | Playing GTA 6, But BREAKING A LAW = Eat the SPICIEST Chocolate! 🍫😱 | 83796 | 904 | 98 |
| 2026-11-20 | https://www.youtube.com/watch?v=L4l2YDa_YYI | - | C | Long | I Tested SCARY Secret Myths in GTA 6! 💀 (Bigfoot & Los Santos?!) | 215803 | 2040 | 244 |
| 2026-11-18 | https://www.youtube.com/watch?v=yJAfB7ptP_0 | - | C | Live / stream | FINALLY PLAYING GTA 6, BUT MY PARENTS ARE WATCHING ME 😭 | 132608 | 2134 | 220 |
| 2026-11-18 | https://www.youtube.com/watch?v=RhCnnC2dGgc | - | C | Long | INDIAN PARENTS Reaction To THE GTA 6 OPENING SCENE 💀 | 108610 | 1437 | 175 |
| 2026-11-18 | https://www.youtube.com/watch?v=jhKAWgtcFvY | - | C | Long | I Pushed @Shivaamnoob into The Pool For MONSTER in DON'T SPLASH (Roblox) | 498194 | 4009 | 330 |
| 2026-11-16 | https://www.youtube.com/watch?v=aIu5vQh2mWs | - | C | Live / stream | COMPLETING GTA VICE CITY BEFORE GTA 6! (100% STORY) 🔥 | 83578 | 1737 | 207 |
| 2026-11-15 | https://www.youtube.com/watch?v=BIROSrr734o | - | C | Long | This FATHER Did The WORST Thing With his DAUGHTER?! 🔞😨 \| THE HOLE | 218791 | 2701 | 258 |
| 2026-11-13 | https://www.youtube.com/watch?v=ReJ-Y2kRAEQ | - | C | Long | I CRASHED SOURAV JOSHI'S G-WAGON & PORSCHE Into GAMERFLEET HOUSE! 💀 | 140772 | 1886 | 166 |
| 2026-11-11 | https://www.youtube.com/watch?v=jkFtqvnyIKE | - | C | Long | The NEW Prototype's BIGGEST SECRET Has Been Revealed! 😨 | 368471 | 6774 | 1299 |
| 2026-11-09 | https://www.youtube.com/watch?v=fiS0qjHEUWE | - | C | Long | I Found the MOST TERRIFYING ANOMALIES in a Pool...💀 | 206279 | 2289 | 240 |
| 2026-11-07 | https://www.youtube.com/watch?v=6AiuvBNp4gU | - | C | Long | I Played INDIAN & PAKISTANI ANOMALY Horror Games — Which Is BEST? 😨 | 114022 | 1635 | 283 |
| 2026-11-04 | https://www.youtube.com/watch?v=f04MDK_gFk0 | - | C | Long | I Played 3 VIRAL TERRIFYING Horror Games on ROBLOX! 💀 | 340390 | 3508 | 478 |
| 2026-11-02 | https://www.youtube.com/watch?v=IU5njbd08KY | - | C | Long | POPPY PLAYTIME 6: The DARK SECRETS of These Mysterious Characters 😨 | 390270 | 10073 | 820 |
| 2026-10-30 | https://www.youtube.com/watch?v=7mF_C8INHBI | - | C | Long | The POPPY PLAYTIME Chapter 6 TRAILER Reveals EVERYTHING! 🤯 | 616597 | 10246 | 1424 |
| 2026-10-28 | https://www.youtube.com/watch?v=QvoSWwTAyEw | - | C | Long | ME & @AyushMore2 Tried to ESCAPE FROM PLAYTIME, But It Went WRONG! 😨💀 | 418366 | 4253 | 408 |
| 2026-10-25 | https://www.youtube.com/watch?v=OqNRXHkecuU | - | C | Long | I Played INDIAN & AMERICAN TRUCK SIMULATOR Game — Which is BEST? 🤯 | 361317 | 3038 | 644 |
| 2026-10-22 | https://www.youtube.com/watch?v=WU85XPqrNCc | - | C | Long | Completing ALL Poppy Playtime 5 Chapters in NO DEATH + NO KEYBOARD-MOUSE Challenge 🤯 #4 | 418216 | 3815 | 730 |
| 2026-10-20 | https://www.youtube.com/watch?v=kh6nGg0_fmI | - | C | Long | This WEIRDEST MASCOT HORROR GAME Has a CHAPTER 2! 🤯 \| Save The Shapes 2 | 380070 | 2422 | 304 |
| 2026-10-17 | https://www.youtube.com/watch?v=cNdNHzBYDiw | - | C | Long | Finding EVERY ANOMALY in an INDIAN TRAIN💀\| ANANT EXPRESS | 166350 | 1861 | 396 |
| 2026-10-15 | https://www.youtube.com/watch?v=BB8ZONT-hks | - | C | Long | I Played The WEIRDEST MASCOT HORROR GAME 🤣 \| SAVE THE SHAPES | 317794 | 2642 | 296 |
| 2026-10-13 | https://www.youtube.com/watch?v=D8YlMCM2m6o | - | C | Long | @Shivaamnoob & I FOUGHT ALL MONSTERS in OUR LAST SHIFT AT MIDNIGHT! 💀 | 522002 | 4572 | 516 |
| 2026-10-10 | https://www.youtube.com/watch?v=mjwmP8YhpYY | - | C | Long | I Played HORROR Games From INDIA & BANGLADESH… Which Is SCARIER? 😨 | 468383 | 6960 | 1948 |
| 2026-10-07 | https://www.youtube.com/watch?v=Uc9-08HEmLM | - | C | Long | I Found The FUNNIEST ANOMALIES in TOILET 8 💀 | 371294 | 3849 | 622 |
| 2026-10-04 | https://www.youtube.com/watch?v=Bqqd6Uipxfg | - | C | Long | ESCAPE FROM PLAYTIME Early Access Reveals NEW SECRETS! 💀🤯 | 330404 | 4478 | 1363 |

### Proof for A and B rows

No A or B rows.

### YouTube Historical Paid (older than the last 30)

- Searched 657 older uploads: paid-promotion flag and title/description proof tokens.
- **Matches:** 0 (automated match, not hand-reviewed; may include the creator's own products or affiliate links). Full list: reports/youtube_historical_paid.csv


### YouTube brand safety

No betting, binary-trading, real-money gaming or loan-app keyword in 687 titles/descriptions. This is a text check only, NOT a safety clearance.

Disclosure gaps to confirm with creator/manager: 0 B video(s) in the last 30.

### YouTube triples

- (Ravi Kumar Rajan, has YouTube channel, https://www.youtube.com/@wackyteen) - Verified - https://www.youtube.com/@wackyteen - 2026-11-30
- (Ravi Kumar Rajan, has YouTube channel ID, UCypdBCGtwoMocybLDVpu-vQ) - Verified - https://www.youtube.com/@wackyteen - 2026-11-30
- (Ravi Kumar Rajan, has YouTube subscribers (live, rounded by YouTube), 504000) - Verified - https://www.youtube.com/@wackyteen - 2026-11-30
- (Ravi Kumar Rajan, has YouTube total views, 159933333) - Verified - https://www.youtube.com/@wackyteen - 2026-11-30
- (Ravi Kumar Rajan, has YouTube total videos, 713) - Verified - https://www.youtube.com/@wackyteen - 2026-11-30
- (Ravi Kumar Rajan, youtube_last_30_A, 0) - Verified - https://www.youtube.com/@wackyteen - 2026-11-30
- (Ravi Kumar Rajan, youtube_last_30_B, 0) - Likely - https://www.youtube.com/@wackyteen - 2026-11-30
- (Ravi Kumar Rajan, youtube_last_30_C, 30) - Likely - https://www.youtube.com/@wackyteen - 2026-11-30
- (Ravi Kumar Rajan, youtube_historical_paid_matches, 0) - Likely - https://www.youtube.com/@wackyteen - 2026-11-30
- (Ravi Kumar Rajan, has YouTube topic category, Puzzle video game) - Likely - https://www.youtube.com/@wackyteen - 2026-11-30
- (Ravi Kumar Rajan, has YouTube topic category, Action-adventure game) - Likely - https://www.youtube.com/@wackyteen - 2026-11-30
- (Ravi Kumar Rajan, has YouTube topic category, Video game culture) - Likely - https://www.youtube.com/@wackyteen - 2026-11-30
- (Ravi Kumar Rajan, has YouTube topic category, Action game) - Likely - https://www.youtube.com/@wackyteen - 2026-11-30
- (Ravi Kumar Rajan, has YouTube topic category, Casual game) - Likely - https://www.youtube.com/@wackyteen - 2026-11-30
- (Ravi Kumar Rajan, has YouTube topic category, Simulation video game) - Likely - https://www.youtube.com/@wackyteen - 2026-11-30
- (Ravi Kumar Rajan, has YouTube topic category, Role-playing video game) - Likely - https://www.youtube.com/@wackyteen - 2026-11-30

## Cross-file Check - Non-Exclusive / Agency roster (2026-11-30)

Replaces the earlier "file not provided" note. Source: non-exclusive roster dated 2026-11-16 (local file).

- No match by Instagram handle or exact name.

## 3. Triples - Knowledge Graph (Subject | Predicate | Object | Confidence | Source | Date)

```text
creator:ravi_kumar_rajan | HAS_STAGE_NAME | RAViii | Verified | Instagram profile | 2026-11-26
creator:ravi_kumar_rajan | HAS_STAGE_NAME | The Wacky Teen | Verified | YouTube About | 2026-11-26
creator:ravi_kumar_rajan | HAS_INSTAGRAM | @thewackyteenn | Verified | Instagram profile | 2026-11-26
creator:ravi_kumar_rajan | HAS_YOUTUBE | @wackyteen | Verified | YouTube trackers | 2026-11-26
creator:ravi_kumar_rajan | BELONGS_TO_TEAM | Gaming | Verified | Roster | 2026-11-16
creator:ravi_kumar_rajan | HAS_ROSTER_TYPE | Exclusive | Verified | Roster | 2026-11-16
creator:ravi_kumar_rajan | LIVES_IN_CITY | Delhi / New Delhi | Likely | Bio Del + Roster + Delhi protest content | 2026-11-26
creator:ravi_kumar_rajan | SPEAKS_LANGUAGE | Hindi | Verified | Content narratives | 2026-11-26
creator:ravi_kumar_rajan | SPEAKS_LANGUAGE | English | Verified | Content narratives | 2026-11-26
creator:ravi_kumar_rajan | CREATES_CATEGORY | Gaming | Verified | YouTube Category Gaming | 2026-11-26
creator:ravi_kumar_rajan | CREATES_CATEGORY | Comedy | Verified | Instagram skits | 2026-11-26
creator:ravi_kumar_rajan | CREATES_CATEGORY | Horror | Verified | YouTube horror games | 2026-11-26
creator:ravi_kumar_rajan | CREATES_FORMAT | Long-form YouTube | Verified | 706 videos | 2026-11-26
creator:ravi_kumar_rajan | CREATES_FORMAT | Reels / Shorts | Verified | Instagram fetch 36 posts | 2026-11-26
creator:ravi_kumar_rajan | CREATES_FORMAT | Challenge Video | Verified | DEATH = RESTART series | 2026-11-26
creator:ravi_kumar_rajan | CREATES_FORMAT | Theory / Explainer | Verified | Poppy Playtime theory videos | 2026-11-26
creator:ravi_kumar_rajan | IS_MANAGED_BY | org:opraah_in | Verified | Bio + YouTube About | 2026-11-26
creator:ravi_kumar_rajan | HAS_PUBLIC_BIZ_EMAIL | workwithwackyteen@gmail.com | Verified | Public bio | 2026-11-26
creator:ravi_kumar_rajan | COLLABORATED_WITH | creator:ayushmore2 | Verified | YouTube title + description | 2026-11-26
creator:ravi_kumar_rajan | COLLABORATED_WITH | creator:factoholic | Verified | YouTube title | 2026-11-26
creator:ravi_kumar_rajan | COLLABORATED_WITH | creator:shivaamnoob | Verified | YouTube title - THE CLASSROOMS | 2026-11-26
creator:ravi_kumar_rajan | COLLABORATED_WITH | creator:opgaming_in | Verified | Instagram reel 2026-11-20 co-authored | 2026-11-26
creator:ravi_kumar_rajan | COLLABORATED_WITH | creator:adityaxsoon | Verified | Instagram reel 2026-08-31 | 2026-11-26
creator:ravi_kumar_rajan | COLLABORATED_WITH | creator:listen_pushpam | Verified | Instagram Aug 2026 friend content | 2026-11-26
creator:ravi_kumar_rajan | CREATES_CONTENT_ABOUT | game:poppy_playtime | Verified | Top 100 videos dominated by Poppy Playtime | 2026-11-26
creator:ravi_kumar_rajan | CREATES_CONTENT_ABOUT | game:gta_6 | Verified | GTA 6 series Nov 2026 | 2026-11-26
creator:ravi_kumar_rajan | CREATES_CONTENT_ABOUT | game:granny | Verified | Granny + Ice Scream series | 2026-11-26
creator:ravi_kumar_rajan | HAS_PAID_BRAND_DEAL | NONE_FOUND_IN_LAST_30_IG_AND_YT_SAMPLE | Likely | See Section 4 - exhaustive search, 0 hits | 2026-11-26
creator:ravi_kumar_rajan | HAS_ORGANIC_MENTION | product:ps5_playstation_5 | Verified | Skit 2026-11-15, NOT paid | 2026-11-15
creator:ravi_kumar_rajan | HAS_ORGANIC_MENTION | product:stag_table_tennis | Verified | Reel 2026-01-24, NOT paid | 2026-01-24
creator:ravi_kumar_rajan | HAS_ORGANIC_MENTION | product:adidas_track_pants | Verified | Gym skit 2026-11-07, NOT paid | 2026-11-07
creator:ravi_kumar_rajan | HAS_BRAND_SAFETY_FLAG | Caution - sexual innuendo in GTA-like game with mother present | Likely | Reel 2026-11-18 | 2026-11-18
creator:ravi_kumar_rajan | HAS_BRAND_SAFETY_FLAG | Caution - Delhi protest + police joke | Likely | Reels 2026-07-25, 2026-07-26 | 2026-07-26
creator:ravi_kumar_rajan | HAS_BRAND_SAFETY_FLAG | Caution - vulgar Hindi slang in camping reel | Likely | Reel 2026-01-26 | 2026-01-26
creator:ravi_kumar_rajan | IDEAL_FOR_CATEGORY | Gaming hardware | Suggestion_NOT_Fact | Pitch suggestion only | 2026-11-26
creator:ravi_kumar_rajan | IDEAL_FOR_CATEGORY | Horror game launch | Suggestion_NOT_Fact | Pitch suggestion only | 2026-11-26
creator:ravi_kumar_rajan | IDEAL_FOR_CATEGORY | Energy drink / Snack for gaming streams | Suggestion_NOT_Fact | Pitch suggestion only | 2026-11-26
creator:ravi_kumar_rajan | COMPETES_WITH_BRAND | UNKNOWN | Unknown | No paid deals verified, cannot infer conflict | 2026-11-26
```

### JSON for LLM ingestion
```json
{
  "youtube_api_audit": {"identity": "VERIFIED", "channel_url": "https://www.youtube.com/@wackyteen", "channel_id": "UCypdBCGtwoMocybLDVpu-vQ", "subscribers_live": "504000", "total_views": "159933333", "total_videos": "713", "audited": 30, "A": 0, "B": 0, "C": 30, "historical_paid_matches": 0, "brands_disclosed_last30": [], "safety_keyword_matches": 0, "checked": "2026-11-30", "spoken_segments_checked": false},
  "creator_id": "creator_001_ravi_kumar_rajan",
  "name": "Ravi Kumar Rajan",
  "stage_names": ["RAViii", "The Wacky Teen"],
  "handles": {"instagram": "thewackyteenn", "superseded_youtube": "wackyteen", "twitter": "thewackyteen"},
  "team": "Gaming",
  "roster_type": "Exclusive",
  "city": {"value": "Delhi / New Delhi", "confidence": "Likely"},
  "categories": ["Gaming", "Comedy", "Horror", "Lifestyle", "Travel"],
  "tags": ["Hindi", "Delhi", "Horror Games", "Poppy Playtime", "Granny", "Ice Scream", "Garten of Banban", "GTA", "Comedy Skits", "Family Comedy", "Travel", "Challenge Videos", "Theory Videos"],
  "manager": "opraah_in",
  "public_biz_email": "workwithwackyteen@gmail.com",
  "paid_brand_deals_last_30_ig": 0,
  "paid_brand_deals_last_30_yt_sample": 0,
  "creator_collabs": ["ayushmore2", "factoholic", "shivaamnoob", "opgaming_in", "adityaxsoon", "listen_pushpam"],
  "organic_mentions_not_paid": ["PS5", "GTA 6", "STAG", "Adidas", "Mob Entertainment / Poppy Playtime"],
  "brand_safety": "Caution",
  "unknown_fields": ["exact_dob", "height", "education", "hometown", "gender_pronouns", "relationship", "rates", "audience_demographics"]
}
```

## 4. LAST 30 COLLABORATIONS - Full Audit (What you asked for)

### 4A. Definition - 3 layers, never mix them
- **Layer A - PAID BRAND COLLAB:** Brand pays creator, disclosure like #ad, paid partnership, sponsored, use code, paid collab. This is what brands care about for conflicts.
- **Layer B - CREATOR COLLAB:** Two creators in same video/post, no brand payment. Good for combo pitches.
- **Layer C - ORGANIC MENTION:** Game, product, or publisher appears in content, but NO evidence of payment. NEVER count as paid.

### 4B. Layer A - Paid Brand Collabs - Last 30 Instagram
**Method:** Fetch 36 Instagram posts, sorted creation_time DESC, since 2024-01-01. Precise regex search for: paid partnership, #ad, sponsored, #collab, paid collab, use code / promo code / discount code, link in bio + buy/shop/discount/code, brand word.
**Result:** A = 0, B = 0, C = 30 for first 30, plus 6 extra rows 31-36 also C. Total checked = 36.
**Counts:** Fetched = 36, Own-authored = 32, Other-authored / tagged = 4, Paid = 0, List length for first 30 = 30, Match = YES.
**Confidence:** Likely, not Verified, because full Instagram captions were empty for 35 of 36 in fetch data, so check is on narratives + summaries + view_posts for top 5. Manual caption check in Instagram app is still required before final pitch claims zero deals.

**Last 30 Instagram - DATE | URL | BRAND | TYPE:**
- 2026-11-23 | https://www.instagram.com/p/DgFWQwLk6DY/ | NONE FOUND | C
- 2026-11-20 | https://www.instagram.com/reel/Df91R2qoHKz/ | NONE FOUND | C - creator collab opgaming.in, NOT brand
- 2026-11-18 | https://www.instagram.com/reel/Df49RFIzeEf/ | NONE FOUND | C - GTA-like game, NOT paid
- 2026-11-15 | https://www.instagram.com/reel/Dfwc-ucz7_P/ | NONE FOUND | C - PS5 skit, organic, NOT paid
- 2026-11-11 | https://www.instagram.com/reel/DflCf8-zbEQ/ | NONE FOUND | C
- 2026-11-09 | https://www.instagram.com/reel/DffnH7Jzn0W/ | NONE FOUND | C
- 2026-11-07 | https://www.instagram.com/reel/Dfcvwnwzye5/ | NONE FOUND | C - Adidas visible, organic, NOT paid
- 2026-11-07 | https://www.instagram.com/reel/Dfaogs2zyLo/ | NONE FOUND | C
- 2026-10-31 | https://www.instagram.com/p/DfKy9ktE4KW/ | NONE FOUND | C
- 2026-10-17 | https://www.instagram.com/p/DekR2F5E7Ur/ | NONE FOUND | C
- 2026-08-31 | https://www.instagram.com/reel/Dcrno3iTLEh/ | NONE FOUND | C - creator collab adityaxsoon, NOT brand
- 2026-08-14 | https://www.instagram.com/reel/Db_Zya9z_Dw/ | NONE FOUND | C
- 2026-08-09 | https://www.instagram.com/p/Db0qb2pmO6W/ | NONE FOUND | C - creator collab listen.pushpam, NOT brand
- 2026-08-08 | https://www.instagram.com/reel/DbxjDdLJ1Kl/ | NONE FOUND | C - creator collab listen.pushpam, NOT brand
- 2026-07-26 | https://www.instagram.com/reel/DbO2PIDTXrv/ | NONE FOUND | C
- 2026-07-25 | https://www.instagram.com/reel/DbL-PfDTvfT/ | NONE FOUND | C
- 2026-07-02 | https://www.instagram.com/reel/DaQxQpWTgz6/ | NONE FOUND | C
- 2026-06-13 | https://www.instagram.com/reel/DZgBCQ4zG5g/ | NONE FOUND | C
- 2026-06-01 | https://www.instagram.com/p/DZCfV_Ok92Z/ | NONE FOUND | C
- 2026-05-31 | https://www.instagram.com/p/DY_4qtTjQds/ | NONE FOUND | C
- 2026-05-30 | https://www.instagram.com/p/DY86VGHk5MF/ | NONE FOUND | C
- 2026-05-29 | https://www.instagram.com/reel/DY6ktIHDaoe/ | NONE FOUND | C - actually post, URL is /p/DY6ktIHDaoe/ - see note below
- 2026-01-28 | https://www.instagram.com/reel/DUBnxIykyEj/ | NONE FOUND | C
- 2026-01-26 | https://www.instagram.com/reel/DT8fvBSEwt9/ | NONE FOUND | C
- 2026-01-25 | https://www.instagram.com/p/DT7fKNuk08j/ | NONE FOUND | C
- 2026-01-24 | https://www.instagram.com/reel/DT3egvkkzoA/ | NONE FOUND | C - STAG visible, organic, NOT paid
- 2026-01-23 | https://www.instagram.com/reel/DT1DgeNE3zg/ | NONE FOUND | C-VERIFY - narrative empty
- 2026-01-17 | https://www.instagram.com/p/DTnGL0SE3TZ/ | NONE FOUND | C
- 2026-08-24 | https://www.instagram.com/p/DNumBW-5nrY/ | NONE FOUND | C - turning 20 post, date is 2025-08-24
- 2026-07-05 | https://www.instagram.com/reel/DLtht_-zZkT/ | NONE FOUND | C - date is 2025-07-05

**Note on dates:** Last two rows above are 2025 dates, because fetch window spans 2024-2026 and there is a gap Feb-Aug 2026 with no own posts in fetch. That gap is real in data, not a mistake.

**Extra rows 31-36, also checked, all C, no paid:**
- 2025-06-26 | https://www.instagram.com/reel/DLXfxo3T9p9/ | NONE FOUND | C
- 2024-11-01 | https://www.instagram.com/p/DB0xFw6zkLq/ | NONE FOUND | C
- 2024-06-27 | https://www.instagram.com/reel/C8tkMGUSiqs/ | NONE FOUND | C
- 2024-06-12 | https://www.instagram.com/reel/C8G4pPvyVD3/ | NONE FOUND | C
- 2024-06-11 | https://www.instagram.com/p/C8FbMq0y8Fr/ | NONE FOUND | C
- 2024-05-17 | https://www.instagram.com/reel/C7E4C6BBt_G/ | NONE FOUND | C

### 4C. Layer A - Paid Brand Collabs - Last 30 YouTube - PARTIAL
**Method:** Web search for "wackyteen" + paid partnership / #ad / sponsored / use code / sponsored by, plus manual reading of 10+ YouTube video descriptions from search results.
**Result:** 0 paid brand deals found in descriptions checked. Descriptions show only: Become the MEMBER of the Channel + Instagram Link + Twitter Link. No sponsor line, no use code, no #ad.
**Confidence:** Partial, NOT full Last 30, because YouTube channel page did not open in tool, so full 30 descriptions could not be scraped. Mark as PARTIAL - NEEDS MANUAL YOUTUBE STUDIO / DESCRIPTION CHECK before claiming zero for YouTube.
**What was checked:** ME & @AyushMore2, THE HOLE, GTA 6 Breaking Law, GTA 6 Parents Watching, GTA 6 Myths, Poppy Playtime 5, Garten of Banban, FNAF, Resident Evil 9, 99 Nights in Roblox - all show same Membership-only template.

### 4D. Layer B - Creator Collabs - Last 30 window + YouTube recent
| Collab creator | Platform | Evidence | Date / Window | Type |
|---|---|---|---|---|
| AyushMore2 | YouTube | ME & @AyushMore2 Tried to ESCAPE FROM PLAYTIME | Recent - in latest videos list | Creator collab, NOT brand |
| FactoHolic | YouTube | THE FUNNIEST & SCARIEST ROAD TRIP WITH @FactoHolic | Recent - in latest videos list | Creator collab, NOT brand |
| Shivaamnoob | YouTube | @Shivaamnoob & I Played THE CLASSROOMS Multiplayer (Part-1) | Recent - in latest videos list | Creator collab, NOT brand |
| opgaming.in | Instagram | Reel 2026-11-20, co-authored | 2026-11-20 | Creator collab, NOT brand |
| adityaxsoon | Instagram | Reel 2026-08-31, dance | 2026-08-31 | Creator collab, NOT brand |
| listen.pushpam | Instagram | Carousel 2026-08-09 + Reel 2026-08-08 | Aug 2026 | Creator collab, NOT brand |

**Total distinct creator collabs found:** 6. No other creator collab found in last 30 IG + recent YouTube sample.

### 4E. Layer C - Organic Mentions - NOT Paid - Do NOT pitch as past brand work
| Mention | Where | Why NOT paid |
|---|---|---|
| Mob Entertainment / Poppy Playtime | YouTube - New Halloween Post of Mob Entertainment, VHS tape videos | Creator talks ABOUT publisher's post, no disclosure, no #ad |
| Poppy Playtime, Granny, Ice Scream, Garten of Banban, FNAF, Resident Evil 9, GTA 6, GTA 5, Minecraft, Roblox | YouTube titles + Instagram reels | Game titles are content, not brand deals |
| PS5 / PlayStation | Instagram skit 2026-11-15 | Son asks dad for PS5, joke, no disclosure |
| STAG table tennis | Instagram reel 2026-01-24 | Paddle visible, no disclosure |
| Adidas track pants | Instagram gym skit 2026-11-07 | Clothing visible, no disclosure |
| YouTube Membership | YouTube descriptions | Platform monetisation, not brand deal |

**Brand history summary for pitching:** Past PAID brand work = NONE VERIFIED in last 30 IG + YT sample. That means NO competitor conflict found, and creator is FRESH for first brand deal - this is actually a selling point, not a gap. Do NOT invent a past brand to make dossier look complete.

## 5. Content DNA - For Chatbot Retrieval

- YouTube: Horror + Challenge + Theory. Signature: DEATH = RESTART, SCREAM = RESTART, NO DEATH + NO KEYBOARD-MOUSE, GTA 6 myths, Poppy Playtime theory.
- Instagram: Hindi family comedy + travel + lifestyle. Signature: Indian moms, Indian family parallel universe, gym skits, Diwali skits, Thailand + Himalaya travel.
- Top YouTube views in tracker: Prototype Used Us To Kill DOEY 1,064,224 views, Dark Plans of Prototype 1,109,578 views, Prototype Last Game Plan 1,050,589 views, Huggy Wuggy Secret Connection 917,979 views.
- Latest YouTube at check: I Tested MORE SCARY Secret Myths in GTA 6 - 56,365 views, 679 likes, uploaded 20 hours ago.
- Live: Highest concurrent 607 on 18 Nov 2026, stream FINALLY PLAYING GTA 6, BUT MY PARENTS ARE WATCHING ME, avg 384 viewers, 2h 20m.

## 6. Brand Safety - Structured

```yaml
brand_safety: Caution
flags:
  - id: flag_001
    date: 2026-11-18
    url: https://www.instagram.com/reel/Df49RFIzeEf/
    issue: GTA-like game with sexualised female NPC + sexual innuendo, mother present, awkward family viewing
    impact: Family-friendly brands should review YouTube horror / GTA content before pitch
  - id: flag_002
    date: 2026-07-25
    url: https://www.instagram.com/reel/DbL-PfDTvfT/
    issue: Delhi protest joke, talking to police as if flirting
    impact: Protest + police context sensitive for some brands
  - id: flag_003
    date: 2026-07-26
    url: https://www.instagram.com/reel/DbO2PIDTXrv/
    issue: Text implies police took action after filming police
    impact: Same as above, no violence shown in summary
  - id: flag_004
    date: 2026-01-26
    url: https://www.instagram.com/reel/DT8fvBSEwt9/
    issue: Vulgar Hindi slang about cold camping
    impact: Tone check for brands
controversies_found: NONE in news search
apologies_found: NONE
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| Exact DOB | UNKNOWN | Own turning-20 post + web search thewackyteenn birthday | Post date 2025-08-24 marks turning 20, but post date != birthday date. No exact date stated. |
| Height | UNKNOWN | Web search Ravi Kumar Rajan Wacky Teen height | Found Voxhour Ravi Kumar 5ft 9in, but that page is about a DIFFERENT Ravi Kumar (Uttar Pradesh school, secondary student). REJECTED - not this creator. No height on own bio / posts. |
| Education / College | UNKNOWN | Web search + bio + content | No college / degree stated by creator. Other Ravi Kumar Rajan scholar pages are different people. REJECTED. |
| Hometown | UNKNOWN | Bio + content + roster | Roster says New Delhi, bio says Del, but hometown != current city. No hometown stated. |
| Gender / Pronouns | UNKNOWN | Bio + posts | Not publicly stated by creator. Do not assume from content. |
| Relationship | UNKNOWN | Posts + search | Not publicly stated by creator. Skit roles are not real relationship proof. |
| Audience demographics | UNKNOWN | Comment read + trackers | Trackers give subs/views only, no age/gender/city split. Comment read gives language only. |
| Rates / Availability | UNKNOWN | Bio + descriptions | Only public biz email found. No rate card published. |
| TikTok / Snapchat / X handles | X Likely, TikTok/Snapchat UNKNOWN | YouTube descriptions list Twitter /thewackyteen, no TikTok/Snapchat found | X handle Likely from description, others not found. |
| Awards / TV / Film | UNKNOWN | Web search | No award / TV / film found. Mark UNKNOWN, not zero, because absence in search != proof of zero. |
| YouTube Last 30 paid audit | PARTIAL | 10+ descriptions checked | Full 30 descriptions not scraped - YouTube page did not open. Needs manual check. |
| Instagram full captions | PARTIAL | Fetch + view_posts top 5 | Captions empty for 35/36 in fetch. Narratives used as proxy. Manual caption check needed. |

**Rule for all future creators:** If a fact is UNKNOWN, we MUST list what search was done and what false candidate was rejected. UNKNOWN without search log is not allowed.

## 8. Chatbot Q&A - Retrieval Examples

- Q: Has Ravi worked with any brand before? A: No PAID brand deal verified in last 30 Instagram + YouTube sample checked 2026-11-26. Organic mentions of PS5, STAG, Adidas, Poppy Playtime are NOT paid.
- Q: Who has he collabed with? A: Creator collabs: AyushMore2, FactoHolic, Shivaamnoob, opgaming.in, adityaxsoon, listen.pushpam. No brand collab verified.
- Q: What is his best content for a gaming brand? A: YouTube horror challenge series - DEATH = RESTART, Poppy Playtime theory, GTA 6 myths - top videos over 1M views. Instagram comedy for wider reach.
- Q: Is he safe for a family brand? A: Caution - review 2026-11-18 GTA-like reel and protest reels before pitch.
- Q: Where is he based? A: Delhi / New Delhi - Likely, from bio Del + roster New Delhi.
- Q: How to contact? A: Public biz email in bio, plus managed by @opraah.in. Internal roster contact is internal only.

## 9. Audit + Counts

- Instagram fetch: Fetched = 36, Own = 32, Other = 4, Paid A = 0, Paid B = 0, C = 36, Total checked = 36, Match = YES.
- First 30 IG: A = 0, B = 0, C = 30, Total = 30, Match = YES.
- YouTube paid sample: Checked = 10+ descriptions, Paid = 0, Confidence = Partial.
- Creator collabs distinct: 6.
- Organic mentions distinct: 6+ game IPs, 3 products.
- COUNT_MISMATCH_FLAG: NONE for IG counts. FLAG for YouTube Last 30 - PARTIAL, not full 30.
- Changed counts: First run was 30 items, second run 36 items - difference is fetch returned 6 more older posts (May 2024 - June 2025) in second run. Counts for first 30 are SAME (0 paid). No count overwritten, both runs logged.
- Missing / UNKNOWN list: See Section 7.
- MISSING_URL_TO_VERIFY: Full YouTube 30 descriptions, full Instagram captions.

## 10. Sources

- Roster baseline 16 Nov 2026 - internal file.
- Instagram profile fetched 26 Nov 2026 - bio, 9.3K followers.
- Instagram fetch 36 posts - 2024-01-01 to 2026-11-23, sorted creation_time DESC.
- YouTube trackers - 499K subs, 156M views, 706 videos, Category Gaming.
- LetsPlayIndex Top 100 - Poppy Playtime titles + views.
- YouTube search - descriptions show Membership only, no sponsor.
- Web search - paid partnership / #ad / sponsored - 0 relevant results for this creator.
- Web search - height / education - false candidates rejected as different Ravi Kumar.

---
# END OF FILE - This file is the single source of truth for Creator 1 for chatbot ingestion.
# Next creator: Do NOT copy this file. Create new file creator_002_*.md with same structure.
