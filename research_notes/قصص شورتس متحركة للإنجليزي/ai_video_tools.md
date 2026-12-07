# Multi-reference image-to-video models for consistent painterly 2D vertical Shorts (state as of 7 Dec 2026)

Scope note: the brief named Seedance 1.0/1.5/2.0, Kling 2.x/3.x/O1 and Veo 3.x. By December 2026 both platforms the creator uses offer newer models (Seedance 2.5 / 2.5 Flash, Kling O3, Kling 4.0, Gemini Omni Flash 1.1, MiniMax H3). Those are included because they change the answer. Higgsfield credit quotes below are **live quotes taken on 2026-12-07 through the Higgsfield connector (`estimate_video_cost`, no job submitted)**. They are exact for the parameters sent, but the tool says a quote "does not validate that the request is ready to generate", so check the cost shown in the Higgsfield UI before spending.

## Decision table (summary of the findings below)

| Model | Where (ElevenLabs / Higgsfield) | Reference inputs | Max length per generation / extend | 9:16 | Max resolution | Native audio / English dialogue | 2D painterly retention (evidence is weak) | Higgsfield credits (quoted 2026-12-07) |
|---|---|---|---|---|---|---|---|---|
| Seedance 2.0 (std) | both | up to 9 images + 3 videos + 3 audio (Replicate); start/end frames cannot be combined with references | 4–15 s | yes | EL: 1080p; EL guide says up to 4K; Higgsfield up to 4K | yes; dialogue in quotes; lip-sync to audio refs | follows refs closely when the reference set is consistent (vendor blog) | 120 cr / 10 s 1080p with audio = 12 cr/s |
| Seedance 2.0 Fast / Mini | both | Fast: 9 img + 3 vid + 3 audio, 12 combined (EL docs) | 4–15 s | yes | 720p | yes | same family | blog: Fast 28 cr / 8 s 720p; Mini 20 cr / 8 s 720p, 8 cr / 8 s 480p |
| Seedance 2.5 | both (Higgsfield's default video model) | EL docs: up to 30 images, 10 videos, 10 audio; EL model guide: "up to 10" (conflict) | 4–30 s; separate Extend model (4–30 s) | yes | EL docs say 480/720p; EL schema and Higgsfield list 1080p and 4K (4K "rolling out") | yes | not independently tested | 160 cr / 10 s 1080p with audio = 16 cr/s |
| Seedance 2.5 Flash | Higgsfield | start/end + image/video/audio refs | 4–30 s | yes | 720p | yes | not tested | 50 cr / 10 s 720p = 5 cr/s |
| Seedance 1.5 Pro | EL (deprecated) | start/end frames only | 4–12 s | yes | 720p | yes | — | retired by ByteDance 11 Nov 2026: avoid |
| Kling 3.0 | both | EL: start/end frames + multi-angle refs; Higgsfield exposes start/end only; Elements from 2–4 images | 3–15 s, multi-shot inside one generation | yes | 1080p (Higgsfield also offers a "4k" mode) | yes; English, Chinese, Japanese, Korean, Spanish; US/UK/Indian accents | rated narrowly ahead for anime style (vendor blog) | 25 cr / 10 s pro with sound = 2.5 cr/s (12.5 cr / 5 s) |
| Kling O3 (Omni) | both | up to 7 images/elements, or 4 with a video ref; voice can be bound to an element | 3–15 s, multi-shot | yes | 1080p | yes | as Kling | `kling_o3_image_reference` 20 cr / 10 s pro with sound = 2 cr/s |
| Kling 4.0 | Higgsfield (EL lists `kling-4` in its API enum) | start/end + image + video refs | 3–30 s | yes | 720p / 1080p / 4K | not stated in listing | not tested | 37.5 cr / 10 s 1080p reference-to-video = 3.75 cr/s |
| Kling O1 | EL | start/end, image, video refs (no count given) | 5 or 10 s | yes | depends on input | not stated | — | — |
| Veo 3.1 | both | EL: start, end + image refs; Higgsfield: start image only | 4, 6 or 8 s | yes | 1080p (EL); Google API had 4K | yes (integrated audio) | tends to pull stylised characters toward realism (vendor blog) | quality "high" 80 cr / 8 s = 10 cr/s; Fast "basic" 32 cr / 8 s = 4 cr/s |
| Veo 3.1 Fast / Lite | both | Fast: start/end; Lite: start (EL) | 4/6/8 s | yes | Fast 1080p; Lite 720p | yes | as Veo | see above |
| Gemini Omni Flash 1.1 | EL | up to 10 images + 3 videos | 3–10 s; Extend to 40 s combined | yes | up to 4K | yes | not tested | — |
| MiniMax H3 | both | 9 img + 3 vid + 3 audio, 12 combined | 4/5–15 s | yes | 768p native, 2K/4K upscaled | yes | not tested | not quoted |

Approximate dollars: on Higgsfield's $49 / 1,000-credit plan (about $0.049 per credit, per Higgsfield's own blog), 12 cr/s is about $0.59/s, 16 cr/s about $0.78/s, 2.5 cr/s about $0.12/s and 10 cr/s about $0.49/s. These are my arithmetic on a list price; the effective rate depends on the plan.

