---
# LLM-READY KNOWLEDGE GRAPH - CREATOR 114
# Date checked: 2026-11-28
# Roster baseline: 2026-11-16
# Creator ID: creator_114_atul_mishra
id: creator_114_atul_mishra
type: creator
name: Atul Mishra
stage_names: ["Atul Mishra"]
handles:
  instagram: "@iammishra009"
  youtube: "@mishrapur"
  twitter_x: UNKNOWN
  tiktok: UNKNOWN
  snapchat: UNKNOWN
roster:
  type: Exclusive
  team: Entertainment
  location_roster: New Delhi
  instagram_followers_roster_2026_11_16: 197210
  youtube_subscribers_roster_2026_11_16: 398000
current_metrics_checked_2026_11_28:
  instagram_followers: 200000
  instagram_bio: "My mom is my Superstar | Managed by: @opraah.in | Email: Atul.collabs@gmail.com"
  youtube_subscribers: UNKNOWN
  youtube_followers_note: "YouTube live recheck not verified in this batch - do not use roster as live"
confidence_policy: "Verified = roster or own post/profile. Likely = bio + content + roster agree. Unknown = searched, no verified source, or candidate rejected."
---

# Creator 114 - Atul Mishra - Knowledge Graph

## 1. Fact Sheet (machine-readable)

| field | value | confidence | source | date_checked |
|---|---|---|---|---|
| creator_id | creator_114_atul_mishra | Verified | roster | 2026-11-16 |
| real_name | Atul Mishra | Verified | roster + Instagram profile | 2026-11-28 |
| stage_name | Atul Mishra | Verified | Instagram profile | 2026-11-28 |
| instagram_handle | @iammishra009 | Verified | Instagram profile | 2026-11-28 |
| youtube_handle | @mishrapur | Likely | roster URL https://youtube.com/@mishrapur | 2026-11-16 |
| type | Exclusive | Verified | roster | 2026-11-16 |
| team | Entertainment | Verified | roster | 2026-11-16 |
| current_city | New Delhi | Likely | roster New Delhi; content shows New Delhi Railway Station 2026-10-19 | 2026-11-28 |
| hometown | UNKNOWN | Unknown | Not publicly stated | 2026-11-28 |
| age_dob | UNKNOWN | Unknown | Not publicly stated by creator | 2026-11-28 |
| gender_pronouns | UNKNOWN | Unknown | Roster says Male - do NOT use as creator-stated; not publicly stated in bio/posts checked | 2026-11-28 |
| relationship | UNKNOWN | Unknown | Skit roles are not real relationship proof | 2026-11-28 |
| languages | Hindi + English | Verified | Content narratives: Hindi dialogue + English titles | 2026-11-28 |
| primary_category | Comedy, Entertainment | Verified | Instagram comedy skits | 2026-11-28 |
| secondary_categories | Family Comedy, Lifestyle, Relationship Comedy | Likely | Content: damad/sasural series, Bigg Boss commentary | 2026-11-28 |
| manager | @opraah.in | Verified | Instagram bio | 2026-11-28 |
| public_biz_email | Atul.collabs@gmail.com | Verified | Public Instagram bio - this differs from roster internal email, use bio version only | 2026-11-28 |
| internal_email_phone_vendor | ON_FILE_INTERNAL_ONLY | Verified | Roster - NOT for public dossier | 2026-11-16 |
| brand_safety | Caution | Likely | See Section 6 - family skits, Bigg Boss commentary, no paid disclosure verified for ambiguous row | 2026-11-28 |

## 2. Entities

### 2.1 Creator Entity
```yaml
entity_id: creator:atul_mishra
type: Creator
name: Atul Mishra
aliases: [Atul Mishra]
handles:
  instagram: iammishra009
  youtube: mishrapur
team: Entertainment
roster_type: Exclusive
```

