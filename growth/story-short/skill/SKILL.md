---
name: english-story-short
description: Turn one English idiom or phrase from Dawood's books into a 15–25 s vertical painterly animated story Short (YouTube Shorts, Reels, TikTok) for Gulf-Arabic B1–C1 learners — story, reference-sheet prompts, master video prompt, bilingual caption layer, cost check, publishing and a measured kill rule. Use for "قصة متحركة", "story short", "/animate" with an English phrase, or animated idiom Shorts.
---

# English story Short (painterly, 9:16)

Adapted from the "Animated Short Film" skill (one sentence → painterly film). The original
method lives in `references/painterly-method.md`; read its sections 2–6 and 9 for style locks,
plate templates, prompt skeleton and the repair table. This file says what changes for
English-learning Shorts on Dawood's channels.

Dawood speaks Gulf Arabic. Talk to him in Arabic with English terms on their own lines.

## 0. Why the format is built this way (his own numbers)

- His first story Short ("a blessing in disguise", 33 s, story first, phrase at the end) got
  142 IG views, 5.5 s average watch, 52 TikTok views.
- His quiz/list Reels where the answer is readable from frame 0 got 1,246–1,346 IG views,
  6.5–10 s average watch, 33–41 saves.
- On his Instagram, each extra second of average watch time multiplied views by about 1.2
  (48 reels, R² ≈ 0.68).

So a story Short only works here if the viewer knows from the first second what they will
learn. The story is the reason to stay; the phrase is the promise.

## 1. Pick the phrase

- One phrase per Short, from his books first: Everyday Informal English B2–C1, Mastering
  Synonyms, Mastering Idioms, the B1–C2 workbook. Note the book and level.
- Never repeat a phrase already used (check `growth/used-phrases.txt` in the repo; add to it).
- Prefer phrases with a visual situation a Gulf viewer has lived: family, work, school,
  majlis, traffic, weddings, football, Ramadan evenings.
- Alternate levels across the week (easy → hard mix), as agreed with Dawood.

## 2. Story in one sentence, then 5 beats ("Idiom Cold Open", 15–20 s default)

Research (Dec 2026): YouTube tests each Short on a small seed audience and swipe-aways stop
it; the first 1–3 s must make the topic clear; since 31 Mar 2025 every loop counts as a view,
so a clean loop helps. No verified English-learning channel runs this exact format yet, so
treat it as a test, not a proven winner.

Goal + obstacle + payoff, where the payoff is the moment the phrase is the only right word.

| s | Beat | Text layer (added by our pipeline, not by the video model) |
|---|---|---|
| 0–2 | The climax image or the situation already in motion | Question card from frame 0: the phrase or «وش يقول الأجنبي هنا؟», or an A/B choice |
| 2–8 | Complication, one clear action per shot | — |
| 8–12 | The English line spoken in the scene | Phrase card slams in: phrase · Arabic meaning · level chip |
| 12–17 | Consequence / warm resolution | Hamad explains in one Gulf sentence; second example on screen |
| 17–20 | Loop back to the frame-0 composition | One CTA (comment / mention / «كتاب»), varied per episode |

Rules: no idle opener; the phrase never arrives later than 12 s; total 15–25 s; one hero group,
one location, max 2 props. Vary the structure between episodes (the original skill warns
against repeating the same shot pattern).

## 3. Characters and culture

- Invented Gulf characters only; no real people, no brands, no logos.
- Modest, respectful dress (dishdasha, kumma, abaya, shayla); no romance plots; humour is
  family-friendly and never mocks a nationality or group.
- Keep a recurring cast so viewers recognise them (e.g. the Khalifa family: father, mother,
  big sister, little brother). Reuse the same character sheet across episodes.

## 4. Reference pack → master prompt

Tool notes (Dec 2026): Kling O3 takes up to 7 reference images and can bind a voice to a
character; Kling 3.0 builds a character from 2–4 images and plans several shots in one 3–15 s
generation; Seedance 2.0 takes up to 9 images (start/end frames cannot be combined with
reference images in one call); Veo pulls stylised characters toward realism, so avoid it for
the painted look. Keep shots about 5 s with one action each; use the last frame of one shot as
the start frame of the next. Draft cheaply (480p/720p), upscale to 4K at the end. For style:
"flat painted colour planes, visible brushwork, no photorealistic texture, maintain exact
appearance from reference image". For reference sheets, Seedream 5 Pro and GPT Image 2.5
held identity best in one vendor benchmark.

