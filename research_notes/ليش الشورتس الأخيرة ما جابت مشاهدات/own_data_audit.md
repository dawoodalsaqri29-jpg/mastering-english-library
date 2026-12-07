# Own-data audit: why the recent Shorts got (almost) no views — Instagram, TikTok, YouTube, 16 Nov – 8 Dec 2026

Scope: READ-ONLY. Nothing was created, edited, scheduled, deleted or published. Data pulled 8 Dec 2026.
All times are Muscat (UTC+4). Numbers are exactly as the tools returned them; "missing" means the tool did not return the metric.

Sources used (cited below by short name):
- [Buffer-IG] = Buffer MCP `list_posts`, org 6ac96782a23ecf0487b2f9a8, channel 6ac96c3b6a5c39ccb668ecb3 (@dawood_alsaqri), status sent, includeMetrics, dueAt 15 Nov – 8 Dec (26 posts, single page, hasNextPage=false)
- [Buffer-TT] = same, channel 6add2bd2778b240e2fb5c61e (@omani_citizen) (22 posts, single page)
- [Buffer-Q] = Buffer `list_posts` status error/scheduled/sending/draft/needs_approval, dueAt 15 Nov – 12 Dec (all channels)
- [Buffer-ch] = Buffer `get_channel` for both channels
- [Zernio-YT] = Zernio `analytics_get_analytics`, platform youtube, account 6af4c184b3fa8e386a25057d, from 2026-11-10, view full (30 posts, 1 page; lastSync 2026-12-07T18:38Z)
- [Zernio-health] = Zernio `accounts_get_account_health`; [Zernio-subs] = `accounts_get_follower_stats` daily from 2026-11-01
- [Zernio-429] = `analytics_get_you_tube_channel_insights` and `analytics_get_you_tube_video_retention` → both refused: "[429] YouTube Analytics daily quota exhausted"
- [Baseline] = /home/claude/analysis/out/posts.csv (256 rows, 2 Sep – 6 Dec 2026)
- [ffprobe] = ffprobe on /home/claude/igpush/video/*.mp4
- Raw table: [recent_posts.csv](./recent_posts.csv) (79 rows: all IG/TT posts 16 Nov–7 Dec + all YT posts 10 Nov–7 Dec, with a `in_window` column)

## Q1. Which posts in the window flopped, which did fine, which never published or errored?

### Takeaway
The premise is only half true. On Instagram and TikTok no short video in the window fell under 50% of its platform median except the 225-second Salim full story on IG (17 views); the two most recent measured IG Reels are the best of the whole history (C1 #1 1,346 views, Swap #1 1,246). The real "almost no views" posts are (a) YouTube's run of animated-style explainers 21 Nov – 2 Dec (15–83 views for most, vs ~494 pre-window), (b) every long video (>3 min) pushed to YouTube/IG (2–17 views), (c) the IG carousels of 3–5 Dec (33–37 views, reach 8–13), and (d) the 7 Dec "Choice #1" post, which simply has not been measured yet on any platform. Nothing errored; three past-due IG drafts (incl. the coffee Reel) never went out.

### Cited Findings
**Platform medians used for the 50% test (short videos ≤60 s)**
- IG pre-window medians: 135 views (19 Oct–1 Nov, n=18) and 134.5 (2–15 Nov, n=24) → flop line ≈ 67 — [Baseline]
- TikTok pre-window medians: 85 (19 Oct–1 Nov, n=13) and 73 (2–15 Nov, n=14) → flop line ≈ 37–42 — [Baseline]
- YouTube Shorts pre-window median: 61 (19 Oct–1 Nov, n=25) but 493.5 (2–15 Nov, n=16) → flop line vs the most recent baseline ≈ 247. All-time YT "stop_saying" median 214 (p25 68, p75 460, n=26) — [Baseline]

**Instagram window (16 Nov – 7 Dec), all via Buffer** — [Buffer-IG]
| Posted (Muscat) | Format | File | Dur s | Views | Reach | Avg watch s | Likes | Shares | Saves | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 16 Nov Mon 20:06 | name-it #1 | name-it-7-words (Zernio media) | 53.0 | 142 | 126 | 4.17 | 2 | 1 | 2 | normal |
| 17 Nov Tue 20:08 | name-it #2 | name-it-7-more | 53.2 | 134 | 115 | 3.38 | 2 | 3 | 1 | normal |
| 18 Nov Wed 20:08 | name-it part 3 | name-it-part-3 | 53.2 | 124 | 114 | 4.86 | 1 | 0 | 0 | normal |
| 18 Nov Wed 22:34 | long-video teaser (bell horror) | bell-teaser-v2 | 23.2 | 76 | 61 | 2.36 | 1 | 0 | 0 | weak (56% of median), 2nd post that day |
| 19 Nov Thu 20:09 | name-it part 4 | name-it-part-4 | 53.4 | 142 | 122 | 5.41 | 2 | 0 | 0 | normal |
| 20 Nov – 2 Dec (13 posts, daily ~20:05) | animated-style explainers (comic-book, pictogram, stick-figure, map-reveal, chibi-history, whiteboard-hand, flat-vector, doodle-world, pixel-quest, founder-story, isometric, city-timelapse, storybook `_vertical_4K.mp4`) | — | 16.1–31.6 | 116–169 (median 130) | 99–151 | 2.26–5.09 | 0–6 | 0–5 | 0–3 | normal band |
| 3 Dec Thu 17:05 | full story (Salim) | salim-vertical-4K.mp4 | 225.2 | **17** | 11 | 11.53 | 1 | 0 | 0 | **FLOP** (13% of median) |
| 3 Dec Thu 20:03 | carousel (9 imgs) "5 أخطاء" | — | — | 33 | 13 | — | 1 | 0 | 0 | flop (not a video) |
| 4 Dec Fri 16:05 | story clip (Salim blessing) | short-salim-blessing-4K.mp4 | 33.0 | 142 | 118 | 5.51 | 2 | 1 | 2 | normal |
| 4 Dec Fri 20:04 | carousel (10) "وقّف عن very" | — | — | 37 | 13 | — | 0 | 0 | 1 | flop (not a video) |
| 5 Dec Sat 16:03 | **C1 upgrade #1** | c1-upgrade-1.mp4 | 54.4 | **1,346** | 1,167 | **10.07** | 36 | 15 | 33 | **WINNER** (comments 4) |
| 5 Dec Sat 20:06 | carousel (10) "I'm fine" | — | — | 35 | 8 | — | 0 | 0 | 0 | flop (not a video) |
| 6 Dec Sun 20:03 | **Swap #1 very busy** | swap-1-busy-4K.mp4 | 32.3 | **1,246** | 1,064 | **6.51** | 20 | 12 | 41 | **WINNER** |
| 7 Dec Mon 20:06 | Choice #1 borrow/lend | choice-1-borrow-lend-4K.mp4 | 25.4 | missing | missing | missing | missing | missing | missing | NOT YET MEASURED (Buffer returned no metrics) |

- "follows" was not returned for any IG video (only for carousel posts) → missing — [Buffer-IG]

**TikTok window, all via Buffer** — [Buffer-TT]
- Every TikTok post 16 Nov – 6 Dec sits between 43 and 83 views; window median 63 (n=21, excl. 7 Dec). No post under the ~40 flop line, none above 83. Saves and follows are not returned by Buffer for TikTok (missing).
- Examples: name-it #1 83 v / 2.53 s; pictogram 43 v / 1.86 s (window low); doodle-world 79 v / 3.73 s; Salim full 225 s story 72 v / 1.58 s; Salim blessing 52 v / 3.59 s; C1 #1 71 v / 6.34 s (highest TT avg watch in window); Swap #1 (separate 19.65 s TikTok cut swap-1-busy-tiktok-4K.mp4) 67 views with reach returned as 0 / 2.57 s.
- Choice #1 (7 Dec 20:10) returned all zeros, but its metricsUpdatedAt is 2026-12-06T17:55Z, i.e. before the post was sent (2026-12-07T16:10Z) → treat as not measured, not as a 0-view post.

**YouTube (Zernio)** — [Zernio-YT]
- Pre-window Shorts (10–15 Nov): Stop Saying "Easy" 203; Name it 903; promo 7; Stop saying "I'm fine" 39; Make or Do 1,010; Words from Arabic 928; Give up vs keep going 901.
- No YouTube posts at all 16–20 Nov.
- Animated-style explainers 21 Nov – 2 Dec (12 Shorts, 20–32 s, English titles, 17:0x Muscat): pictogram 233; stick-figure 158; map-reveal 463; chibi 45; whiteboard 33; flat-vector **15**; doodle 129; pixel-quest 67; founder-story 294; isometric 80; city-timelapse 62; storybook 83 → median 81.5. Ten of twelve are under the 247 flop line.
- Long videos: bell story 483 s → 17 views; Wren story 1,024 s → 2; Salim 226 s → 6; free-file video 316 s → 8; flame story 616 s → 3.
- December Shorts: Salim blessing clip 39; C1 upgrade (4 Dec 20:00) 105; **C1 upgrade "الحلقة 2" (5 Dec 19:59) 1,024**; **coffee origin (6 Dec 15:54) 635**; **swap very busy (6 Dec 20:31) 809**; choice #1 (7 Dec 20:31) 0 views but synced only ~2 h after publishing (lastUpdated 2026-12-07T18:38Z).
- Zernio reach, impressions, avg watch, completion rate and retention curve came back as 0/empty for every YouTube post; these are not supported for YouTube in this endpoint → recorded as missing.

**Errors / never published / upcoming** — [Buffer-Q], [Zernio-YT]
- No post with status error or sending in the window on any Buffer channel; Zernio reports scheduledPosts 0 for YouTube and no failed YT posts appear.
- Past-due IG DRAFTS that never published: coffee Reel (short-coffee-4K.mp4, 37.6 s, due 6 Dec 16:00); grammar-quiz carousel (due 6 Dec 20:00); native-replies carousel (due 7 Dec 20:00). They count as "no views" because they never went out. The coffee video did go out on YouTube (635 views).
- Next 3 days: SCHEDULED IG C1 upgrade #3 (short-c1-upgrade-3-4K.mp4, 53.8 s) 8 Dec 20:00; SCHEDULED TikTok C1 #3 cut (short-c1-upgrade-3-tiktok-4K.mp4, 22.45 s) 8 Dec 20:05. DRAFTS only (will not auto-post): IG thank-you carousel 8 Dec 20:00, idioms carousel 9 Dec 20:00, restaurant carousel 10 Dec 20:00.
- Files present locally but not found in any Buffer queue or Zernio YT list: choice-2-part1 (15.1 s), choice-2-part2 (32.7 s), story-1-spill-the-beans (v1 & v2, 19.9 s), long-1-15-expressions (411.7 s, landscape) — [ffprobe], [Buffer-Q]

### Inferences
- On IG and TikTok there is no recent collapse to "almost zero"; the felt drop is probably the contrast between two breakout Reels (1,246–1,346) and everything else stuck at the usual 116–169 (IG) / 43–83 (TT), plus the near-zero carousels and long videos.
- The 7 Dec Choice #1 post cannot be judged yet on any platform; its "0" on TikTok/YouTube is a measurement-timing artefact.

### Gaps
- IG Choice #1 metrics: not returned yet by Buffer (refreshes daily, up to ~24 h lag).
- Saves/follows on TikTok, follows on IG videos: not provided by Buffer.
- Exact YouTube video file per post is not exposed by Zernio (mediaItems "platform_withheld"); file mapping in the CSV is inferred from titles for 8 posts and marked "missing" for the rest.

## Q2. What do the flops share versus the winners?

### Takeaway
Format and save/share behaviour separate winners from the rest, not time, hashtags, caption language or cross-posting. Winners are concrete "your sentence is wrong / upgrade this word" formats (C1 upgrade, swap, coffee origin) that earned 33–41 saves and 12–15 shares on IG and ≥6.5 s average watch; every other short earned ≤3 saves and ≤5 shares. The deep flops are long (>3 min) videos and, on YouTube, the abstract AI-animated "style" explainers.

### Cited Findings
- Format medians in the window — IG: C1 1,346 (n=1); swap 1,246 (n=1); story clip 142; name-it 138 (n=4); animated explainers 130 (n=13); bell teaser 76; full Salim story 17 — [Buffer-IG]
- Format medians — YouTube Shorts: swap 809; coffee/word-origin 635; C1 564.5 (n=2: 1,024 and 105); animated explainers 81.5 (n=12); story clip 39; long videos 2–17 — [Zernio-YT]
- Format medians — TikTok: name-it 71; C1 71; swap 67; animated explainers 62 (n=13); story clip 52 (range of all formats 52–72) — [Buffer-TT]
- Engagement: IG winners saves 33 and 41, shares 15 and 12, avg watch 10.07 s and 6.51 s; all other IG videos in window saves 0–3, shares 0–5, avg watch 2.26–5.51 s (the 11.53 s Salim figure is on a 225 s video with 17 views) — [Buffer-IG]
- Within the non-winner IG band (views <1,000) avg watch does not predict views (Pearson r = −0.56, n=20; computed from [Buffer-IG]); across all 22 IG videos r = 0.48 — driven by the two winners.
- Duration: IG winners 54.4 s and 32.3 s; flat-band IG posts span 16.1–53.4 s (name-it posts were 53 s and stayed at 124–142) → length alone is not the driver — [Buffer-IG], [ffprobe]
- Long durations are the clearest flop signal: 225 s Salim = 17 IG / 6 YT views; YT 316–1,024 s videos 2–8 views — [Buffer-IG], [Zernio-YT]
- Posting time: IG C1 winner went out 16:03 (Sat), swap 20:03 (Sun); the flat band went out at 20:03–20:09 daily → time not the differentiator. YT winners at 19:59, 15:54, 20:31; the explainers at 17:0x; pre-window YT winners (900–1,010) also at 17:0x → time not the differentiator on YT either — [Buffer-IG], [Zernio-YT]
- Hashtags: every IG video in the window uses the same 4-tag set (#تعلم_الانجليزي #انجليزي #LearnEnglish + #EnglishVocabulary/#EnglishStory/#EnglishMistakes); YT explainers and pre-window YT winners both use "#shorts #shorts #LearnEnglish #EnglishVocabulary #تعلم_الانجليزي" → no difference — [Buffer-IG], [Zernio-YT]
- Caption first line: all IG/TT posts in the window open in Arabic, winners and flat band alike. On YT the window explainers had English titles and the December winners Arabic titles, but pre-window YT winners (Make or Do 1,010; Words from Arabic 928) had English titles → language is not a consistent driver — [Buffer-IG], [Buffer-TT], [Zernio-YT]
- Cross-posting the same file: the 13 explainers used the identical file on IG, TT and YT; the IG winners were also cross-posted (C1 #1 same file on TT; swap with a shorter TT cut) → cross-posting did not stop IG breakouts — [Buffer-IG], [Buffer-TT]
- Frequency: IG posted 2 items/day on 18 Nov and 3–5 Dec (video + carousel); YT 2–3/day on 29–30 Nov and 4–6 Dec. YT C1 ep2 (1,024) shared 5 Dec with a 316 s video (8 views); IG C1 #1 (1,346) shared 5 Dec with a carousel (35) → no visible same-day cannibalisation of the winners — [Buffer-IG], [Zernio-YT]
- Part-2 dependence: name-it parts 2–4 performed the same as part 1 on IG (124–142 vs 142); YT C1 "الحلقة 2" (1,024) beat its episode 1 (105). Choice-2 part 1/part 2 have not been posted — [Buffer-IG], [Zernio-YT]
- Scheduler: all IG/TT posts went out via Buffer ("via":"buffer", shareMode customScheduled) — winners and flat band alike. Early name-it assets were hosted on media.zernio.com, later ones on raw.githubusercontent.com/Buffer backfill — [Buffer-IG], [Buffer-TT]

### Inferences
- The shared trait of the winners is a personal-correction hook ("كلامك صح… بس يفضحك", "كم مرة قلت very busy", "coffee أصلها من وين؟") with a list worth saving; save + share counts 10× the norm are what pushed them beyond followers. The flat band (name-it, animated explainers) gets watched by roughly the same ~100–150 people every time and never gets saved.
- The YouTube explainer run (comic-book, pictogram, flat-vector, etc.) was the worst-performing short format of the period; its abstract "tips/history" angle and English titles moved away from the mistake/contrast angle that won 900–1,010 views pre-window.
- Long videos posted into Shorts-first channels/Reels (225–1,024 s) get almost no distribution; on IG a 225 s video exceeds the usual Reel length, which may explain reach 11 (not verified from a platform source here).

### Gaps
- AI-generated label/flag: neither Buffer nor Zernio returns whether IG/TikTok/YouTube labelled a post as AI-generated.
- Voice used per video, on-screen hook text, and first-frame design are not in the tool data.
- Only one sample each of C1, swap, coffee on IG → format effect is suggestive, not proven.

## Q3. Did reach drop for ALL posts at once (account-level suppression), or only for certain formats?

### Takeaway
No account-level drop on Instagram or YouTube; TikTok shows slow erosion, not a "zero-view jail". YouTube's slump (21 Nov – 2 Dec) is format-specific and reversed on 5–6 Dec with the C1/swap/coffee Shorts, while subscribers rose 55 → 74. Account health is clean.

### Cited Findings
- IG window median 133.5 (n=22) vs 135 and 134.5 in the two prior fortnights; interquartile 121–142 in the window → stable, then two breakouts on 5–6 Dec — [Baseline], [Buffer-IG]
- IG reach tracks views closely on Reels (e.g. 142 views / 126 reach; 1,346 / 1,167) — [Buffer-IG]
- IG carousels 3–5 Dec: reach 13, 13, 8 — carousel-specific, not account-wide (Reels the same days got 118–1,167 reach) — [Buffer-IG]
- TikTok medians: 85 (19 Oct–1 Nov) → 73 (2–15 Nov) → 63 (window); avg watch 2.81 s pre-11-16 → 2.085 s in window; lowest single post 43 views — [Baseline], [Buffer-TT]
- YouTube account health: status "healthy", token valid, all posting and analytics scopes granted, issues [], analyticsSync ok — [Zernio-health]
- YouTube subscribers 55 (12 Nov) → 56 (18 Nov) → 57 (25 Nov) → 60 (30 Nov) → 68 (6 Dec) → 74 (7 Dec); growth +19 (34.55%) since 1 Nov; channel totals 106 videos, 19,329 views — [Zernio-subs]
- Buffer channels: IG not disconnected, not locked, queue not paused; TikTok same — [Buffer-ch]

### Inferences
- The YT drop began after a 5-day posting gap (16–20 Nov) and coincided exactly with the switch to the animated-style explainer format; it ended the day the format switched back to mistake/upgrade content. That pattern points to format, not a penalty.
- TikTok @omani_citizen never escapes its ~60-view first test pool, for any format — even the IG winners got 67–71. That is an account-level distribution ceiling (small/young account, Arabic+English niche), but not a shadowban: views never fall to 0–10.

### Gaps
- IG and TikTok follower counts / follower growth over time: not returned by Buffer `get_channel`; Zernio has no IG/TikTok accounts (instagram,tiktok analytics query returned 0 posts).
- IG/TikTok account-status warnings (Account Status, Community Guidelines strikes) are not visible through these tools.

## Q4. Platform specifics: IG views vs reach vs followers; TikTok "zero-view jail"; YouTube views/retention

### Takeaway
IG: reach ≈ 85–90% of views on Reels, so views are mostly unique accounts; followers unknown. TikTok: stuck at 43–83, not 0 — a low-ceiling pattern, not jail. YouTube: views per Short are the only reliable metric; retention and swipe-away could not be fetched (quota).

### Cited Findings
- IG views/reach examples: 169/151, 157/135, 1,246/1,064, 1,346/1,167; Salim 17/11 — [Buffer-IG]
- TikTok: 21 measured posts, min 43, max 83, median 63; reach equals or nearly equals views except Swap #1 (67 views, reach 0 as returned) — [Buffer-TT]
- YouTube retention, average view duration, swipe-away: requests refused with "429 YouTube Analytics daily quota exhausted … succeed again after midnight Pacific Time" — [Zernio-429]

### Inferences
- With TikTok avg watch around 1.5–2.6 s on 20–53 s videos, most TikTok viewers swipe within the first 2–3 seconds; the first frame/hook on TikTok is the weak point. C1 #1 had the best TT hold (6.34 s) but still only 71 views.

### Gaps
- YouTube retention curves, average view duration, Shorts "shown in feed vs. chose to view" (swipe-away) — blocked by quota; retry after midnight PT (≈ 12:00 Muscat 9 Dec).
- IG follower count and IG reach split followers/non-followers — not exposed by Buffer.

## Q5. Per-platform medians, window vs baseline, and format ranking

### Takeaway
IG window median 133.5 ≈ baseline 135 (flat); TikTok 63.5 vs 80 baseline (−21%); YouTube Shorts 105 (n=17) vs 493.5 in the fortnight before (−79%), recovering in December. Format ranking (cross-platform): C1 upgrade ≈ swap > word-origin (coffee) > name-it ≈ story clip > animated-style explainers > long-video teaser > full long videos > carousels.

### Cited Findings
- Window (16 Nov – 6 Dec, excl. unmeasured 7 Dec) medians: IG 133.5 (n=22 videos; Shorts-only 134, n=21); TikTok 63.5 (n=22; Shorts-only 63); YouTube all videos 73.5 (n=22), Shorts ≤60 s 105 (n=17) — computed from [Buffer-IG], [Buffer-TT], [Zernio-YT]
- Pre-window medians (videos, all before 16 Nov): IG 135 (n=43), avg watch 4.55 s; TikTok 80 (n=27), avg watch 2.81 s; YouTube 60.5 (n=84) overall, 493.5 for 2–15 Nov Shorts — [Baseline]
- Window avg watch medians: IG 3.895 s, TikTok 2.085 s — [Baseline]
- Known winners reconfirmed from live data: IG C1 #1 1,346 views / 10.07 s; IG Swap #1 1,246 / 6.51 s — [Buffer-IG]

### Inferences
- The decline the owner sees is real on YouTube (explainer period) and mild on TikTok; on Instagram the floor is unchanged and the ceiling just rose.
- Practical read for the report writer: keep producing the correction/upgrade/swap formats with a save-worthy list; stop putting >3-minute videos into the Shorts/Reels feeds; drop or rework the abstract animated explainer format; TikTok needs a different first 2 seconds rather than a different format.

### Gaps
- Single-sample formats (C1, swap, coffee on IG) — need 3–5 more posts each to confirm.
- Choice #1 (7 Dec) and C1 #3 (8 Dec) results pending; re-pull Buffer metrics after ~24 h.
