# Wrapped 2026 post metrics

These are post-level observations behind the main Wrapped research. Both tables cover posts published January 1 through December 11, 2026. The counts describe the collection window and available observations. They do not cover a complete calendar year.

| File | Unique posts | Collection |
| --- | ---: | --- |
| [Instagram reel metrics](instagram-reel-metrics.csv) | 36,314 | Reel plays, available song credits, and earlier reel observations |
| [YouTube upload metrics](youtube-upload-metrics.csv) | 16,681 | Views, likes and comments for collected Shorts, videos and live uploads |

## Instagram

Each reel URL occurs once. The larger play-count archive contains 36,340 creator/reel rows. Shared reels account for the additional rows. The semicolon-separated handles preserve creator attribution.

- `play_count` is populated on 34,573 reels. The archive's observation time and collection method appear beside it when available. `reel_song_credit` is the song text captured for the post and is populated on 31,525 reels.
- `views_export_count` preserves the earlier collection's `views` field. Its source describes the provider measure as Instagram plays. The earlier export covers 6,617 distinct reel URLs and supplies 6,206 counts. Keep these readings separate when comparing snapshots. Summing them would count the same reel activity twice.
- A blank count means the relevant export supplied no observation. Status columns carry availability details. A blank `views_export_status` means the earlier export had no row for that reel.

Source files are `play_counts_all_reels.csv` and `instagram_reels_views_since_2026-01-01.csv`. Recorded play observation timestamps span December 11–14, 2026. The earlier export was recorded in the December 11 source snapshot.

## YouTube

Rows use the public video URL as the key. The source file, `youtube_videos_since_2026-01-01.csv`, contains 16,910 roster/upload rows. The 229 repeated uploads had identical metrics. Shared creator names appear together. The public channel name and ID identify the channel even when a creator display name is unavailable. `published_ist` is local publication time. `fetched_at_utc` is the December 11 observation time for the counters.

For a refresh, join Instagram observations using the reel shortcode and group YouTube uploads by video ID. Preserve missing readings and observation timestamps. If repeated observations differ, retain their timestamps before calculating totals.
