---
name: ai-video-editing
description: Edit with AI tools responsibly — AI voiceover, auto-captions, background removal, AI B-roll, text-based editing, disclosure, and consent. Use when the user asks "use AI voice/captions", "remove background with AI", "generate B-roll", "clone my voice", or "do I label AI content". Not for music rights (use copyright-and-music-licensing) or caption styling rules (use captions-and-subtitles).
---

# AI Video Editing

## Overview

AI tools now handle transcription, captions, voiceover, background removal, reframing, upscaling, and generated B-roll in minutes. The editor's job shifts from doing to directing and verifying: AI output is a draft, never a deliverable unchecked. This skill covers practical AI workflows, quality QC, and the non-negotiables — disclosure/labeling of AI content and consent for voice/face cloning — so speed doesn't cost trust or accounts.

## When to use / not use

- **Use:** auto-captions/transcription, text-based editing, AI voiceover for faceless/narration content, background removal/replacement, AI B-roll and images, auto-reframe, noise/echo removal, upscaling, translation/dubbing.
- **Use:** deciding where AI helps vs hurts a specific video.
- **Not:** legal rights for music/stock (copyright-and-music-licensing), caption timing/style rules (captions-and-subtitles), deepfake impersonation of others — refuse that; consent rules below.
- **Not:** fully automated spam content; platforms penalize mass-produced low-value AI uploads.

## Inputs to ask for

1. Task: captions, voice, B-roll, background, reframe, cleanup? Source footage/script available?
2. Platform and its AI disclosure rules (YouTube, TikTok, Meta all require labeling realistic AI content).
3. Whose voice/face: own, licensed, or someone else's? Written consent available?
4. Budget/tools available: editor built-ins (Premiere, Resolve, CapCut), Whisper, ElevenLabs-class TTS, image/video generators.
5. Quality bar: social short vs client/commercial delivery.

## Workflow (start to finish)

1. **Goal + AI plan.** List tasks AI will do and tasks staying human (story, final QC, claims). AI accelerates steps; it doesn't own the video.
2. **Script/plan.** Write/edit script yourself or with AI assistance; fact-check every claim — AI hallucinates statistics, quotes, and product specs confidently.
3. **Shooting guide.** Even AI-heavy videos benefit from real A-roll; shoot clean audio/video so AI cleanup has good input. Green screen still beats AI background removal for hair/fine detail.
4. **Footage organization.** Label AI assets (`ai_broll_`, `tts_`) separately from real footage; keep prompts, seeds, tool names, and licenses in a log.
5. **Rough cut via text.** Transcribe (Whisper/editor), edit the transcript to cut video (Premiere Text-Based Editing, Descript-style tools), then refine on timeline.
6. **Fine cut/pacing.** AI silence/filler removal as first pass, then human pass: restore intentional pauses, check every cut for clipped words.
7. **AI B-roll/images.** Generate to illustrate specific lines; match aspect (16:9/9:16), grade to match footage, avoid readable fake text, hands, and logos in generations. Prefer real/stock footage for factual claims.
8. **Background removal.** AI matting for talking heads; check edges frame-by-frame (hair, glasses, fast hands); add slight blur/shadow to ground subject; solid brand background or subtle scene, not distracting stock loops.
9. **Color.** AI color match/auto-grade as starting point; verify skin tones with scopes (color-grading). AI-upscaled footage: check for waxy skin and invented detail.
10. **Audio: AI voice.** Own cloned voice or licensed TTS voice; direct with punctuation/pauses; render in sections; fix mispronunciations with phonetic spelling. Mix to −14 LUFS like any dialogue.
11. **Captions/text.** Auto-captions + human correction of names/numbers (captions-and-subtitles). AI translation: native-speaker review before publishing.
12. **Thumbnail/title.** AI-generated thumbnails must not fake results or impersonate people; disclose per platform rules where required.
13. **Disclosure + consent check.** Label realistic AI content in platform tools; confirm consent documents for any cloned voice/face; log licenses for AI assets.
14. **Export + upload checklist.** Final human watch-through at full speed; check disclosure toggles set; description credits AI tools where appropriate.

## Pacing and cut rules

- AI filler/silence removal over-cuts: breathless, robotic pacing. Restore 0.2–0.4 s breaths at phrase ends.
- TTS pacing: vary sentence length, add commas/ellipses for pauses; monotone 3-minute AI narration loses viewers — insert B-roll, music shifts, pattern interrupts every 20–40 s.
- Generated B-roll clips: 2–5 s each; longer exposes morphing artifacts.
- Text-based editing cuts mid-word sometimes; audition every edit point with headphones.

- Keep a human-only pass at the end: watch without pausing, as a viewer, and note anything uncanny or unclear.
- Version AI assets like footage; regenerating one B-roll shot shouldn't silently change continuity elsewhere.

## Color

- AI-generated footage often oversaturated with teal/orange bias; desaturate 10–20% and match to real footage.
- Background replacement: match subject lighting direction/color to new background or it looks pasted.
- AI relight/upscale: check skin texture and teeth/eyes at 100% zoom before delivery.
- Keep Rec.709 delivery; AI tools sometimes export untagged/wrong-gamma files — verify and retag.

## Audio, music and SFX

