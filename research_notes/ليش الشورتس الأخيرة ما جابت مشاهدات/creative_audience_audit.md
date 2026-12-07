# Creative and audience-fit audit: why recent Mastering English Library Shorts underperform

Scope: (A) frame-by-frame audit of our own video files in /home/claude/igpush/video/, compared with per-post numbers in /home/claude/analysis/out/posts.csv; (B) web research on what works for Arabic-speaking English learners and for educational Shorts in general. `recent_posts.csv` did not exist when this was written, so the numbers come from posts.csv (snapshot that ends 6 Dec 2026). Frames, contact sheets (red lines = UI safe zones: top 14 %, bottom 25 %, right 12 %) and helper scripts are in /tmp/creative_audit/.

Method for Part A: ffprobe for length; frames at 0.0/0.5/1/2/3 s then every 3 s (ffmpeg, 640 px high); `silencedetect` (-35 dB, 0.25 s) for first voice; `ebur128` for integrated loudness; scene-change filter (>0.3) for hard cuts; build scripts in /home/claude/igpush/growth/ for voice and script text. No speech-to-text model was installed, so the first spoken words are taken from the build scripts and on-screen text, not from transcription.

## Q1. Our own files: what separates the winners from the losers?

### Takeaway
The winners (C1 upgrade, Swap #1 "very busy") are full-screen, high-contrast **list/upgrade utilities**. The promise ("your English is correct but exposes you as a learner" / "very busy sounds weak") is on screen in the first 0.5 s, and a new payoff (word + level + Arabic meaning + example) lands every 6–9 s. That earns saves and sends. The losers are **narrative-first**: the English payoff arrives late (Salim: about 24 s into 33 s), the picture is a 16:9 AI still letterboxed into 9:16 with tiny subtitles, very few visual changes, and the CTA sends people to YouTube. Average watch *percentage* is about the same for winners and losers (17–22 %). The gap is in **saves/shares per view**, plus the fact that the hook sells a clear learner benefit.

### Cited Findings (our data and files)

**Numbers (posts.csv; IG = Instagram, TT = TikTok, YT = YouTube Shorts)**
- IG C1 upgrade (5 Dec, 54.4 s): 1,343 views, 10.05 s avg watch (≈18.5 % of length), 15 shares, 33 saves (2.5 % save rate, 1.1 % share rate). — [posts.csv](/home/claude/analysis/out/posts.csv)
- IG Swap #1 "very busy" (6 Dec, 32.3 s): 553 views at snapshot time (the brief says about 1,250–1,350 later), 6.96 s avg watch (≈21.5 %), 4 shares, 16 saves (2.9 % save rate). — [posts.csv](/home/claude/analysis/out/posts.csv)
- IG Salim "blessing in disguise" Short (4 Dec, 33 s): 141 views, 5.53 s avg watch (≈17 %), 1 share, 2 saves (1.4 %). — [posts.csv](/home/claude/analysis/out/posts.csv)
- IG story "The Lost Word" (2 Dec, 19.4 s): 130 views, 2.45 s avg watch, 0 shares, 0 saves. IG trivia/tips (25 Nov–1 Dec): 116–169 views, 2.3–4.1 s avg watch, 0–3 shares. — [posts.csv](/home/claude/analysis/out/posts.csv)
- Medians by format on IG: c1 746, swap 553, stop_saying 168, contrast 135, tips 133, trivia 122, story 103, story_clip 21.5. On YT: c1 494, swap 805, word_origin 576 (coffee Short = 576), name_it 903, stop_saying 214, story 17, salim 39. — [posts.csv](/home/claude/analysis/out/posts.csv)
- TikTok has a floor of about 50–95 views for almost every format (c1 71, swap 67, stories 62–64, trivia 62–66, tips 60–79). The only exception is one stop_saying post at 286. TT avg watch is 1.3–3.7 s, except the 54 s c1 post at 6.39 s. — [posts.csv](/home/claude/analysis/out/posts.csv)

**Per-video audit (frames in /tmp/creative_audit/<name>_sheet.jpg)**

| Video | Length | Frame 0 | Hook text (words) | First voice | Payoff | Hard cuts | Loudness | End |
|---|---|---|---|---|---|---|---|---|
| short-c1-upgrade-3 (IG winner) | 53.8 s | **Empty navy screen** (nothing visible until 0.5 s; "C1" pops at 0.5 s, the yellow line "بس يفضحك إنك متعلم!" only by 2 s) | "C1 / كلامك صح… / بس يفضحك إنك متعلم!" ≈6 words, huge "C1" (~17 % of frame height) | 0.32 s | Item 1 fully revealed about 9 s; 5 items, roughly every 9 s | 0 (motion-graphics, card animations every ~1.5–3 s) | −24.7 LUFS | "أي وحدة أعجبتك؟" + "علّق «كتاب»… وتوصلك هدية" |
| swap-1-busy (IG winner) | 32.3 s | Full design from frame 0: "الأجنبي يسمعها ضعيفة…", crossed-out **Very busy**, "?" and a 3-2-1 countdown | ≈9 words | ~0 s (Hamad, Arabic) | First upgrade "tied up" at 5–6 s, then one every ~3–6 s, B1→C1 level bar | 0 | −25.6 LUFS | "أي وحدة بتستخدم؟ اكتبها" + "أرسلها لربعك اللي دايم يقول very busy 😅" + "تابع… الحلقة الجاية" |
| short-salim-blessing (loser) | 33.0 s | 16:9 painted still letterboxed in 9:16 over a blurred copy; headline **half faded in** (one word legible) | "سيارته خربت… قبل أهم مقابلة في حياته!" ≈7 words, no English, no learning promise | ~0 s | The phrase "a blessing in disguise" appears only at about 21–24 s | 1 in 33 s (2 stills with Ken-Burns) | −15.1 LUFS | "وش صار بعدها؟ قصة سالم كاملة على يوتيوب" (sends viewers off-platform) |
| short-coffee (word origin) | 37.6 s | Same letterbox layout; headline half faded in | "كلمة تقولها كل يوم… وأصلها عربي!" ≈7 words | ~0 s | "coffee" revealed at about 9 s; origin route map 18–27 s | 4 | −15.8 LUFS | "9 كلمات ثانية أصلها عربي – الفيديو الكامل على يوتيوب" |
| story-1-spill-the-beans v1/v2 | 19.9 s | Full-bleed 9:16 painted scene + Arabic question card ("أخوه الصغير خرّب المفاجأة 😳 وش يقولون بالإنجليزي؟") | ≈8 words | 0.40 s | "He spilled the beans!" at ~9 s (card sits at 6–20 % height, partly in the top UI zone) | 4 | −15.8 LUFS | "منو في بيتكم دايمًا يفضح المفاجآت؟ منشنه", loops back to the frame-0 pose |
| choice-1-borrow-lend | 25.4 s | Full design from frame 0: "وحدة غلط ❌ أي وحدة؟ قرر قبل العداد", A/B options, countdown 5 | ≈10 words + 2 English lines | 0.39 s | Answer at about 8–9 s | 0 | −13.6 LUFS | "اكتب جملتك" + "أرسلها لربعك اللي دايم يقول borrow me" |
| choice-2-part1 / part2 | 15.1 / 32.7 s | Same template; part 2 opens on the already-answered quiz + "الجزء 2: ليش I'm boring غلط؟" | ≈10 | ~0–0.4 s | Part 1 sets up the quiz; part 2 starts with the answer | 0 | −16.0 / −14.5 LUFS | Same CTA style |
| salim-vertical (long, 225 s) | 225 s | Letterboxed 16:9 with blurred fill; title "قصة سالم / 7 تعابير إنجليزية للشغل" in small type in the top UI zone | small | ~0 s | First phrase "take for granted" at about 30 s | 16 in 225 s | n/m | — |
| TikTok cuts (swap-tt 19.7 s, c1-tt 22.5 s) | — | Same as IG; c1-tt shows "C1" at frame 0 | — | swap-tt ~0 s; **c1-tt has 1.59 s of silence at the start** | 2 items instead of 5 | 0 | −25.7 / −23.9 LUFS | Same |

- Voices: Swap and Choice use "Hamad" (Gulf Arabic) for the hook, explanation and CTA, and "Simone" (English) for the words and example sentences. — [growth/swap/build.py, growth/choice/build.py](/home/claude/igpush/growth/)
- The story Short #1 brief already prescribes a frame-0 rule ("At 0.0 s the viewer already sees the situation AND the question card") as "the fix for our earlier story Short". — [growth/story-short/ep1-spill-the-beans.md](/home/claude/igpush/growth/story-short/ep1-spill-the-beans.md)
- Text size and safe zones (from the contact sheets). In the navy template the main words are about 5–7 % of frame height, white or yellow on dark navy, so they are very readable. Most CTAs sit at 85–92 % height ("تابع الحلقة الجاية", "علّق «كتاب»", "Swap the word · Episode 1"), which is inside the bottom ~25 % covered by the caption/username UI. Long words ("run off my feet", "snowed under") and the white sentence cards run to about 95 % of width, into the right-hand 12 % where the like/comment/share buttons sit. In the letterboxed Salim/coffee/salim-vertical files the English subtitle is roughly 1.5–2 % of frame height and the Arabic line about 1 %, too small to read on a phone. Their headline sits partly in the top 14 % zone.
- Template sameness: Swap #1, Choice #1, Choice #2 and C1 upgrade share the same navy background, "MASTERING ENGLISH LIBRARY" header, yellow pill tag at top right, progress bar, card style, yellow CTA box and wording ("أرسلها لربعك اللي دايم يقول…"). They differ only in the pill text and card layout.

### Inferences
- **Most plausible drivers of the IG gap, ranked:**
  1. **Value proposition visible at frame 0 and framed as a learner upgrade.** Winners name a weak/learner phrase and promise stronger ones with CEFR levels (B1→C1). That is an identity and self-improvement trigger, and it is save-worthy. Losers open on a story situation with no English and no learning promise, so the viewer cannot tell what they will get.
  2. **Save/send-worthiness.** Avg-watch % is similar (17–22 %), but saves per view are 2.5–2.9 % for winners against ≤1.4 % for losers, and shares are 15 and 4 against 1 and 0. Instagram names watch time, likes and sends as its top three ranking signals (see Q3), so list/upgrade content that people keep or send to a friend gets pushed further.
  3. **Payoff density.** Winners give a new payoff every 3–9 s, with the first by 5–9 s. Salim makes viewers wait about 24 s for its single phrase.
  4. **Picture format.** Letterboxed 16:9 stills with a blurred fill use only about a third of the screen, show tiny subtitles and change rarely (1 cut in 33 s). The winners are native 9:16 with large type and constant card animation.
  5. **Off-platform CTA.** "Full story on YouTube" on IG/TikTok asks viewers to leave. The winners ask for a comment, a send or the next episode.
- **What does not explain the gap.** Loudness: the winners are about 10 LU quieter (−25 LUFS) than the losers (−14 to −16), so they won despite being quiet, not because of it. Length: the 54 s C1 video won. Hard cuts: the winners have none. The frame-0 defect in the IG C1 file (an empty navy frame) did not stop it, but it is free reach left on the table.
- **TikTok is a different problem.** Every format, winner or loser, sits around 50–95 views with about 2–3 s average watch. Creative differences that move IG 10× do not move TikTok at all, which points to distribution or account-level causes (covered by other researchers) more than design. Creative fixes for TikTok: no silent start (c1-tt has 1.6 s of silence), louder mix, and the hook word in the first frame.
- **Template fatigue is not yet shown in the data.** The two winners *are* the template. The risk is later: four near-identical navy episodes in three days. Choice #1/#2 numbers were not in posts.csv, so I could not test fatigue.

### Gaps
- No per-second retention curves (IG/TT "where viewers dropped") were available, so "why 2.6 s on TikTok" stays inferred.
- Choice-1, choice-2 and spill-the-beans v1/v2 posts are not in posts.csv. Their results could not be compared.
- First spoken words were not transcribed (no Whisper in the container). Voices are taken from the build scripts.
- One snapshot per post, and only two winners, so the sample is small and confounded with posting date and time.

## Q2. Which Arabic-language English-learning creators win on short video, and with what format?

### Takeaway
I could verify only a few large Arabic-language English-teaching brands, and only at channel level. They are personality-led: a named teacher, Arabic titles and narration, method or motivation framing. I found no reliable 2025–2026 source that breaks down their Shorts/Reels/TikTok formats (face vs faceless, hook style, length). This is the biggest gap in Part B.

### Cited Findings
- ZAmericanEnglish (YouTube): 12.9M subscribers, about 692M total views, 874 videos, about 4.37M views in the 28 days to 7 Dec 2026, 7 uploads in that window. Top videos are Arabic-titled method or promise videos ("fluency in 120 days", "why you understand English but can't speak it"). — [vidIQ channel stats](https://vidiq.com/youtube-stats/channel/@zamericanenglish/)
- Dalilk Academy is described as one of the largest Arabic-language platforms for learning English. Founder Abdur Rahman Hijazi started it alone in 2014. It has reached 27M+ people, 12M+ follow his work, and the goal is 100M by 2030 (article dated 20 Nov 2026). The article names YouTube and free lessons and a speaking test, but not short-form formats. — [Gulf News](https://gulfnews.com/business/corporate-news/dalilk-academy-surpasses-27-million-people-reached-and-sets-sights-on-100-million-by-2030-1.500753760)
- A profile headline describes Ibrahim Adel as having taught 7 million people English for free. Only the headline was seen, not the article. — [Al-Ahram Gate](https://gate.ahram.org.eg/News/3211567.aspx)

### Inferences
- The largest Arabic English-teaching brands are built on a recognisable teacher and on **outcome and identity promises** ("you understand but can't speak", "fluent in 120 days"). That is the same psychological lever as our winning hook "كلامك صح… بس يفضحك إنك متعلم". It supports leaning into learner-pain and identity hooks in Gulf dialect.
- Our account is faceless. For the education niche, on-camera may have a modest edge on TikTok (see Q3). A recurring presenter, even a consistent illustrated or voiced persona like "Hamad", is the closest faceless substitute for the teacher-brand model these channels use.

### Gaps
- No verified list of Gulf or Saudi short-form English creators with Shorts/Reels/TikTok view data was found. Searches in Arabic and English returned tutor marketplaces and generic influencer lists. Direct profile observation (IG/TikTok) was not possible without a browser login. Recommended follow-up: check by hand 5–10 public profiles (for example the TikTok/IG accounts of ZAmericanEnglish, Dalilk, Ibrahim Adel) and log hook, face/faceless, voice language and length for their top 10 recent clips.

## Q3. What does research and platform data say about hooks, on-screen text, face vs faceless, AI voices and animation for educational Shorts?

### Takeaway
Platforms rank on watch time plus active signals (likes, sends), and YouTube now measures directly whether viewers "stayed to watch past the initial seconds". The best large-sample 2026 data says faceless with strong on-screen text does well on TikTok overall, **but in education, on-camera slightly beats faceless (1.06× vs 0.87×)**, and voiceover is the best faceless style. Vendor studies are biased and correlational.

### Cited Findings
- Instagram (Mosseri, Jan 2025): "The top three signals that matter most for ranking are watch time, likes and sends". He advises tracking average watch time, likes per reach and sends per reach. — [Social Media Today](https://www.socialmediatoday.com/news/instagram-shares-algorithm-2025/738034/)
- YouTube Shorts analytics reports "Stayed to watch": "The percentage of times viewers stayed to watch past the initial seconds of a Short." — [YouTube Help](https://support.google.com/youtube/answer/12220281)
- Virlo study (38,872 TikToks + 31,915 Reels, posted 1 Oct–5 Nov 2026, random by hour, views normalised to similar accounts). TikTok faceless 1.07× vs on-camera 0.95×. **Silent faceless with on-screen text 1.59×**, voiceover 1.06×, talking to camera 0.75×. Reels: faceless 1.00× vs on-camera 0.97×. **Education niche: faceless 0.87× vs on-camera 1.06×, best faceless style = voiceover.** Association, not causation. — [Virlo data](https://virlo.ai/data/faceless-content)
- Revid study (2.38M TikToks indexed since Jan 2026, pulled 15 Sep 2026): faceless averaged 2.2M views vs 1.6M for person-focused (medians 199k vs 105k). Share rates were the same (0.46 %). 16–30 s clips performed best. The sample is not random (skews toward videos that already performed), there is no niche breakdown, face detection is not described, and the vendor sells faceless video tools. — [Revid case study](https://www.revid.ai/case-studies/your-face-costs-views)
- Recurring-series advice (SocialPilot, Jun 2026): hold the premise constant and change the content; anchor on a consistent character, host or point of view; keep the "world" stable; judge a series by saves and shares per episode, comments asking for the next episode, and whether later episodes beat episode 1. No data on fatigue. — [SocialPilot](https://www.socialpilot.co/blog/social-media-content-series-guide)

### Inferences
- For our niche the data does not support "faceless is always better". Our faceless Arabic voiceover (Hamad) plus text is in the best *faceless* bucket for education, but a recurring presenter (face or a consistent character) may add more on TikTok.
- "Silent faceless with on-screen text" doing best on TikTok matches our template's strength: large, readable on-screen text that works with the sound off. So the text must carry the hook without audio from frame 0.
- AI voice: no source I found measures AI voice against human voice for reach. YouTube treats cloning one's own voice as a minor change that needs no disclosure (cited in the sibling note algorithm_zero_views.md). The quality and authenticity effect is unmeasured.

### Gaps
- I could not retrieve TikTok's own "first 3 seconds" creative statistic (the ads PDFs were found but not read). Treat any "X % of viewers decide in 3 s" figure as unverified unless sourced.
- No credible study found on animation vs live footage for educational Shorts, or on Arabic-speaking audiences specifically.

## Q4. Does a recognisable series template help or hurt (brand recognition vs fatigue)?

### Takeaway
The evidence and our own data favour a **fixed premise and identity with varied content and visuals**: keep the hook formula, persona, level ladder and colour accent; rotate the background, layout and "world" for each episode. Our winners prove the template is not the problem. Running four near-identical navy episodes back to back is an untested fatigue risk.

### Cited Findings
- Hold the premise constant and change the content, as in Immi Ramen's "Ramen on the Street": the food and people change, the setup does not. — [SocialPilot](https://www.socialpilot.co/blog/social-media-content-series-guide)
- Anchor with a consistent character or host; keep the world or setting stable; evaluate whether later episodes beat episode 1. — [SocialPilot](https://www.socialpilot.co/blog/social-media-content-series-guide)
- Instagram recommends only the original when identical content appears more than once, matched on audio and visual signals (cited in the sibling note algorithm_zero_views.md). Near-identical visual templates are *not* duplicates, but reusing the same audio bed and layout across many posts should be watched. — [Instagram Creators](https://creators.instagram.com/recommendations-and-originality)

### Inferences
- Make the series recognisable through its **premise and words** ("بدّل الكلمة #n", "مستوى C1", Hamad's voice, the yellow level chip). Do not rely on an identical background. Vary each episode's backdrop (a scene photo or illustration tied to the topic: office for "busy", money for "expensive"), the accent colour and the layout of the reveal.
- Test fatigue directly: compare episode 1 to episode n of each series on saves per view and 3-second hold.

### Gaps
- I found no quantitative study on template fatigue in short-form education.

## Q5. Concrete design rules (synthesis for the report writer)

### Takeaway
Rules below are derived from the Q1 audit and the Q3–Q4 sources. Each points to its evidence.

### Cited Findings
- Watch time, likes and sends rank Reels. — [Social Media Today](https://www.socialmediatoday.com/news/instagram-shares-algorithm-2025/738034/)
- YouTube measures "stayed to watch past the initial seconds". — [YouTube Help](https://support.google.com/youtube/answer/12220281)
- On-screen text and voiceover are the strongest faceless styles. Education leans slightly toward on-camera. — [Virlo](https://virlo.ai/data/faceless-content)
- Fixed premise and character, varied content. — [SocialPilot](https://www.socialpilot.co/blog/social-media-content-series-guide)

### Inferences (the rules)
1. **Hook, frame 0.** The first frame must already show the promise: the weak or learner phrase (crossed out) plus the payoff type ("5 أقوى منها", "C1"). No fade-ins, no empty frame (fix the IG C1 file), no half-visible headline (Salim/coffee). At most 6–10 words of Arabic hook. Use the identity or pain formula that won ("كلامك صح… بس يفضحك", "الأجنبي يسمعها ضعيفة").
2. **Voice.** Gulf-Arabic narrator speaks within 0.3 s, with no leading silence (c1-tt has 1.6 s). The English word is spoken by the English voice. Normalise the mix to about −14 LUFS (our winners are at about −25).
3. **Payoff timing.** The first English payoff lands by 5 s, then one new payoff every 3–6 s. For stories, show the target phrase in frame 0 as the question ("وش يقولون بالإنجليزي؟ ___ the beans"), never after 20 s.
4. **Text.** Main word at least 5 % of frame height, in yellow or white on a dark plate. Keep all text inside 14–75 % height and 0–88 % width. Move CTAs and episode tags out of the bottom 25 %. Delete 1–2 % height subtitles: if a line is not readable on a phone, cut it.
5. **Format.** Native 9:16 full-bleed only. Never letterbox 16:9 stills into 9:16. At least one visual change every 2–3 s (card, zoom, cut).
6. **Length.** On IG, 20–35 s with 3–5 items. A 54 s video can win if every 9 s has a payoff. TikTok cuts of 15–25 s must keep the strongest item first.
7. **Save and send design.** Each video is a mini cheat-sheet: levels (B1→C1), Arabic meaning, one example sentence, and an end card worth screenshotting. CTA: "أرسلها لربعك اللي…" or comment a word. Never "the full video is on YouTube" on IG or TikTok.
8. **Visual style and variety.** Keep the series identity (name pill, level chips, Hamad's voice, yellow accent). Rotate backgrounds and scenes per topic. Avoid four identical navy episodes in a row. Test one recurring presenter or character, since education skews slightly toward on-camera on TikTok.
9. **Formats to prioritise.** Upgrade lists (C1, Swap), A/B choice quizzes, and word-origin Shorts with a native 9:16 layout (coffee did 576 on YT). Deprioritise narrative-first story Shorts unless the phrase is visible at frame 0.

### Gaps
- These rules are untested on our account. Run A/B tests (for example IG Trial Reels) of the same script with frame-0 vs delayed promise, and with the navy template vs varied backgrounds, before treating them as settled.
