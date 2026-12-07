# How Reels, TikTok and YouTube Shorts distribute small-creator videos (late 2025–2026), and documented causes of near-zero views

Context for the report writer: the channel is a small English-learning account (a few hundred to low thousands of followers). It posts animated/motion-graphics vocabulary Shorts, 15–45 s, with English + Arabic on-screen text, ElevenLabs AI voice, sometimes AI painterly images or short AI clips. The same file is cross-posted to all three platforms (Buffer for IG + TikTok, Zernio API for YouTube), often in 4K, and some recent videos are split into "part 1 / part 2".

Labels used below: **[CONFIRMED]** = the platform says it officially. **[DATA]** = third-party dataset, not an official rule. **[FOLKLORE]** = creator belief with no official or data source found in this research.

## Q1. How does each platform's first test batch work, and which signals decide whether a video expands?

### Takeaway
All three platforms say the same thing: a new video is first shown to a small test audience that is not limited to followers, and it spreads only if that audience watches, shares or engages. Instagram names watch time, likes and sends (shares by DM) as its top three signals. TikTok names watch time, finishing, skips, shares, likes, comments and follows. YouTube says Shorts look for a "seed audience" and then grow or "taper off". No platform publishes exact thresholds, such as a required 3-second hold or average watch percentage.

### Cited Findings
- **Instagram [CONFIRMED]:** Every eligible post is first shown to "a small audience likely to enjoy it, whether or not they follow the poster". Top performers then reach a wider audience, and the best of those reach a wider group still. — [Instagram Creators: Recommendations and originality](https://creators.instagram.com/recommendations-and-originality)
- **Instagram [CONFIRMED]:** Mosseri (Jan 2025): "The top three signals that matter most for ranking are watch time, likes and sends." Also: "Likes are slightly more important for connected content, and sends are slightly more important for unconnected content." "Unconnected" means non-followers, so for a small account trying to reach new viewers, sends matter most. — [Social Media Today, 22 Jan 2025](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/)
- **Instagram:** "Average watch time, likes per reach and sends per reach" as the metrics to track is Social Media Today's advice, not Mosseri's wording. Comments are not in Mosseri's list. — [Social Media Today](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/)
- **TikTok [CONFIRMED]:** The For You feed ranks videos by predicted interactions: "Spend a certain amount of time viewing a video"; "Finish, skip, or favorite a video"; "Like, share, comment on, or mark a video as 'Not Interested'"; "Follow the video's author or interact with their profile." — [TikTok Transparency: recommendation system](https://www.tiktok.com/transparency/recommendation-system/?lang=hi)
- **TikTok [CONFIRMED]:** Similarity check: "If some of the videos... are too similar to each other... we replace them with others to ensure a greater variety in the content you see." — [TikTok Transparency](https://www.tiktok.com/transparency/recommendation-system/?lang=hi)
- **YouTube Shorts [CONFIRMED, older source]:** Todd Sherman, then Shorts product lead (Aug 2023), said the algorithm looks for a "seed audience" and traffic grows or "tapers off" depending on how that group responds. He said the Shorts feed prioritises diversity because viewers swipe without choosing what comes next. — [TechCrunch via Yahoo, 25 Aug 2023](https://finance.yahoo.com/news/youtube-demystifies-shorts-algorithm-views-161321949.html). This is from 2023 and may be out of date.
- **YouTube [CONFIRMED]:** Since the 2025 change, "Views are counted the moment a video starts to play across all formats." "Engaged views" are "how many times viewers stayed to watch past the initial seconds, not including any loops". "Stayed to watch" is "the percentage of times viewers stayed to watch past the initial seconds of a Short." — [YouTube Help 12220281](https://support.google.com/youtube/answer/12220281)
- **YouTube [CONFIRMED, 2023]:** YouTube does not publish the view threshold and changes it from time to time. — [Yahoo/TechCrunch](https://finance.yahoo.com/news/youtube-demystifies-shorts-algorithm-views-161321949.html)

### Inferences
- With almost no followers to lean on, a small account's video lives or dies on how strangers react in the first test. Those strangers swipe within a second or two if the opening frame does not grab them. A slow animated title card, or a motion-graphics intro before the word appears, probably hurts the "stayed to watch" / swipe metric more than anything else.
- For an educational vocabulary Short, Instagram's most useful signal to design for is sends ("send this to a friend who says X wrong"), because Mosseri says sends matter most for reaching non-followers.

### Gaps
- No official 2025–2026 source gives numeric thresholds, such as "X% must stay past 3 s" or the size of the first test batch. Third-party figures for these numbers are guesses and are not included.
- The "viewed vs. swiped away" wording does not appear on the current YouTube Help page. The current label there is "Stayed to watch" / engaged views. Creator Insider was not reached in this research.
- Official TikTok Creator Academy pages were not reached. A fetch of TikTok's FYF-standards page was blocked by a permission prompt.

## Q2. Documented causes of near-zero distribution: each cause, its status, how to detect it, how to fix it

### Takeaway
The confirmed, high-risk causes for this channel are: (1) visible watermarks or other platforms' logos on a cross-posted file, which make a Reel ineligible on Instagram; (2) identical or near-identical uploads, such as deleting and re-uploading the same file or posting the same video twice, where only the original is recommended or the repost is treated as spam; (3) unlabelled *realistic* AI content on Instagram since Dec 2026 (stylised or cartoon content is exempt); (4) on YouTube, "inauthentic" (mass-produced or repetitious) content, which is a monetization rule from July 2025 and not an officially stated reach rule; (5) community-guideline or recommendation-guideline flags, including engagement bait and off-platform links or QR codes. Scheduling through a third-party API is NOT officially penalised. The best available data shows a small gap for small accounts on Instagram and TikTok and a positive gap on YouTube. That data comes from a vendor.

### Cited Findings

**A. Unoriginal, recycled or reposted content and watermarks**
- **Instagram [CONFIRMED]:** To be recommended, content must be original, follow the Community Guidelines and have "no visible watermarks". — [Instagram Creators: Recommendations and originality](https://creators.instagram.com/recommendations-and-originality)
- **Instagram [CONFIRMED]:** When identical content appears more than once, only the original is recommended, matched on audio and visual signals. Materially edited content (new voiceover, remix) is not replaced. — [same](https://creators.instagram.com/recommendations-and-originality)
- **Instagram [CONFIRMED]:** Accounts that post content they did not "create or enhance in a material way" 10 or more times in 30 days are excluded from recommendations. Eligibility returns 30 days after the last unoriginal post. — [same](https://creators.instagram.com/recommendations-and-originality) (rules first announced April 2024)
- **Instagram [CONFIRMED, 30 Apr 2026]:** The rules now also cover photos and carousels. "Just adding a border, watermark, subtitles, or a credit in the captions" does not make content original. Accounts regain eligibility when "most of their recently posted photos, carousels, and reels are considered original in a 30-day period". Creators can check Account Status to remove content or appeal. — [Instagram Creators blog, 30 Apr 2026](https://creators.instagram.com/blog/rewarding-original-creators-on-instagram); [TechCrunch](https://techcrunch.com/2026/04/30/instagram-restricts-reach-of-content-aggregators-in-new-crackdown/)
- **YouTube [CONFIRMED for monetization only]:** "On July 15, 2025, YouTube is updating our guidelines to better identify mass-produced and repetitious content." Channels may be "suspended or removed from the YouTube Partner Program." The source says nothing about reach. — [Search Engine Journal](https://www.searchenginejournal.com/youtube-targets-mass-produced-content-in-monetization-update/550337/)
- **TikTok [CONFIRMED, wording general]:** Accounts that repeatedly post content that is allowed but FYF-ineligible can have the "account and its content being ineligible for recommendation", and that content may be "harder to find in search". "Content that is ineligible in the FYF may be restricted from monetization features." — [TikTok Community Guidelines: Accounts and features](https://www.tiktok.com/community-guidelines/en/accounts-features)
- **TikTok [CONFIRMED]:** In the Sept 13, 2025 guidelines rewrite, the long single list of FYF-ineligible content was removed and its items were spread across other sections. — [TechCrunch, 15 Aug 2025](https://techcrunch.com/2025/08/15/tiktoks-new-guidelines-add-subtle-changes-for-live-creators-ai-content-and-more/)

**B. Deleting and re-uploading; posting duplicates**
- **YouTube [CONFIRMED, 2023]:** Sherman advised against deleting and reposting Shorts because it "risks being seen as spam". — [Yahoo/TechCrunch](https://finance.yahoo.com/news/youtube-demystifies-shorts-algorithm-views-161321949.html)
- **Instagram [CONFIRMED]:** Duplicate audio and visual content is collapsed to the original (see A). A re-upload of your own identical file competes with your first upload.
- **TikTok [CONFIRMED in general form]:** The similarity check replaces videos that are "too similar to each other" in a viewer's feed. — [TikTok Transparency](https://www.tiktok.com/transparency/recommendation-system/?lang=hi)

**C. AI-generated content and labels**
- **YouTube [CONFIRMED]:** "Disclosing AI content alone won't limit a video's audience or impact its eligibility to earn money." Non-realistic AI content does not need disclosure. "Cloning one's own voice to create voice overs or dubs" counts as a minor change. Creators who consistently fail to disclose content that needs it risk penalties, including suspension from YPP. — [YouTube Help 14328491](https://support.google.com/youtube/answer/14328491?hl=en)
- **Instagram [CONFIRMED, 2 Dec 2026]:** Instagram will "restrict the reach" of *realistic* AI content that is not labelled, making it ineligible for recommendations to new audiences. Profiles that repeatedly do this lose recommendation eligibility. Labels "are informational and don't affect distribution". "Clearly stylized content doesn't require disclosures, such as cartoons and digital artwork." Creators are notified and can add the label or request a review. Instagram will also warn before publishing if a file carries industry-standard AI signals. — [TechCrunch, 2 Dec 2026](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/)
- **TikTok:** No official 2025–2026 statement on whether the AIGC label changes reach was found (see Gaps).

**D. Third-party schedulers and APIs (Buffer, Zernio)**
- **[DATA, vendor: Zernio, published 1 Dec 2026]:** 2.7M API posts were matched against native posts from the same account, in the same week and format, measured at day 7 (Mar–Nov 2026). Results:
  - Instagram feed posts: about −9% views overall, and −9% for accounts under 1K followers. Trial reels posted by API: about −78%. The cause is unexplained.
  - TikTok: about −8% overall; −11% for accounts under 1K; −7% for 1K–10K. For 1K–10K accounts the gap was −9% in their first month on the tool and −1% afterwards. Posts with 0 views after week one: 4.1% by API vs. 4.4% native.
  - YouTube: about +23% views by API, and +50% for channels under 1K subscribers.
  - Under 1% of API posts used platform music.
  - Caveats: observational study, and Zernio sells API publishing. — [Zernio blog](https://zernio.com/blog/do-scheduled-posts-get-less-reach.md)
- **Official:** No 2025–2026 platform statement saying API or scheduled posts are penalised was found. Older Buffer, Hootsuite and Metricool experiments found no penalty, but those are 2017–2020 era, so they may be outdated and were not fetched. — [Buffer experiment](https://buffer.com/resources/3rd-party-social-media-tools/); [Hootsuite experiment](https://blog.hootsuite.com/experiment-third-party-scheduling-instagram/)

**E. Posting frequency (several posts a day)**
- **[DATA, Buffer 2025]:** 11.4M TikTok posts from 150K+ accounts. Compared with 1 post a week, views per post were 17% higher at 2–5 posts, 29% higher at 6–10 and 34% higher at 11+ (each account compared with itself). Median views were flat, at 459 for 11+/week vs. 489 for 1/week. Higher frequency raises the chance of an outlier hit; it does not lift the typical post. — [Buffer TikTok study](https://buffer.com/resources/how-often-should-you-post-on-tiktok/)
- **[DATA, Buffer, Aug 2025]:** 2.1M Instagram posts from about 102K accounts. Reach per post was about 12% / 18% / 24% higher at 3–5 / 6–9 / 10+ posts a week than at 1–2. "Posting more reduces per-post reach" is not supported. — [Buffer Instagram study](https://buffer.com/resources/how-often-to-post-on-instagram/)
- **YouTube [CONFIRMED, 2023]:** Volume is not a factor in gaining traction: "quality over quantity". — [Yahoo/TechCrunch](https://finance.yahoo.com/news/youtube-demystifies-shorts-algorithm-views-161321949.html)

**F. Hashtags, captions, links**
- **Instagram [CONFIRMED]:** Since Dec 2025 the limit is 5 hashtags per reel or post. Mosseri (Feb 2025): hashtags "don't work" to increase reach. Mosseri (May 2025): they help people know what a post is about. — [Social Media Today, 18 Dec 2025](https://www.socialmediatoday.com/news/instagram-implements-new-limits-on-hashtag-use/808309/)
- **Instagram [CONFIRMED]:** "Clickbait or engagement bait" can make content ineligible for recommendation. — [Instagram Creators](https://creators.instagram.com/recommendations-and-originality)
- **TikTok [CONFIRMED, LIVE only]:** A LIVE that is "redirecting people to go off-platform" is ineligible for the FYF. Whether this applies to links in a normal video caption was not confirmed. — [TikTok CG: Accounts and features](https://www.tiktok.com/community-guidelines/en/accounts-features)
- **YouTube [CONFIRMED, 2023]:** Hashtags can be useful, but the advice is hard to generalise. — [Yahoo/TechCrunch](https://finance.yahoo.com/news/youtube-demystifies-shorts-algorithm-views-161321949.html)

**G. Other items asked about, with status**
- **Music (no sound vs. trending audio): [FOLKLORE / no official source found].** The only related data point: under 1% of API posts used platform music, so it is unknown whether music closes the API gap. — [Zernio](https://zernio.com/blog/do-scheduled-posts-get-less-reach.md)
- **Part 1 / Part 2 series: [no source found].** No platform statement found. Inference only: part 2 looks very similar to part 1, which may trigger the similarity filters in A and B, and viewers who see part 2 first lack context, which lowers retention.
- **4K / very high bitrate files: [FOLKLORE / no source found].** No 2025–2026 platform statement says 4K uploads reduce reach.
- **Aspect ratio / safe zones: [no official reach source found].**
- **Video length:** In 2023 YouTube said "no length is best". — [Yahoo/TechCrunch](https://finance.yahoo.com/news/youtube-demystifies-shorts-algorithm-views-161321949.html)

### Inferences
- The most likely confirmed risk for this channel is cross-posting the same file. If a TikTok-exported file carries the TikTok watermark, or any logo or handle burned in by another app, Instagram treats it as having a "visible watermark", and only the original of identical content is recommended. Export clean masters from the editor, never from TikTok's download.
- Deleting a weak video and re-uploading the identical file is a confirmed risk on YouTube (spam) and Instagram (duplicate collapse). It should stop.
- Painterly or cartoon AI images and ElevenLabs narration fall under "non-realistic / stylised", which needs no label on YouTube or Instagram, and labels do not reduce reach on either platform. Short *photoreal* AI clips should be labelled on Instagram, or they risk exclusion from recommendations.
- Buffer and Zernio are probably not the main cause. The best data suggests at most about 10% lower views for accounts under 1K on Instagram and TikTok. That is not near-zero. Posting natively via Trial Reels is a reasonable A/B test.
- Mass-produced vocabulary templates (same layout, same AI voice, a new word each time) are the format YouTube's "inauthentic content" rule describes. That rule officially affects monetization, not reach. Visible variation and a human touch (own cloned voice, varied hooks) reduce the risk.

### Gaps
- TikTok: no official 2025–2026 page reached that lists unoriginal, low-quality or watermarked content as FYF-ineligible. The FYF-standards page fetch was blocked, and the Sept 2025 rewrite spread those items across sections. TikTok's stance on whether the AIGC label affects reach was also not found.
- YouTube: no official statement that "inauthentic content" reduces Shorts *recommendations*. It is officially a YPP rule only.
- No sources found for part 1/part 2 series, 4K or bitrate effects, or trending audio vs. no sound (2025–2026).
- No independent (non-vendor) 2025–2026 study on scheduler or API reach was found.

## Q3. Tools and screens that show the problem

### Takeaway
Instagram has the clearest diagnostic: Account Status shows recommendation eligibility, lets you remove content or appeal, and notifies you about missing AI labels. TikTok has Content Check Lite in TikTok Studio on desktop, which checks FYF eligibility before posting, plus the For You traffic-source share in analytics. YouTube Studio shows engaged views and "Stayed to watch" for each Short.

### Cited Findings
- **Instagram [CONFIRMED]:** Use Account Status to check standing, delete affected content and appeal unoriginal-content decisions. — [Instagram Creators](https://creators.instagram.com/recommendations-and-originality); [Instagram blog, Apr 2026](https://creators.instagram.com/blog/rewarding-original-creators-on-instagram)
- **Instagram [CONFIRMED]:** Creators are notified when a post may be excluded for a missing AI label, and they can add the label or request a review. — [TechCrunch, Dec 2026](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/)
- **TikTok [CONFIRMED, test stage]:** "Content Check Lite" is a desktop web tool in TikTok Studio that checks uploaded videos for For You eligibility and flags "potential issues" before posting (July 2025). — [Engadget](https://www.engadget.com/social-media/tiktok-content-check-tells-creators-if-their-videos-will-be-blocked-from-for-you-pages-110015168.html)
- **YouTube [CONFIRMED]:** Studio → Analytics → Content → Shorts tab shows engaged views and "Stayed to watch". — [YouTube Help 12220281](https://support.google.com/youtube/answer/12220281)

### Inferences
- Diagnosis rule: if Instagram Account Status shows the account or reel is not eligible, the problem is a rule. If the status is clean but views are about 0–200, the problem is the first-test response (hook or retention). On TikTok, a For You traffic share near 0% points to an FYF eligibility problem; a normal For You share with few views points to weak retention. On YouTube, a low "Stayed to watch" points to the hook.

### Gaps
- No official TikTok help page on the "For You %" traffic source or on in-app "not eligible for recommendation" notices was fetched in 2025–2026. Older third-party explainers exist ([Lilach Bullock](https://www.lilachbullock.com/what-does-ineligible-for-recommendation-mean-on-tiktok/)) but were not verified.

## Q4. Proven fixes and expected recovery timelines

### Takeaway
The only official recovery timeline is Instagram's 30 days: eligibility returns once most posts in a 30-day window are original, or 30 days after the last unoriginal post. Fixing a missing AI label restores eligibility when the label is added or a review succeeds. YouTube and TikTok publish no recovery timelines for reach.

### Cited Findings
- **Instagram [CONFIRMED]:** 30 days after the last unoriginal post, or when most posts in a 30-day window are original. Deleting the offending posts and appealing through Account Status is supported. — [Instagram Creators](https://creators.instagram.com/recommendations-and-originality); [Instagram blog, Apr 2026](https://creators.instagram.com/blog/rewarding-original-creators-on-instagram)
- **Instagram [CONFIRMED]:** For a missing AI label, add the disclosure or request a review to restore eligibility. — [TechCrunch, Dec 2026](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/)
- **YouTube [CONFIRMED, 2023]:** Do not delete and re-upload. — [Yahoo/TechCrunch](https://finance.yahoo.com/news/youtube-demystifies-shorts-algorithm-views-161321949.html)
- **[DATA]:** Posting 3–5 times a week instead of 1–2 is linked to about 12% more reach per post on Instagram. Two or more posts a week is linked to about 17%+ more views per post on TikTok. — [Buffer IG](https://buffer.com/resources/how-often-to-post-on-instagram/); [Buffer TikTok](https://buffer.com/resources/how-often-should-you-post-on-tiktok/)

### Inferences
- A practical fix list for this channel:
  1. Export a clean master with no burned-in platform watermark or handle.
  2. Make each platform's upload a distinct file if possible: a different first second, cover or caption.
  3. Never delete and re-upload.
  4. Hook in the first second by showing the word or question immediately.
  5. Design for sends and saves.
  6. Use at most 5 relevant hashtags and no engagement-bait CTAs.
  7. Label photoreal AI clips; stylised art needs no label.
  8. Check Instagram Account Status and TikTok Content Check before blaming the algorithm.
  9. Make part 2 stand alone, or merge the parts.
  10. Measure for 2–4 weeks per change.

### Gaps
- No official recovery timelines for TikTok or YouTube were found. Folklore claims ("wait 14 days", "shadowban lasts 2 weeks") were not verified and are excluded.