---

## Q1. Which models take several reference images (character sheet + location + prop), how many, how long per generation, and can they extend?

### Takeaway
Seedance 2.x has the largest reference budget: 9 images plus 3 videos and 3 audio on 2.0, and 10 or more on 2.5, which also runs 30 s and has an Extend model. Kling O3 takes up to 7 images/elements and binds a voice to a character. Veo 3.1 is the weakest for multi-reference work: 8 s maximum, and on Higgsfield only a start frame.

### Cited Findings
- Seedance 2.0 (Replicate/BytePlus spec): up to 9 images, 3 videos (15 s total max) and 3 audio files (15 s total max); audio needs at least one image or video. A first-frame image is supported; a last frame only with a first frame; **frame inputs cannot be combined with reference images**. Aspect ratios include 9:16. Prompts up to 4,000 characters (BytePlus recommends under 600 English words) — [Replicate Seedance 2.0 llms.txt](https://replicate.com/bytedance/seedance-2.0/llms.txt)
- ElevenLabs Image & Video docs (retrieved 2026-12-06): Seedance 2.0 4–15 s, 480p/720p/1080p, 9:16 supported, image/video/audio refs (no count given); Seedance 2.0 Fast and Mini take up to 9 image, 3 video and 3 audio refs, 12 combined; **Seedance 2.5 4–30 s, up to 30 images, 10 videos (30 s combined), 10 audio**; Seedance 2.5 Video Extend adds 4–30 s; Seedance 2.5 Video Edit edits input up to 30 s — [ElevenLabs docs: Image & Video](https://elevenlabs.io/docs/creative-platform/playground/image-video)
- ElevenLabs' own model guide (read through the ElevenLabs connector on 2026-12-07) says Seedance 2.5 has a "much larger reference budget (upto 10 image, video, and audio refs)" and clips up to 30 s, and says to prefer 2.5 over 2.0. This conflicts with the "30 images" figure in the docs — ElevenLabs connector `creative_get_model_guide` (bytedance-seedance-v2), 2026-12-07
- ElevenLabs schema for Seedance 2.5 (connector, 2026-12-07): `duration_secs` 4–30, resolution 480p/720p/1080p/4k, aspect ratios include 9:16, input ports `start_frame`, `end_frame`, `reference_images`, `reference_videos`, `reference_audios`, `generate_audio` on by default — ElevenLabs connector `creative_get_model_schema`
- Higgsfield model catalog (connector, 2026-12-07): `seedance_2_5` is the default video model, "multi-shot continuity", modes t2v / omni_reference / video_edit / video_extension, 4–30 s, 480p–4K, 9:16; `seedance_2_0` 4–15 s, 480p–4K, std/fast; `kling3_0` 3–15 s, 9:16, start/end image only; `kling_o3_image_reference` 3–15 s, image references; `kling4_0` 3–30 s, 720p/1080p/4K, start/end + image + video refs; `veo3_1` 4/6/8 s, 9:16, **start_image only**; `veo3_1_lite` start + end image — Higgsfield connector `models_explore`
- Kling 3.0 Omni: up to 7 images/elements with no video input, or up to 4 when a video is provided; images ≥300 px, ≤10 MB; one 3–10 s video; max 15 s per generation; native custom multi-shot with per-shot duration, framing, angle and camera control; Element Consistency Control, multi-angle image elements, video-based character elements (3–8 s) and voice binding; 1080p/720p, 4K not mentioned (page published 6 Feb 2026) — [Kling 3.0 Omni user guide](https://kling.ai/quickstart/klingai-video-3-omni-model-user-guide)
- Kling 3.0: 3–15 s; Multi-Shot and Custom Multi-Shot; start & end frames; element from 2–4 reference images or a character video; "three or more characters can be referenced in one scene" — [Kling VIDEO 3.0 user guide](https://kling.ai/quickstart/klingai-video-3-model-user-guide)
- ElevenLabs list: Kling 3.0 and Kling O3 3–15 s, 1080p, 16:9/1:1/9:16; Kling O1 5 or 10 s; Kling 2.6 5/10 s start frame only; Kling 2.5 start frame only; Veo 3.1 4/6/8 s, 720p/1080p, 16:9 and 9:16, start, end and image refs; Veo 3.1 Fast start/end; Veo 3.1 Lite start frame, 720p; Gemini Omni Flash 1.1 3–10 s, up to 4K, up to 10 image and 3 video refs, Extend up to 40 s combined; MiniMax H3 9 img + 3 vid + 3 audio refs — [ElevenLabs docs](https://elevenlabs.io/docs/creative-platform/playground/image-video)
- Seedance 1.5 Pro is deprecated and "ByteDance retires the model on November 11, 2026" — [ElevenLabs docs](https://elevenlabs.io/docs/creative-platform/playground/image-video)
- The Veo 3.1 Preview in the Gemini API was shut down on 22 Oct 2026; Google points users to Gemini Omni Flash or the GA models via its Enterprise platform — [Google Gemini API video docs](https://ai.google.dev/gemini-api/docs/video)

### Inferences
- For a 10–30 s Short with a recurring character, Seedance 2.5 (or 2.5 Flash for drafts) is the only option here that covers the whole Short in one generation (30 s) while taking a character sheet, location and prop as separate references. Kling 4.0 also reaches 30 s on Higgsfield but its reference limits were not found.
- Seedance's rule that frames cannot be combined with references (stated for 2.0) means choosing per shot between "start frame" mode (exact composition) and "omni-reference" mode (identity from several sheets). Do not plan on both in one call.
- Veo 3.1 on Higgsfield cannot take a character sheet as a reference, only a first frame. That rules it out as the main multi-reference engine there.

### Gaps
- No official per-model maximum image count for Kling 3.0 (non-Omni), Kling O1, Veo 3.1 on ElevenLabs, or Kling 4.0.
- Seedance 2.5 reference limit is unclear: ElevenLabs docs say 30 images, ElevenLabs' model guide says 10.
- No first-party ByteDance Seed page was read for Seedance 2.5; specs come from ElevenLabs and Higgsfield.

## Q2. Which models keep a hand-painted 2D look best? Failure modes and prompt fixes

### Takeaway
No rigorous independent benchmark of painterly 2D style retention was found. The only comparison found comes from a vendor (Elser AI): Kling narrowly ahead on anime style, Seedance faithful when the references agree with each other, and Veo tending to pull stylised characters toward realism. Treat this as weak evidence and run a cheap side-by-side test first.

### Cited Findings
- Elser AI (5 Aug 2026; a platform that resells access to these models, no stated test count or prompts): Kling rated narrowly ahead on anime style fidelity; Seedance "can follow anime references closely when the input package is coherent"; Veo "is capable of anime output" but may "gently pull a stylized character toward realism" and add unneeded movement. Kling can "still produce drift" during fast turns, occlusion, hand contact, or when several characters cross. Seedance gets confused by conflicting references — [Elser AI: Kling vs Seedance vs Veo for Anime](https://www.elser.ai/blog/kling-vs-seedance-vs-veo-for-anime-videos)
- Prompt fixes from the same source: for Kling, write the prompt as a shot plan, use a strong character element, reduce simultaneous actions and keep key design details visible in the references; for Veo, add "flat cel shading", "clean ink outlines", "restrained facial animation", "no photorealistic texture"; for Seedance, keep the references consistent with each other — [Elser AI](https://www.elser.ai/blog/kling-vs-seedance-vs-veo-for-anime-videos)
- ElevenLabs' Seedance guide: "Negative prompts work" ("no distortion, no stretching"); for image-to-video "describe the motion, not the image"; lock identity with "maintain exact appearance from reference image" or "consistent character throughout, no deformation or drift"; "Use one continuous action per clip. Multi-beat narratives drift"; for start/end frames write a prompt that bridges the two states; avoid "abstract or heavily stylized prompts without specificity" — ElevenLabs connector `creative_get_model_guide` (Seedance family), 2026-12-07
- Seedance (BytePlus) advice: start with 5-second clips while experimenting; be specific about camera, lighting and mood — [Replicate Seedance 2.0](https://replicate.com/bytedance/seedance-2.0/llms.txt)

### Inferences
- Painterly 2D drifts most in fast motion and big camera moves, because the model has to invent unseen sides and textures. Slow push-ins, small gestures and a locked-off camera keep the brushwork stable. This follows from the drift triggers above (fast turns, occlusion, hand contact).
- Practical anti-3D prompt block (adapted from the cited fixes): "hand-painted 2D storybook illustration, visible brush texture, flat lighting, clean ink outlines, restrained facial animation, no 3D render, no CGI, no photorealistic texture, no glossy shading, maintain exact appearance from reference, no deformation." Put the painted style in the reference images too: a painted start frame does more than words.
- Extra limbs, morphing hands and garbled on-screen text are common to all of these models. Add English captions in the editor, never inside the generated video.

### Gaps
- No quantitative or independent (non-vendor) test of watercolour or painterly 2D retention across Seedance 2.x, Kling 3/O3/4 and Veo 3.1 was found.
- No Reddit or Discord reports were collected within the tool budget.

## Q3. Native speech and lip-sync for short English lines, or add the voice separately?

### Takeaway
Seedance 2.x, Kling 3.0/O3, Veo 3.1, Gemini Omni and MiniMax H3 all generate audio natively. Kling 3.0 lists English with accents, and Seedance can lip-sync to an uploaded audio reference. For a narrator voice that must be identical across every Short, the evidence favours making the voice separately and then driving or dubbing lip-sync.

### Cited Findings
- Seedance 2.0: native audio via `generate_audio` (dialogue, sound effects, music); dialogue goes in double quotes in the prompt; "Lip-sync uses reference audio" — [Replicate Seedance 2.0](https://replicate.com/bytedance/seedance-2.0/llms.txt)
- ElevenLabs: Seedance audio-to-video "upload an audio track and the model choreographs video to the sound with beat-matched cuts and lip sync"; a wired audio reference needs `generate_audio` on, or the track is discarded and the render is silent — ElevenLabs connector model guide, 2026-12-07
- Kling 3.0 native audio: Chinese, English, Japanese, Korean, Spanish; English accents include American, British and Indian; lip movements in dialogue described as "natural and coherent" (no named lip-sync feature) — [Kling 3.0 guide](https://kling.ai/quickstart/klingai-video-3-model-user-guide)
- Kling O3: character elements can have a bound voice, so the voice carries across shots — [Kling Omni guide](https://kling.ai/quickstart/klingai-video-3-omni-model-user-guide)
- ElevenLabs also offers dedicated lip-sync models for dubbing an existing clip with new audio (sync-lipsync-v3, sync-lipsync-v2-pro, veed-lipsync) and for animating a still into a talking head (omnihuman-v1.5, creatify-aurora) — ElevenLabs connector model list, 2026-12-07; Higgsfield lists `sync_so`, `dubbing`, `voice_change` — Higgsfield connector `models_explore`
- Elser AI adds lip-sync after the visual sequence is approved, rather than relying on native per-model lip-sync — [Elser AI](https://www.elser.ai/blog/kling-vs-seedance-vs-veo-for-anime-videos)

### Inferences
- The cheapest reliable route for a recurring narrator: (1) make the voice line in a TTS or clone tool; (2) feed it to Seedance as an audio reference so the mouth follows it, or generate silent and dub with a sync model only on shots where a mouth is visible. Native generated voices change from clip to clip, which breaks a recurring character.
- If most shots are narration over action with no visible mouth, turn native audio off where pricing allows (Kling has a sound toggle; Seedance `generate_audio`) and add voice and music in the edit.

### Gaps
- No measured English lip-sync quality comparison for painted 2D faces was found.
- No public figure for how much switching audio off saves on ElevenLabs.

## Q4. Costs: ElevenLabs credits per second, Higgsfield credits, free tiers

### Takeaway
ElevenLabs does not publish per-model video credit rates; the UI shows the cost before each generation, and video needs a paid plan. On Higgsfield, live quotes show Kling 3.0/O3 is by far the cheapest per second (2–2.5 cr/s), then Veo 3.1 Fast (4 cr/s) and Seedance 2.5 Flash (5 cr/s), while Seedance 2.0/2.5 at 1080p costs 12–16 cr/s.

### Cited Findings
- ElevenLabs cost depends on "the model and the settings you choose, such as resolution and, for video, duration"; hover over the remaining generations to see the credits before submitting; free plan gets three image generations a day, and "Video generation is only available on our paid subscriptions." No per-model numbers are published — [ElevenLabs help: How much does Image & Video cost?](https://elevenlabs.io/docs/help-center/product/flows-image-video/image-video/how-much-does-image-video-cost.md)
- ElevenLabs docs: for Seedance 1 Pro "Aspect ratio and resolution do not affect generation credits, but duration does"; for Veo 3.1 "Enabling and disabling sound will change the generation credits"; 4 generations cost four times 1 — [ElevenLabs docs](https://elevenlabs.io/docs/creative-platform/playground/image-video)
- The ElevenLabs connector schema does not expose credit costs either (checked for Seedance 2.5, 2026-12-07)
- **Higgsfield live quotes, 2026-12-07 (9:16):** Seedance 2.5 10 s 1080p with audio = 160 cr; Seedance 2.0 std 10 s 1080p with audio = 120 cr; Seedance 2.5 Flash 10 s 720p with audio = 50 cr; Kling 3.0 pro 10 s sound on = 25 cr (5 s = 12.5 cr); Kling O3 image-reference pro 10 s sound on = 20 cr; Kling 4.0 reference-to-video 10 s 1080p = 37.5 cr; Veo 3.1 (preview variant, quality "high") 8 s = 80 cr; Veo 3.1 Fast (quality "basic") 8 s = 32 cr — Higgsfield connector `estimate_video_cost`
- Higgsfield's own pricing blog (byline 24 Jun 2026, says prices verified Oct 2026): plans $15/mo for 200 credits, $49/mo for 1,000 (about $0.049/credit), $129 for 3,000 (about $0.043/credit). Seedance 2.0 per 8 s clip: Standard 48 cr at 720p, 96 at 1080p, 208 at 4K; Fast 28 cr at 720p; Mini 20 cr at 720p, 8 cr at 480p — [Higgsfield: Seedance 2.0 pricing 2026](https://higgsfield.ai/blog/seedance-2-0-pricing-2026). The 96 cr / 8 s 1080p figure matches the live quote (12 cr/s)
- Higgsfield free generations on this account (2026-12-07): "Higgsfield Isekai (cameo): 2 left — up to 30s"; free-trial unlimited "not spendable right now" — Higgsfield connector `models_explore`
- Official API list prices (InVideo compilation, "as of" Aug 2026): Veo 3.1 $0.40/s ($0.60/s 4K); Veo 3.1 Fast $0.10/s 720p, $0.12/s 1080p, $0.30/s 4K; Veo 3.1 Lite $0.05/s 720p, $0.08/s 1080p; Kling 3.0 Turbo ¥0.8/s (about $0.11) at 720p; Kling 2.5 Turbo 25 credits per 5 s clip; Seedance billed per million tokens, roughly ¥1 (about $0.14)/s at 1080p-class settings "a planning approximation only", Seedance Mini about $0.022/s; MiniMax H3 $0.13/s — [InVideo: AI video model pricing (Aug 2026)](https://invideo.io/blog/ai-video-model-pricing)

### Inferences
- Example: a 20 s Short as four 5 s Kling 3.0 pro shots with sound is about 50 Higgsfield credits (about $2.45 at $0.049/credit). One 20 s Seedance 2.5 1080p generation at 16 cr/s is about 320 cr (about $15.70). Seedance 2.5 Flash at 720p is about 100 cr for 20 s. These are my multiplications of the quoted per-second rates.
- The Kling quotes are much lower than Seedance's for similar output. That may reflect a Higgsfield promotion or how Higgsfield prices Kling. Confirm in the UI before planning a budget around it.
- On ElevenLabs, the only way to get exact numbers is the cost shown in the Flows UI before generating. Drafting at 480p/720p and short durations is the main way to save credits (duration drives cost on Seedance).

### Gaps
- ElevenLabs credits per second for each video model: **not found** (not published in docs or help, not exposed by the connector).
- Higgsfield credit cost for MiniMax H3, Wan 2.6, Gemini Omni: not quoted.
- Whether the Kling sound toggle changes the Higgsfield price was not tested.

## Q5. Image models for reference sheets: which keep one character identical across turnaround views and scenes?

### Takeaway
In the only multi-model identity benchmark found (IMG.LY, a vendor's pilot run), Seedream 5.0 Pro (4.86/5) and GPT Image 2.5 Sunburst (4.72) lead, with Nano Banana Pro/2.1 at 3.89 and FLUX models at 3.75. Flux Kontext was not tested and on ElevenLabs takes only one reference image. All four families are available in ElevenLabs.

### Cited Findings
- IMG.LY GenAI benchmark, identity consistency (3-scene series of one character, 3 seeds per model, scored against an identity checklist; "pilot-0" run; tied to 2026 report; IMG.LY sells an AI editor): Seedream 5.0 Pro 4.86 (1st); GPT Image 2.5 Sunburst 4.72 (3rd); GPT Image 2 4.44; GPT Image 2.5 Flare 4.17; Nano Banana Pro 3.89; Nano Banana 2.1 3.89; Nano Banana 2 3.75; Seedream 4.5 3.75; FLUX.2 [pro] and FLUX 3 Image 3.75; Flux Kontext not listed — [IMG.LY: consistency findings](https://img.ly/ai-benchmarks/findings/consistency/)
- ElevenLabs image models and reference limits: GPT Image 2.5 Sunburst/Flare up to 10 refs, up to 4K; Nano Banana 2.1 up to 14 refs, 4K; Nano Banana Pro one image ref listed, "up to 5 people", up to 4K; Seedream 5 Pro up to 10 refs, 1K/2K; Seedream 4.5 2K/4K; FLUX 3 Image up to 10 refs, 4K; FLUX.1 Kontext [Pro] needs a reference image — [ElevenLabs docs](https://elevenlabs.io/docs/creative-platform/playground/image-video)
- ElevenLabs connector guidance: gemini-3-pro-image (Nano Banana Pro) for "holding a character consistent across shots"; gpt-image-2 for rendered text and multi-panel layouts (up to 10 refs); bytedance-seedream-5.5 for multi-round edits that keep the rest of the image intact, up to 4K; flux-1-kontext "for a single reference image only — do not pick it to combine two or more"; flux-2-pro to combine up to 5 references — ElevenLabs connector `creative_get_model_schema` description, 2026-12-07
- ElevenLabs' Seedance guide recommends a "Seedream + Seedance pipeline": make reference images with Seedream, then use them as Seedance references — ElevenLabs connector model guide

### Inferences
- Suggested pipeline: make one master character portrait in the painterly style; then make the turnaround (front, 3/4, side, back) and scene stills with Seedream 5 Pro or GPT Image 2.5, feeding the master as a reference each time; use Seedream 5.5 or Nano Banana for small edits. Then pass the sheet plus a location plate to Seedance or Kling O3 as references.
- Ask for each turnaround view as a separate image rather than one multi-panel sheet if the video model treats a reference image as a single "look": a multi-panel sheet can leak panel borders into the video. This is an inference; it was not tested.

### Gaps
- No benchmark specific to 2D painterly turnarounds (as opposed to general identity) was found; IMG.LY is a single vendor's pilot.

## Q6. Workflow: start/end frames, coherent shot length, stitching

### Takeaway
Keep each generated shot to one continuous action, about 5 s and at most about 8–10 s, and assemble the 10–30 s Short from several shots. Use Kling multi-shot or Seedance 2.5 Extend when one generation must carry continuity. Start/end frames give exact control, but on Seedance they cannot be used in the same call as reference images.

### Cited Findings
- "Use one continuous action per clip. Multi-beat narratives drift"; for start/end frames, prompt the transition between the two states — ElevenLabs connector Seedance guide, 2026-12-07
- BytePlus: start with 5-second clips while experimenting — [Replicate Seedance 2.0](https://replicate.com/bytedance/seedance-2.0/llms.txt)
- Seedance 2.0: first frame supported; last frame only with a first frame; frame inputs cannot be combined with reference images — [Replicate](https://replicate.com/bytedance/seedance-2.0/llms.txt)
- Kling 3.0 Custom Multi-Shot sets the number of shots and each shot's duration inside one 3–15 s generation; Start & End Frames and Start Frame + Element Reference are supported — [Kling 3.0 guide](https://kling.ai/quickstart/klingai-video-3-model-user-guide)
- Extension options: Seedance 2.5 Video Extend (4–30 s, forward or backward on Higgsfield); Gemini Omni Flash 1.1 Extend up to 40 s combined — [ElevenLabs docs](https://elevenlabs.io/docs/creative-platform/playground/image-video); Higgsfield connector `models_explore` (`extension_mode` backward/forward)
- Higgsfield Seedance 2.5 has a `draft` option: "Generate a 480p draft that can be finalized within seven days" — Higgsfield connector `models_explore`
- Elser AI: no model replaces a character library or continuity sheet; approve visuals before lip-sync — [Elser AI](https://www.elser.ai/blog/kling-vs-seedance-vs-veo-for-anime-videos)

### Inferences
- Shot recipe for a 20–30 s Short: 4–6 shots of 4–6 s each. For continuity, take the last frame of shot N as the start frame of shot N+1 (frame mode), and use omni-reference mode for shots that introduce the character in a new place. Stitch in an editor (CapCut or Resolve), add the voice track, music and English/Arabic captions there, and upscale at the end (Higgsfield lists Topaz and ByteDance upscalers to 4K) instead of paying for 4K generations.
- Use Seedance 2.5's 480p draft or Flash at 720p to approve motion first, then finalise only the shots you keep. Under credit-based pricing this saves the most.

### Gaps
- No independent measurement of the shot length at which identity or style starts to break for each model; the "about 5 s" advice comes from vendor guidance.