- AI voice QC: mispronounced names, wrong emphasis, unnatural pauses, metallic artifacts on sibilants. Re-render bad lines, don't ship them.
- AI noise/echo removal (Voice Isolation, Adobe Enhance class): compare A/B; pushed too far voices go underwater/robotic. Blend processed + original if needed.
- AI music generators: check commercial rights and platform Content ID risk; keep license receipts (copyright-and-music-licensing).
- AI dubbing/lip-sync: disclose; check lip-sync drift and translated meaning, not just fluency.

## Captions and text

- Auto-captions are drafts: correct names, numbers, technical terms every time.
- AI-generated on-screen text in images/video is usually garbled — generate clean visuals, add real text in the editor.
- Translated captions/dubs: meaning check by a fluent speaker for public/client work.
- Caption style/safe-zone rules still apply: captions-and-subtitles.

## Thumbnail and title

- AI thumbnails: allowed on most platforms with disclosure if realistic; never fake a result, event, or person's endorsement.
- Faces: your own face with AI enhancement is fine; another person's likeness without consent is not.
- Test AI vs real thumbnail honestly; uncanny faces can tank CTR and trust.

## Export presets

| Deliverable | Settings |
|---|---|
| Standard online | 1920×1080 or 1080×1920 H.264, −14 LUFS, Rec.709 tags |
| AI-upscaled | Export at target res, higher bitrate (16–25 Mbps 1080p) to preserve detail |
| AI voice master | WAV 48 kHz/24-bit kept with project |
| Disclosure | Platform AI-label toggle set at upload; note in description |

Keep project + prompts + consent/license log archived together. See [export presets](../../../shared/references/export-presets.md).

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** Text-Based Editing, auto-captions, Enhance Speech, Auto Reframe, generative extend (where available); check Firefly/commercial terms for client work.
- **DaVinci Resolve:** Studio AI — Voice Isolation, Magic Mask (background/subject), auto-subtitles, Super Scale upscaling; free version lacks most AI tools.
- **CapCut:** auto-captions, background removal, AI voice, auto-reframe — fastest short-form AI toolkit; verify commercial-use terms and watermark settings.
- External: Whisper (free local transcription), TTS services, image/video generators — check each tool's commercial license before client use.

## FFmpeg workflow

Local AI-adjacent processing: transcription, silence removal, reframing, cleanup:

```bash
# Transcribe to SRT with Whisper (local AI captions)
whisper "video.mp4" --model medium --output_format srt --language en

# Remove silences >0.6 s automatically (review the result!)
ffmpeg -i "talking.mp4" -vf "select='gt(scene,0)',setpts=N/FRAME_RATE/TB" -af "silenceremove=start_periods=1:start_threshold=-35dB:start_duration=0.6:stop_periods=-1:stop_threshold=-35dB:stop_duration=0.6" "tight.mp4"

# Denoise dialogue with FFT filter (gentle)
ffmpeg -i "noisy.mp4" -af "afftdn=nf=-22" -c:v copy "denoised.mp4"

# Vertical reframe with subject-safe center crop (AI reframe alternative)
ffmpeg -i "wide.mp4" -vf "crop=ih*9/16:ih,scale=1080:1920" -c:a copy "vertical.mp4"

# Loudness-normalize AI voiceover to -14 LUFS
ffmpeg -i "tts_voice.wav" -af "loudnorm=I=-14:TP=-1:LRA=11" "tts_voice_norm.wav"
```

Helpers: [silence_cut.py](../../../shared/scripts/silence_cut.py), [vertical_reframe.py](../../../shared/scripts/vertical_reframe.py), [loudness_normalize.py](../../../shared/scripts/loudness_normalize.py). Recipes: [ffmpeg recipes](../../../shared/references/ffmpeg-recipes.md).

## Beginner / Creator / Professional

- **Beginner:** CapCut auto-captions + background removal, library AI voices, disclose AI content, human proofread everything.
- **Creator:** text-based editing workflow, own-voice clone for fixes/dubs, AI B-roll for abstract points, prompt/license log.
- **Professional:** consent documentation, client disclosure clauses, AI asset licensing audit, human QC sign-off, no undisclosed synthetic media in ads/news.

## Checklist

- [ ] Every AI output human-reviewed (facts, names, pronunciation, artifacts)
- [ ] Realistic AI content labeled in platform disclosure tools
- [ ] Written consent on file for any cloned voice/face; own or licensed voices only
- [ ] AI asset licenses/prompts logged; commercial terms checked
- [ ] Background-removal edges, generated hands/text, lip-sync QC'd at 100%
- [ ] Pacing breathes; no over-cut robotic dialogue
- [ ] Loudness −14 LUFS, Rec.709 tags, captions corrected

## Common mistakes

- Shipping raw auto-captions/TTS with wrong names and claims.
- Undisclosed realistic AI content — platform penalties, demonetization, trust loss.
- Cloning a voice/face without consent, including "just for a joke" public posts.
- AI B-roll presenting fake events/products as real.
- Over-processed audio (enhance + denoise + compress) sounding robotic.
- Assuming AI tool output is automatically licensed for commercial use.

## Example prompts

- "Edit my talking-head video with text-based editing and auto-captions, then QC the cuts."
- "I want an AI voice for faceless videos — options, quality tips, and disclosure rules?"
- "Remove my background and replace it with a clean studio look; check the edges."
- "Generate B-roll ideas/prompts for these script lines and tell me what to avoid."
- "Can I clone my own voice for corrections and Spanish dubbing? What consent/labeling do I need?"

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