### 2.2 Platform Entities
```yaml
- entity_id: platform:instagram
  type: Platform
  handle: iammishra009
  followers_2026_11_16: 197210
  followers_2026_11_28: 200000
  posts_profile: 670
  verified: true
- entity_id: platform:youtube
  type: Platform
  handle: mishrapur
  subscribers_2026_11_16: 398000
  subscribers_live: UNKNOWN
```

### 2.3 Manager / Agency Entity
```yaml
entity_id: org:opraah_in
type: Manager
name: Opraah
handle: "@opraah.in"
relationship: MANAGES creator:atul_mishra
source: Instagram bio
confidence: Verified
```

### 2.4 City Entity
```yaml
entity_id: place:new_delhi
type: City
name: New Delhi
confidence: Likely
exact_address: UNKNOWN_NEVER_COLLECT
```

### 2.5 Series Entities (Organic, NOT Paid)
```yaml
- entity_id: series:half_pant_wala_damad
  type: Series
  description: Damad / sasural family comedy series
- entity_id: series:damad_parallel_universe
  type: Series
  description: Damad in parallel universe skits
```

## 3. Triples

- Atul Mishra - has_instagram_handle - @iammishra009 | Source: Instagram profile | Confidence: Verified
- Atul Mishra - has_youtube_handle - @mishrapur | Source: roster | Confidence: Likely
- Atul Mishra - team - Entertainment | Source: roster | Confidence: Verified
- Atul Mishra - managed_by - @opraah.in | Source: Instagram bio | Confidence: Verified
- Atul Mishra - creates - Hindi family comedy skits (damad/sasural) | Source: fetch_posts first 30 | Confidence: Verified
- Atul Mishra - posts_about - Bigg Boss 20 / Qazi Touqeer | Source: fetch_posts 2026-11-25, 2026-11-09 | Confidence: Verified
- Atul Mishra - public_contact - Atul.collabs@gmail.com (bio) | Source: Instagram bio | Confidence: Verified

## 4. JSON Block

```json
{
  "creator_number": 114,
  "name": "Atul Mishra",
  "team": "Entertainment",
  "type": "Exclusive",
  "handles": {"instagram": "@iammishra009", "youtube": "@mishrapur"},
  "instagram_followers_roster_2026_11_16": 197210,
  "instagram_followers_live_2026_11_28": 200000,
  "youtube_subscribers_roster_2026_11_16": 398000,
  "youtube_subscribers_live": "UNKNOWN",
  "categories": ["Comedy", "Entertainment", "Family Comedy"],
  "tags": ["damad", "sasural", "Hindi comedy", "Bigg Boss commentary", "family skits"],
  "last30_instagram": {"A_verified_paid": 0, "B_likely": 1, "C_not_sponsored": 29, "total": 30},
  "brand_safety": "Caution",
  "date_checked": "2026-11-28"
}
```

## 5. Last 30 IG Audit - First 30 items returned by fetch_posts, 2026-11-28

