# SUBMISSION CHECKLIST — Best AI Video Formula for Animation

- Slug: `u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804`
- Title: Best AI Video Formula for Animation — Lock Character, Sound & Quality
- Prize: $2 USDC, 3 places (1st $0.91, 2nd $0.64, 3rd $0.45)
- Entry fee: none (verified: entry_fee null in requirements)
- Opened: 2026-12-06T16:26:15Z (verified open before building — 7 Dec 06:01 WITA)
- Entries close: 8 Dec 2026 00:30 WITA (2026-12-07T16:30:00Z)
- Result due: final phase ends 7 Dec 2026 20:30 UTC
- Char limit (kit gate, competition.yaml): 1–1000 characters, a short written formula for AI animation video
- Entry (758 / 1000 chars, verified by running the program): the 8-line formula in main.py (character sheet + prompt template + tools + sound + quality + workflow + check).
- Repo name to create on GitHub: `best-ai-video-formula-for-animation`
- Owner: ahmadsantuy, referral: wsp2r65s

## Judge brief criteria (competition.yaml, most important first)
1. A full formula for AI animation video, with a prompt template, a workflow, a tool chain, settings and per-scene prompts.
2. It locks the character: a character sheet, a fixed seed and a reference image carried into every scene, so the same figure appears each time.
3. It locks the sound: one voice per character, a named sound design approach and a music plan, so dialogue, SFX and score stay consistent across scenes.
4. It locks quality: stated resolution, one style and motion settings, with scene prompts that keep motion smooth and the look unbroken.
5. Clear and repeatable: specific tools, settings and step order a different creator could rerun, with the formula applied scene by scene so the result can be checked. The comparison rests on the written formula alone. Length for its own sake does not count.

## Board lesson (learned 6 Dec 23:42 WITA from the Out of Office, Last Slice and Green Checks leaderboards)
The entries that beat ours share three traits: (1) ONE concrete, specific detail does all the work; (2) the point is delivered BY the detail itself, never an abstract label; (3) tight scenes anchored by a number or time. Applied here: the formula names concrete locks — seed 42, 1080p/24fps, motion 5/10, 120 BPM — instead of promising "consistent quality". Tournament lens: prefer the formula whose locks are named settings a creator can type in, not adjectives.

## Tournament — 8 candidate formulas, pairwise against the brief + board lesson
Winner: #2 — Midjourney v6 keyframes + Kling 1.6 motion + ElevenLabs one voice per character + CapCut assembly; character sheet (front/side/3-4 + palette hex), seed 42, prompt template with slots, sound lock (same voice ID + same SFX library + one music track at 120 BPM), quality lock (1080p, 24fps, same style token, motion 5/10, locked camera), workflow in order, and a check step (same face in 3 frames, same voice in 2 clips).
- Beats #1 (Runway Gen-4 + ElevenLabs + Midjourney): close, but names fewer sound details — no SFX library, no music tempo — and no check step, so it is less rerunnable (criteria 3 and 5).
- Beats #6 (Veo 3 + Imagen + Gemini voices, native audio): strong on sound, but weaker on the character sheet — no front/side/3-4 reference set, no palette hex — so the character lock is a promise, not a setting (criterion 2).
- Beats #8 (AnimateDiff local + SDXL + Bark TTS, fully open-source): the most open chain, but local AnimateDiff is the hardest to rerun for another creator (criterion 5).
- Beats #3 (Pika + Leonardo + Murf AI): misses the per-scene prompt template and the motion setting.
- Beats #4 (Luma Dream Machine + Flux + PlayHT): reference-frame chaining is good, but no fixed seed and no music plan.
- Beats #5 (Hailuo/MiniMax + Stable Diffusion + Coqui TTS): keyframe interpolation is named, but no character sheet and no check step.
- Beats #7 (Sora + DALL-E + Descript Overdub): storyboard-first is good, but Sora access is limited and the formula names no seed or resolution.

Top 3:
1. #2 (winner) — see above; the most complete and rerunnable formula.
2. #1 (Runway Gen-4 chain) — strong on motion, weaker on sound details and no check step.
3. #6 (Veo 3 chain) — native audio is a real advantage, but the character lock is a promise, not settings.
