---
name: reel
description: >-
  One command for making reels and short video: Instagram Reels, TikToks, Shorts, launch videos,
  promos, explainers, animated charts, title sequences, logo stings, looping covers, GIFs and Lottie
  animation. Covers hook and script, storyboard, build in EffectCraft or in code, motion craft,
  sound, review, caption and export that uploads cleanly. Use whenever the user wants a reel, video,
  animation or motion graphic planned, scripted, built, critiqued or exported.
---

# Reel and short video

{{common}}

## 1. Brief, once

Ask in one round, only what you cannot infer: what it is for and where it goes, who watches, length and shape (default 9:16, 15 to 45 seconds), source material (footage, screens, logo, numbers), voice-over or text only, brand (`brand.md` if the project has one; `brand-intake` to make it).

## 2. Script and storyboard

| Need | Part |
|---|---|
| Creator reel: hooks, spoken script, on-screen text, timed beats | `ig-reel` |
| The idea feels thin or generic | `content-message-audit` first |
| Rough idea into a build brief | `motion-brief-writer` |
| One short looping graphic as a full prompt | `motion-prompt-writer` |
| "Make it move like this reference" | `reference-to-motion` (borrow the moves, never the brand or footage) |
| Numbered storyboard from one line | `effectcraft-storyboard-motion-graphics` |

Anything more than a small single-scene piece gets a short storyboard (scene, seconds, words on screen, motion, sound) and the user's approval before building.

## 3. Choose the engine

1. **EffectCraft, by default.** `effectcraft-controls` for what the app and its tools can do, `effectcraft-after-effects-pro` for craft, `effectcraft-motion-films` to direct a whole short, `effectcraft-explainer-studio` for a researched, narrated explainer. If EffectCraft is not reachable, say so and ask; do not quietly switch engines.
2. **Code** (HTML with a `window.seek(seconds)` timeline, rendered with HyperFrames) when the user asks for code or the piece is naturally code.
3. **Remotion** only if the project already uses it and the licence fits (free for individuals and organisations of up to three people). `remotion-taste`.

The format parts below describe building in code. When the engine is EffectCraft, take their story, scene plan, timing and look, and build those in EffectCraft.

| Format | Part |
|---|---|
| Product launch, 30 to 45s | `launch-video`; from an existing website, `brag` |
| Vox-style documentary explainer | `vox-explainer` |
| Looping animated chart | `animated-chart` (every number sourced) |
| Follower or revenue milestone | `milestone-reveal` |
| Looping newsletter or blog cover | `loop-cover` |
| Newsletter promo clip | `newsletter-promo` |
| 3D title sequence | `title-sequence-3d` |
| Apple-style Mac launch film | `apple-launch-film` |
| One of 16 premium effects | `motion-effects` |
| Cinematic browser motion, opener, kinetic type (guide in Indonesian) | `bang-motion` |
| Slack GIF | `slack-gif-creator` |
| Which way to make video at all (footage, avatar, generated, templated) | `video-approach` (ignore paid routes unless asked) |

## 4. Motion craft

`motion-direction` for timing, easing and composition; `lottie-motion-design` for patterns and anything Lottie; `editorial-texture-backgrounds` for paper-textured scenes; `text-fx-cookbook` for named text effects.

Settled where the parts differ:

- **One motion language per video.** Stepped, on-twos paper motion (Vox) and smooth springs do not mix.
- Enter with ease-out, leave with ease-in at about half the time. Nothing moves linearly except conveyors and loops.
- No typewriter headlines unless that effect was asked for.
- At 9:16 (1080x1920) keep text and logos between y 360 and y 1420 and clear of the right 230px.
- Hook in the first 1 to 2 seconds. The first frame is never black or empty. About six words on a card.
- Hold a card at least 1 second, plus 0.25s for each word beyond three. Subtitles at least 1.8s. Call to action at least 3s.
- It must read with the sound off and also have designed sound (loops and GIFs excepted).
- Facts, numbers and quotes are sourced. Nothing invented.

## 5. Sound

`real-sound` for soundtracks from real licensed recordings; `earshot` to judge, trim or compare audio you cannot hear. Narration with a free local voice; clone a voice only with that person's permission. Mix to about -14 LUFS integrated, true peak no higher than -1 dBTP.

## 6. Review before showing it

1. Render frames from every scene (start, middle, end) and look at them.
2. `watch` on the export: pacing, cuts, the first ten seconds.
3. `motion-design-critique` when something looks off.
4. Check section 4 rules line by line against the render, not against the plan.

## 7. Export and post

`reel-export` for the file: H.264, yuv420p, bt709, limited range, faststart, AAC audio (silent track if there is no sound). Caption with `ig-caption` (at most five hashtags, usually three or none). Run `ig-human` over the caption and script. Posting needs the user's yes; planning the week and captions for other formats belong to `/social`.

## Not included (install only if the user asks)

Footage editing and shorts from long video: kajisho5/ffmpeg-skill, kurbaitaev/ghost-editor (talking head), AgriciDaniel/claude-shorts, zhouxiaoka/autoclip. More no-footage styles: artemnovitckii/claude-animation-skills, cth9191/animate, iart-ai/motion-skills. Voice cloning: GPT-SoVITS. Remotion's own skills and Remy's content principles: see their sources.