| DATE | URL | BRAND | TYPE (A/B/C) |
|---|---|---|---|
| 2026-11-27 | https://www.instagram.com/reel/DgPLzvNpjWR/ | None | C |
| 2026-11-25 | https://www.instagram.com/reel/DgKM0P6JzZM/ | Bigg Boss 20 (topic) | C |
| 2026-11-22 | https://www.instagram.com/reel/DgCnFpMvgm6/ | None | C |
| 2026-11-22 | https://www.instagram.com/reel/DgCTas0BTEb/ | None | C |
| 2026-11-19 | https://www.instagram.com/reel/Df6-hztpmxS/ | None | C |
| 2026-11-18 | https://www.instagram.com/reel/Df4VE_3p6ub/ | None | C |
| 2026-11-18 | https://www.instagram.com/reel/Df3xxVWJvrX/ | None | C |
| 2026-11-16 | https://www.instagram.com/reel/DfzUlImp906/ | None | C |
| 2026-11-15 | https://www.instagram.com/reel/DfwSOsmJ9fS/ | None | C |
| 2026-11-15 | https://www.instagram.com/stories/highlights/18288694150293674/?story_media_id=4030738265379823153 | Highlight / UNKNOWN | C |
| 2026-11-14 | https://www.instagram.com/reel/DfuLJLXyudv/ | None | C |
| 2026-11-13 | https://www.instagram.com/reel/DfrGLHjJXN8/ | None | C |
| 2026-11-10 | https://www.instagram.com/reel/DfkPlrIpplz/ | None | C |
| 2026-11-09 | https://www.instagram.com/reel/DfhybahPSvr/ | Bigg Boss (topic) | C |
| 2026-11-06 | https://www.instagram.com/reel/DfZ7E-lJMxA/ | None | C |
| 2026-11-05 | https://www.instagram.com/reel/DfWVwzKJNJ6/ | None | C |
| 2026-11-01 | https://www.instagram.com/reel/DfMLW_NJ6HC/ | None | C |
| 2026-10-31 | https://www.instagram.com/reel/DfKhQJRp7zZ/ | None | C |
| 2026-10-28 | https://www.instagram.com/reel/DfCFTrypdmQ/ | ChatGPT (organic demo) | C |
| 2026-10-28 | https://www.instagram.com/reel/DfB-ofxphDP/ | Fun Flips (organic visible) | C |
| 2026-10-27 | https://www.instagram.com/reel/DfAC7iDJXkr/ | UNKNOWN - collab/sponsored topic mentioned in record | B |
| 2026-10-27 | https://www.instagram.com/reel/De_S8pwJHGW/ | ChatGPT (organic) | C |
| 2026-10-26 | https://www.instagram.com/reel/De8tdg6JSsN/ | None | C |
| 2026-10-22 | https://www.instagram.com/reel/Deyni2gJbpw/ | None | C |
| 2026-10-21 | https://www.instagram.com/reel/Dewd1jRpazt/ | None | C |
| 2026-10-21 | https://www.instagram.com/reel/DewH5DaJuHx/ | Network marketing (satire topic) | C |
| 2026-10-21 | https://www.instagram.com/reel/Dev7KtvJFxh/ | Bigg Boss (topic) | C |
| 2026-10-19 | https://www.instagram.com/reel/Dere4rUpgkh/ | None | C |
| 2026-10-19 | https://www.instagram.com/reel/DeqpHRepzMD/ | None | C |
| 2026-10-18 | https://www.instagram.com/reel/Deo2ADnJBEF/ | None | C |

Counts: A = 0, B = 1, C = 29, Total = 30, Match = YES.
Note: B row 2026-10-27 is flagged only because the fetch record contained collab/sponsored-topic keywords; no #ad / paid-partnership caption was verified in the snippet. Do NOT treat B as verified paid. Highlights counted as C / UNKNOWN brand - story highlight content was not fully verified.

## 5.1 Content DNA
- Signature: Hindi damad (son-in-law) vs sasural / mother-in-law skits, parallel-universe family scenarios, wedding / Diwali family humour.
- Secondary: Talking-head commentary on Bigg Boss 20, relationship / feminist-wife skits.
- Format: Reels, ensemble skits with older woman playing mother-in-law/granny, Hindi dialogue.
- Organic mentions: ChatGPT voice demo (2026-10-28, 2026-10-27), Fun Flips chips visible (2026-10-28) - both marked C, NOT paid.

## 5.2 Audience
- Audience demographics: UNKNOWN - no age/gender/city split verified.
- Language audience: Hindi + English, Indian family-comedy audience - Likely from content language.
- Engagement: Roster IG ER not in scope for live recheck; do NOT copy roster ER as live.

## 5.3 Brand History
- Last 30 collaborations: None verified paid. B row above is NOT verified paid.
- Historical Paid outside Last 30: UNKNOWN - no verified paid deal found in web search 2026-11-28 (search returned other Atul Mishras, rejected - see UNKNOWN).
- Organic / incidental: ChatGPT, Fun Flips - NOT paid.