Use the original skill's plate prompts (character sheet, location plate, prop plate) with
these changes: vertical 9:16 location plates; faces in the middle 60 % of the frame; the
bottom 25 % kept calm for captions; no text in any image or video. Deliver plate prompts
first, inspect the images, then write the master prompt from the skeleton in
`references/painterly-method.md` §6, with the opening and closing style locks.

Picture is generated silent unless the chosen model's speech is good; voices are added after.

## 5. Voices, captions and assembly (free where possible)

- English line: a short ElevenLabs line (Simone, Ahmed, or a child voice from
  creative_list_voices) or the free Kokoro voice. Never George or Isabella.
- Arabic explanation: Hamad (Gulf), one sentence.
- Caption layer: our GSAP overlay (same look as the C1/Choice formats): question card,
  phrase card, Arabic meaning, level chip, CTA; @handle in `direction:ltr`.
- No music; sound effects only. Export 4K (2160×3840) and a 12–15 s TikTok cut.

## 6. Cost gate (mandatory)

Dawood wants credits spent carefully. Before any paid image or video job:
1. Price it with `estimate_only` (ElevenLabs) or `estimate_*_cost` (Higgsfield).
2. Tell him the total for the Short in credits and what remains this month.
3. Generate only after he agrees. One representative test before any batch.
Reference prices seen on 7 Dec 2026 (re-price every time; prices change):
- ElevenLabs Creator plan, default settings, one clip: Kling 3 Pro ≈ 5,090 credits,
  Seedance 2 Fast ≈ 7,330, Seedance 2.5 ≈ 14,000; one Gemini 3 Pro image ≈ 1,220.
- Higgsfield, vertical, credits per second: Kling O3 image-reference 2, Kling 3.0 pro with
  sound 2.5, Kling 4.0 reference 3.75, Veo 3.1 Fast 4, Seedance 2.5 Flash 720p 5,
  Seedance 2.0 1080p 12, Seedance 2.5 1080p 16 (≈ $0.049 per credit on the $49 / 1,000
  plan). GPT Image ≈ 0.75 credits. His Higgsfield balance was 0 credits; buying credits is
  his decision, never ours.
Cheapest path that still looks good: 2 clips per Short (hook + payoff), the middle beats
from the plates with our own free motion (parallax, puppet animation) where possible.

## 7. Publish and label

- Labels (Dec 2026): YouTube asks for disclosure only for realistic content, and says the
  label does not affect reach; Instagram does not require a label for clearly stylised
  cartoons but cuts reach for unlabelled realistic AI; TikTok requires labels for realistic
  AI and reads C2PA metadata, so AI-tool exports may get an automatic label anyway.
  Keep the look clearly painted, never photoreal, and label when in doubt.
- YouTube's "inauthentic content" policy targets repetitive template content with no
  narrative arc: every episode gets its own story, characters' situation and ending.
- Caption: Arabic first line with the situation, phrase on its own line, one question.
- Schedule through Buffer (IG/TikTok) and Zernio (YouTube) at 8 pm Muscat, one strong video
  per platform per day; Dawood reviews every new video before it is scheduled.

## 8. Measure and decide

- The daily stats task reports each video at 24 h and 72 h.
- Prediction before posting: write down the expected 72 h IG views for this Short from the
  format baselines (story Short 142, quiz/list 1,246–1,346) and the hook strength.
- No platform publishes a "good" retention number; compare with his own medians.
  Read IG Skip Rate (share skipped in the first 3 s) and the retention chart, YouTube
  "stayed to watch" and engaged views, TikTok average watch and % watched full.
- Judge at 72 h (seed-audience testing makes earlier reads unreliable).
- Kill: 3 episodes all below his IG median (~139 views) and below 6 s average watch.
  Scale: after 5–6 episodes, median ≥ 2× baseline with above-median watch time.
  If it wins on IG but fails on TikTok, test a new TikTok hook before dropping it there.
- Trial Reels need a public account with ≥ 1,000 followers; YouTube Test & Compare does not
  work on Shorts.
- Change one thing per episode (hook text, length, narrator, level) and log it.

## 9. Repair

Use the original skill's review table (§9 of `references/painterly-method.md`): style drift
to glossy 3D, identity changes, duplicated props, backward travel, empty opener, unresolved
ending. Fix the cause, regenerate only the broken shot.
