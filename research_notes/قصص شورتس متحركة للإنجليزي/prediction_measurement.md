# Predicting and measuring Short/Reel performance (YouTube Shorts, Instagram Reels, TikTok), 2026: a method for a ~hundreds-of-followers account

Context given by the coordinator (owner's own data, Dec 2026, not externally verified): IG reels median ~139 views (old formats); new quiz/list formats 1,246–1,346 views at 6.5–10 s average watch; regression on 48 reels: +1 s average watch ≈ ×1.2 views (R² ≈ 0.68); TikTok stuck at 43–105 views with 2–3 s average watch; YouTube Shorts median ~214, best formats 576–1,010.

Research date: 7 Dec 2026. Every cited claim has a source. Anything without a source is under Inferences or Gaps.

## 1. What each platform's 2025–2026 distribution signals are (official sources)

### Takeaway
All three platforms say retention is the core signal. Instagram names three ranking signals: watch time, likes per reach and sends per reach. Sends matter more for reaching non-followers. TikTok says finishing a video counts more than weak signals, and that follower count is not a direct factor. YouTube changed the public Shorts "view" on 31 Mar 2025 so that every start or replay counts. The old filtered metric survives as "engaged views", and that is the one to measure format quality with.

### Cited Findings
**YouTube Shorts**
- Announced 26 Mar 2025, effective 31 Mar 2025: a Shorts view counts each time a Short starts to play or replay, with no minimum watch time. Before, a view needed a certain number of seconds watched. YouTube said the change aligns Shorts with TikTok and Reels. — [TechCrunch, 26 Mar 2025](https://techcrunch.com/2025/03/26/youtube-is-changing-how-youtube-shorts-views-are-counted)
- The old metric is now called "engaged views". It shows how many viewers chose to keep watching and sits under "Advanced Mode" in YouTube Analytics. Engaged views still set earnings and YPP eligibility. — [TechCrunch, 26 Mar 2025](https://techcrunch.com/2025/03/26/youtube-is-changing-how-youtube-shorts-views-are-counted)
- YouTube Help defines engaged views as "How many times viewers stayed to watch past the initial seconds, not including any loops. This does not include co-views." Views are counted "the moment a video starts to play across all formats." — [YouTube Help, "Understand your YouTube content performance" (retrieved Dec 2026)](https://support.google.com/youtube/answer/12220281)
- The same Help page says that from November 2026, Shorts views count when playback starts and include co-views estimated from TV viewing. This does not change YPP earnings or eligibility. — [YouTube Help 12220281 (retrieved Dec 2026)](https://support.google.com/youtube/answer/12220281)
- YPP earnings use "engaged Shorts views". Eligibility uses "qualified Shorts views". — [YouTube Help 12220281](https://support.google.com/youtube/answer/12220281)
- Seed-audience model: each Short is first shown to a small, targeted "seed audience" and is pushed wider if that group engages. vidIQ attributes this to YouTube's Todd Sherman in a Creator Insider interview. This is second-hand via vidIQ; the original video was not fetched. — [vidIQ, "How Does the YouTube Shorts Algorithm Work" (pub. 29 Dec 2025, reviewed 2 Dec 2026)](https://vidiq.com/blog/post/youtube-shorts-algorithm/)

**Instagram Reels**
- Adam Mosseri (Jan 2025): "The top three signals that matter most for ranking are watch time, likes and sends." Also: "Likes are slightly more important for connected content, and sends are slightly more important for unconnected content." Connected means followers and unconnected means non-followers. Comments were not among the named signals. — [Social Media Today, 22 Jan 2025](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/)
- Social Media Today suggests tracking average watch time, likes per reach and sends per reach in Insights. That is the outlet's framing of Mosseri's comments, not a direct quote. — [Social Media Today, 22 Jan 2025](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/)

**TikTok**
- TikTok's official explainer (18 Jun 2020, still the main official statement; no newer official weighting document was found) lists the inputs as user interactions (likes, shares, follows, comments, content created), video information (captions, sounds, hashtags) and device/account settings, which "receive lower weight". — [TikTok Newsroom, "How TikTok recommends videos #ForYou", 18 Jun 2020](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you/)
- On weighting: "A strong indicator of interest, such as whether a user finishes watching a longer video from beginning to end" gets more weight than weak signals. — [TikTok Newsroom, 18 Jun 2020](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you/)
- "neither follower count nor whether the account has had previous high-performing videos are direct factors." — [TikTok Newsroom, 18 Jun 2020](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you/)
- Newly uploaded videos or videos "under review" may not yet be eligible for For You. — [TikTok Newsroom, 18 Jun 2020](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you/)

### Inferences
- The owner's IG regression (+1 s average watch ≈ ×1.2 views) fits Mosseri naming watch time as a top-three signal. Its R² of 0.68 suggests watch time explains most, but not all, of the spread. Sends per reach is the obvious second variable to add, because sends drive reach to non-followers.
- Since 31 Mar 2025, YouTube public views include replays and instant swipes. Compare formats on engaged views and the "stayed to watch" percentage, not on public views. Very short or looping Shorts inflate public views relative to engaged views.
- TikTok at 2–3 s average watch is very low. The platform weights watching to the end, so the TikTok gap is most likely retention, not follower count, which TikTok says is not a direct factor. This inference fits the official statement but has not been tested on his account.

### Gaps
- No official 2025–2026 TikTok document gives updated signal weights (rewatch, completion threshold, first-batch size). The Transparency Center page (tiktok.com/transparency/recommendation-system) could not be fetched (robots-blocked). Claims about TikTok first-batch sizes (e.g., "200–500 viewers") circulate in blogs, but no primary source was found, so none are given here.
- The Creator Insider video with Todd Sherman was not viewed directly. The seed-audience description is second-hand via vidIQ.

## 2. What analytics each platform gives creators, and sourced benchmark values

### Takeaway
Each platform gives a "did they stay past the opening" metric: YouTube "stayed to watch" (formerly shown as "viewed vs swiped away"), Instagram Skip Rate (first 3 s) plus a retention chart, and TikTok average watch time plus "watched full video" %. No platform publishes a universal "good" value, and no reliable third-party benchmark with stated method was found. The "≥70% viewed vs swiped" figure could not be sourced, so it should not be used as a benchmark. The defensible baseline is the account's own median for videos of the same length and format.

### Cited Findings
**YouTube Shorts**
- YouTube Help: the Shorts "How viewers engaged" card shows "The percentage of times viewers stayed to watch past the initial seconds of a Short." The same definition is given for "Stayed to watch". Other Shorts cards: key metrics, how viewers find your Shorts (Shorts feed, search, channel pages, browse, external), top Shorts, top remixed. — [YouTube Help 12220281 (retrieved Dec 2026)](https://support.google.com/youtube/answer/12220281)
- The current YouTube Help text does not define a metric called "viewed vs swiped away". It uses "stayed to watch". A vendor synthesis also uses the newer "chose-to-view / stayed-to-watch" wording. — [YouTube Help 12220281](https://support.google.com/youtube/answer/12220281); [Bytecap research page, 17 Jul 2026](https://www.bytecap.io/research/youtube-shorts-retention-benchmarks)
- Benchmarks: a 2026 vendor evidence synthesis says YouTube publishes no universal retention threshold, so it "avoids inventing one". It recommends comparing against the channel's own Shorts of similar length, format and topic. — [Bytecap, 17 Jul 2026](https://www.bytecap.io/research/youtube-shorts-retention-benchmarks)
- vidIQ's Shorts algorithm guide gives no numeric benchmark for viewed vs swiped away. It only says a high swipe-away rate points to a weak opening or the wrong audience. — [vidIQ (reviewed 2 Dec 2026)](https://vidiq.com/blog/post/youtube-shorts-algorithm/)
- Anecdotal, unverified method: vidIQ relays third-party claims (Nate Black, "35 billion views" study) that 13 s or 60 s Shorts perform best and that channels with 200+ Shorts see growing views. No methodology is published. — [vidIQ](https://vidiq.com/blog/post/youtube-shorts-algorithm/)

**Instagram Reels**
- Aug 2025: Instagram added a per-Reel retention chart and announced that Skip Rate would replace View Rate. Skip Rate is "the percentage of views from people who decided to skip your reel during those first 3 seconds." The old View Rate was the share of plays that went past 3 s. — [Social Media Today, 24 Aug 2025](https://www.socialmediatoday.com/news/instagram-adds-retention-insights-reels/758464/)
- Instagram's own guidance on the retention chart: "you'll always see a downward slope, but the flatter the line, the more engaged your audience is." — [Social Media Today, 24 Aug 2025](https://www.socialmediatoday.com/news/instagram-adds-retention-insights-reels/758464/)
- Metricool (Feb 2026, updated Jun 2026): "there is no official Instagram source (so far)" for a good skip rate. Its tiers are qualitative only (about half skipping is average). No data or sample is given. — [Metricool, Instagram Reel analytics](https://metricool.com/instagram-reel-analytics/)
- Not confirmed: the brief mentions a "typical skip rate" comparison metric. None of the fetched sources (Social Media Today Aug 2025, Metricool 2026) confirm that Instagram shows a "typical skip rate" against the account's other Reels. Check it in the app.

**TikTok**
- TikTok analytics per-video Content tab: average watch time, total play time, reached audience, "watched full video" % (share who watched to the end), video views by section/source (For You, profile, etc.). Some per-post metrics only cover the past 7 days. — [Buffer, TikTok analytics guide, 18 Sep 2026](https://buffer.com/library/tiktok-analytics/)
- Buffer's data (millions of posts, no published method details) says very short clips (0–3 s) have the highest completion rates, while 180–600 s videos have the highest median views. These are qualitative chart readings, not benchmarks for a small account. — [Buffer, 18 Sep 2026](https://buffer.com/library/tiktok-analytics/)

### Inferences
- Use relative benchmarks. Instagram skip rate: compare each new format to the median skip rate of the last 20–30 reels of similar length. YouTube: compare stayed-to-watch % and engaged views to the channel's own median. TikTok: compare average watch time as a share of video length, and watched-full-video %.
- Average watch time in seconds favours longer videos. When formats differ in length, also look at average watch ÷ duration (completion proxy). Otherwise a 30 s video at 8 s and a 10 s video at 8 s look the same, and on TikTok, finishing the video is what TikTok says counts.

### Gaps
- No primary or method-documented benchmark was found for: YouTube stayed-to-watch / viewed-vs-swiped (the "≥70%" figure is unsourced), Instagram skip rate, or TikTok completion rate. Several vendor blogs give numbers without data; they are left out on purpose.
- Unconfirmed whether IG shows a "typical skip rate" comparison, and whether the YouTube Studio card is still labelled "Viewed vs swiped away" in the app (Help text says "stayed to watch").
- TikTok's "first 2 seconds" retention metric could not be confirmed in an official source.

## 3. Fair test design for small accounts (posts per variant, read windows, Trial Reels, YouTube Test & Compare, TikTok)

### Takeaway
Only Instagram has a native non-follower test: Trial Reels. It needs a Public account with ≥1,000 followers since Jul 2025. Metrics arrive at about 24 h and auto-share uses the first 72 h of views. YouTube Test & Compare does not work on Shorts. No official TikTok equivalent was found. So a hundreds-of-followers account has to rely on repeated posts per format, a fixed read window and comparison against its own median.

### Cited Findings
- Trial Reels launched 10 Dec 2024: "Trial reels will be shown to non-followers first." Followers do not see them in Feed or the Reels tab. Views, likes, comments and shares show after about 24 hours. An optional auto-share to followers triggers if the reel performs well, judged on "the views it receives within the first 72 hours" (no threshold published). — [Instagram @creators blog, 10 Dec 2024](https://creators.instagram.com/blog/instagram-trial-reels)
- Jul 2025 expansion: Mosseri confirmed Trial Reels for "all creators with at least 1,000 followers and an account set to "Public."" Results come at about 24 h, with comparisons to the creator's earlier trials. — [Social Media Today, 13 Jul 2025](https://socialmediatoday.com/news/instagram-expands-access-trial-reels/752895/)
- YouTube Test & Compare: "You are not able to A/B test Shorts, Scheduled Lives, and Premiere videos at this time" / "A/B testing is not available for Shorts." For long videos it tests up to 3 titles and/or thumbnails, picks the winner on watch time (not CTR), runs a few days to 2 weeks, is desktop-only, and needs advanced features. Low impressions can stop a winner being declared. — [YouTube Help, "A/B test titles & thumbnails" (retrieved Dec 2026)](https://support.google.com/youtube/answer/16391400)
- TikTok: newly uploaded videos may not be eligible for For You right away. — [TikTok Newsroom, 18 Jun 2020](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you/)
- Buffer notes some TikTok per-post metrics are only kept for 7 days, so record them inside that window. — [Buffer, 18 Sep 2026](https://buffer.com/library/tiktok-analytics/)

### Inferences (method proposal, not sourced benchmarks)
- Posts per variant: social video views are heavy-tailed. Judging a format on one post is unreliable. A practical minimum is 3 posts per format before a "kill" and 5–6 before a "scale". This is a statistical judgement, not a platform rule. With his IG data the new formats (1,246–1,346) are about 9× the old median (139), so 3 posts are enough to see an effect that size. Smaller effects (e.g., +30%) would need many more posts.
- Read windows: record each post at fixed ages: 1 h, 24 h, 72 h and 7 days. Use 72 h as the main comparison window, the same window Instagram uses for Trial Reels auto-share. Record TikTok before day 7, when per-post data starts to expire.
- Keep everything else fixed: same posting slot, same weekday mix, similar length (±2 s), same caption/hashtag style. Change one element per test (hook, format, voice, length). Alternate formats (A, B, A, B…) so a time trend doesn't favour one.
- Measure on the right metric per platform: YouTube = engaged views and stayed-to-watch % (not public views since Mar 2025); IG = average watch time, skip rate, sends per reach, likes per reach; TikTok = average watch time ÷ length, watched-full-video %, share of views from For You.
- At ≥1,000 followers, move IG format tests to Trial Reels. That separates "followers liked it" from "strangers liked it", which matters because Mosseri says sends drive non-follower reach.

### Gaps
- Trial Reels eligibility after Jul 2025: no source found showing the 1,000-follower threshold was lowered or removed by Dec 2026. Check in-app.
- No official TikTok A/B or "test with non-followers" feature for organic posts was confirmed in this research.
- No source gives the minimum sample size per variant for organic short-form tests.

## 4. Simple predictive rules from early signals to final views; published correlation studies

### Takeaway
No published, method-documented study was found that maps first-hour views, swipe rate or average watch to final Shorts/Reels views. The best predictor available is the owner's own regression (+1 s average watch ≈ ×1.2 views, R² ≈ 0.68 on 48 IG reels). It fits the official signal statements and should be used as an in-house forecast and re-fitted as data grows.

### Cited Findings
- Instagram uses early performance as its own decision rule: Trial Reels auto-share depends on "the views it receives within the first 72 hours." — [Instagram @creators blog, 10 Dec 2024](https://creators.instagram.com/blog/instagram-trial-reels)
- YouTube shows each Short to a seed audience first and expands if it engages, which supports reading early engaged-view and stayed-to-watch data as a leading indicator (second-hand via vidIQ, attributed to Todd Sherman). — [vidIQ](https://vidiq.com/blog/post/youtube-shorts-algorithm/)
- Watch time is a named top ranking signal on Instagram, and finishing a video is a named strong signal on TikTok. — [Social Media Today, 22 Jan 2025](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/); [TikTok Newsroom, 18 Jun 2020](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you/)
- A 2026 vendor synthesis found no official retention threshold and reports no correlation data. — [Bytecap, 17 Jul 2026](https://www.bytecap.io/research/youtube-shorts-retention-benchmarks)

### Inferences (forecasting method built on the owner's data; the formulas are the coordinator's figures applied, not external findings)
- **IG watch-time model.** If views ≈ base × 1.2^(avg watch s), then each extra second of average watch multiplies expected views by about 1.2. +3 s ≈ ×1.73 and +5 s ≈ ×2.49. Use it to (a) forecast a new reel once its 24 h average watch is known and (b) set a retention target for a desired view level. Re-fit the base and the factor monthly. Add sends per reach and skip rate as extra predictors to test whether R² goes above 0.68.
- **Early-ratio rule.** For each platform, compute from his own history the median ratio of 72 h views ÷ 24 h views (and 7-day ÷ 72 h). Forecast final views = 24 h views × that ratio, and flag posts whose ratio is above the 75th percentile (still being pushed). This needs only his own data. No external ratio was found to cite.
- **Leading indicators, in order of use:** (1) IG average watch and skip rate at 24 h vs. his own medians; (2) YouTube stayed-to-watch % and engaged-views ÷ views vs. channel median; (3) TikTok average watch ÷ duration and watched-full %, plus the For You share of views. A post that beats its format median on (1)–(3) at 24 h but has low views is likely still in seed testing. Wait for 72 h before judging.
- **TikTok diagnosis:** 2–3 s average watch (vs. 6.5–10 s for his best IG formats) means viewers leave in the opening. Under the IG regression that gap would be worth roughly ×2–×4 in views, if TikTok behaves similarly (unverified; the coefficient comes from IG data only). Test the hook first-frame and on-screen text on TikTok before changing format.

### Gaps
- No published correlation study (vidIQ, Buffer, Hootsuite, Metricool, 2025–2026) with method and numbers linking first-hour or early retention metrics to final short-form views was found.
- Whether the IG ×1.2/s coefficient carries over to YouTube Shorts or TikTok has not been tested. It should be re-estimated per platform from his own data.

## 5. How to set kill/scale thresholds per format

### Takeaway
No platform or reliable study publishes kill/scale thresholds. Set them from the account's own distribution per platform (median and quartiles), judged at a fixed window (72 h) over several posts per format, on the retention metric each platform says matters.

### Cited Findings
- Platforms publish no universal retention thresholds, and comparing against your own similar Shorts is the recommended approach. — [Bytecap, 17 Jul 2026](https://www.bytecap.io/research/youtube-shorts-retention-benchmarks); [Metricool, 2026](https://metricool.com/instagram-reel-analytics/)
- YouTube's own test tool picks winners on watch time and needs enough impressions to declare one. This supports judging on watch-based metrics and not acting on thin data. — [YouTube Help 16391400](https://support.google.com/youtube/answer/16391400)
- Instagram's own early window for judging a reel is 72 hours (Trial Reels auto-share). — [Instagram @creators blog, 10 Dec 2024](https://creators.instagram.com/blog/instagram-trial-reels)

### Inferences (proposed rules; thresholds come from his own data, not external benchmarks)
- Baseline per platform = median 72 h views and median retention metric of the last ~20 posts. From the coordinator's data: IG ≈ 139 views (old formats), YouTube Shorts ≈ 214, TikTok ≈ 43–105.
- **Kill** a format if, after 3 posts, all three are below the platform median on both views and the retention metric (IG average watch / skip rate; YT stayed-to-watch %; TikTok average watch ÷ length).
- **Keep testing** if results are mixed: at least one post above the 75th percentile, or retention above median while views lag (possible seed-test delay or bad timing). Post 2–3 more.
- **Scale** a format if, after 5–6 posts, the median is ≥2× the platform baseline and retention is above the account median. Example: his IG quiz/list formats at ~1,250–1,350 vs. 139 clear this by a wide margin; YouTube best formats at 576–1,010 vs. 214 also clear it. Then raise the bar: the new baseline becomes the winning format's median, and later variants are tested against it.
- **Cross-platform:** a format that scales on IG but fails on TikTok should get a TikTok-specific hook test, not be dropped across all platforms, because each platform's opening retention differs (TikTok average watch is 2–3 s vs. 6.5–10 s on IG for him).
- Log every post in one sheet: platform, format, length, post time, views at 1 h/24 h/72 h/7 d, engaged views (YT), stayed-to-watch % (YT), average watch, skip rate (IG), sends, likes, reach, watched-full % (TikTok), For You share (TikTok). Re-fit the watch-time model monthly.

### Gaps
- No sourced kill/scale thresholds exist in official or method-documented third-party material. The thresholds above are a proposed internal policy and should be presented that way.