## 6. Brand Safety - Structured

```yaml
brand_safety: Caution
flags:
  - id: flag_001
    date: 2026-10-27
    url: https://www.instagram.com/reel/DfAC7iDJXkr/
    issue: Record contains collab/sponsored-topic keywords but no verified disclosure in snippet - disclosure unclear
    impact: Ask for captioned disclosure / paid-partnership label before assuming compliance
  - id: flag_002
    date: 2026-11-25
    url: https://www.instagram.com/reel/DgKM0P6JzZM/
    issue: Bigg Boss / reality-TV commentary - opinion content, potential fan-war comments
    impact: Low - review comments if brand is sensitive to reality-TV debate
controversies_found: NONE verified in searches checked
apologies_found: NONE
child_safety: No child-safety violation verified in first 30; skits include family settings
alcohol_betting_political: NONE verified in first 30
```

## 7. UNKNOWN - Why UNKNOWN, What Was Searched, What Was REJECTED

| Field | Status | Search attempted | Why still UNKNOWN / Rejected candidate |
|---|---|---|---|
| YouTube live subs/views | UNKNOWN | Roster only; no YouTube tracker verified in this batch | Do not use roster as live |
| Exact DOB / age | UNKNOWN | Bio + posts + web search | Not publicly stated |
| Gender / pronouns | UNKNOWN | Bio + posts | Roster gender is internal, not creator-stated; do not assume |
| Relationship | UNKNOWN | Posts | Skit wife/mother-in-law roles are acting, not real relationship proof |
| Audience demographics | UNKNOWN | Comment read not available | No split verified |
| Rates / availability | UNKNOWN | Bio + search | Only public biz email found |
| Paid history | UNKNOWN / NOT FOUND | Browser search "Atul Mishra iammishra009 brand collaboration" + content_search | Search returned Socialveins pages for DIFFERENT Atul Mishras (atulmishra____ Palakkad, sanjay.mishra.121398 Mumbai, etc.) REJECTED - not this creator |
| Full captions | PARTIAL | fetch_posts narratives used | Captions mostly not returned; narratives used as proxy |

## 8. Chatbot Q&A

- Q: Has Atul worked with any brand before? A: No verified paid brand deal in Last 30 checked 2026-11-28. One B row is disclosure-unclear, not verified paid.
- Q: What is his best content for a brand? A: Hindi family/damad skits - relatable sasural humour, plus Bigg Boss commentary for trending reach.
- Q: Is he safe for a family brand? A: Caution - family skits are generally family-friendly, but review the 2026-10-27 disclosure-unclear row and Bigg Boss commentary before pitch.
- Q: Where is he based? A: New Delhi - Likely, roster + New Delhi Railway Station content.
- Q: How to contact? A: Public biz email in Instagram bio, managed by @opraah.in. Internal roster contact is internal only.

## 9. Audit + Counts

- Instagram fetch: Requested 50, returned 50 (fetch coverage partial per tool), First 30 used for audit.
- First 30 IG: A = 0, B = 1, C = 29, Total = 30, Match = YES.
- COUNT_MISMATCH_FLAG: NONE for Last 30 counts.
- Missing / UNKNOWN list: See Section 7.

## 10. Sources

- Roster baseline 16 Nov 2026 - internal file.
- Instagram profile fetched 28 Nov 2026 - 200K followers, bio, 670 posts, verified.
- Instagram fetch_posts 50 items, first 30 listed above, 2024-01-01 to 2026-11-27.
- Web search 28 Nov 2026 - "Atul Mishra iammishra009 brand collaboration" - other Atul Mishras rejected.
- Content search - Atul Mishra iammishra009 comedy.

---
# END OF FILE - This file is the single source of truth for Creator 114 for chatbot ingestion.
