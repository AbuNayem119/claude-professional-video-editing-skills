---
name: asmr-video
description: Create ASMR videos: binaural and close-mic technique, quiet-room recording, trigger design and pacing, gentle editing, and loudness for headphone listening. Use when the user says ASMR, tingles, whisper video, tapping/scratching sounds, or sleep sounds. Not for normal voiceover/podcasts (use podcast-and-interview) or music production.
---

# ASMR Video

## Overview

ASMR is an audio-first format: intimate, detailed, quiet sounds recorded close to sensitive microphones, with calm visuals that never fight the sound. Viewers listen on headphones, often to sleep — so noise floor, gain staging, trigger pacing, and freedom from sudden loud peaks matter more than camera quality.

## When to use / not use

- **Use:** whisper/soft-spoken, tapping, scratching, brushing, crinkling, eating (mukbang-ASMR), roleplay (haircut, spa, doctor), ambient/sleep sound videos, product-sound showcases.
- **Not use:** normal-volume tutorials/podcasts (podcast-and-interview, tutorial-and-online-course), loud entertainment edits, or content whose appeal is visual spectacle.

## Inputs to ask for

1. Trigger types planned and audience (sleep, study, tingles, no-talking vs whisper).
2. Microphone available: binaural dummy head, stereo pair (e.g., XY/ORTF), single condenser, phone? Interface/headphone monitoring?
3. Recording space: room noise sources (AC, fridge, traffic), soft furnishings, time of day quietest.
4. Camera/framing: face visible, hands-only, roleplay props/wardrobe.
5. Length target (10–30 min typical; sleep loops 1–8 h) and platform.

## Workflow (start to finish)

1. **Goal:** define the feeling and use case — sleep (slow, predictable, no surprises), tingles (varied triggers, binaural movement), or focus background.
2. **Script/plan:** trigger sequence with timings (e.g., 0:00 intro whisper, 1:00 tapping, 4:00 brushing…); script whispers loosely — natural, slow, close. Plan trigger order from gentle to intense and back down for sleep videos.
3. **Shooting guide:** quiet room — soft furnishings, curtains, rug; turn off AC/fridge/fans, close windows, record at quietest hour. Mic 10–30 cm from sound source; binaural mics at ear spacing for left/right movement; gain set so peaks hit −12 to −6 dBFS, noise floor as low as possible (aim room tone below −55 dBFS). Monitor on closed headphones while recording. Camera: soft light, locked tripod, slow/no movement, 25/30 fps; hands/props in focus.
4. **Footage organization:** `01_raw_audio` (WAV 48 kHz/24-bit), `02_video`, `03_project`, `04_export`; log best trigger takes with timestamps while recording.
5. **Rough cut:** assemble trigger blocks in planned order; remove mistakes, coughs, bumps, long dead gaps (but keep natural breathing/space).
6. **Fine cut/pacing:** crossfade audio 0.5–2 s between triggers; no hard cuts mid-trigger; keep dynamics gentle (see Pacing).
7. **B-roll:** close-ups of hands/props/textures synced to their sounds; visual and audio trigger must match exactly.
8. **Color:** soft, warm, low contrast; avoid flickering lights and harsh highlights that feel "loud" visually.
9. **Audio:** the main craft — cleanup, EQ, dynamics, loudness (see Audio).
10. **Captions/text:** optional soft captions for whisper content; many viewers prefer none — offer SRT upload rather than burn-in.
11. **Thumbnail/title:** calm close-up, trigger named in title (see Thumbnail).
12. **Export:** high audio bitrate priority (see Export).
13. **Upload/delivery checklist:** headphone QC start-to-finish at sleep volume, chapters per trigger, "headphones recommended" note, no mid-roll ad placement that blasts sleepers where controllable.

## Pacing and cut rules

- Slower than feels natural: each trigger block 1–4 minutes; transitions gradual, announced by a whisper or visual change.
- Repetition is the point: repeat a tapping pattern 4–8 times with small variations before moving on.
- No sudden peaks: keep short-term loudness variation within ~6 LU inside a block; a dropped prop at +15 dB wakes sleepers and loses subscribers.
- Whisper pace ~80–100 wpm with pauses; mouth sounds are triggers for some, irritants for others — know your audience, note "mouth sounds" in description if present.
- Sleep videos: energy only decreases; end with the gentlest trigger, fade out over 10–30 s, no outro speech.
- Visual cuts: slow dissolves or cuts on trigger change; never jump-cut mid-sound.

## Color

- Warm white balance (3200–4300 K feel), lifted shadows, soft contrast — a "quiet" image.
- Practical lamps/candles in frame add coziness; expose for skin, let background fall off.
- Avoid saturated reds/blues and flickering LEDs; check for banding at low light, add slight grain if needed.
- Consistent look across a series builds a recognizable sleep ritual.

## Audio, music and SFX

- Gain staging: sensitive condenser/binaural mics, interface gain up, source close — closeness beats gain (better signal-to-noise). Record 24-bit WAV; peaks −12 to −6 dBFS, never clipping.
- Noise floor: measure room tone; if hiss/traffic is audible at sleep volume, fix the room/time, not with heavy denoise (which eats trigger detail). Gentle spectral denoise only, compare A/B.
- EQ: high-pass 60–80 Hz to remove rumble; tame harsh sibilance/crinkle peaks with de-esser or dynamic EQ; preserve high-frequency detail — that is the trigger.
- Dynamics: very light compression (2:1, slow attack) or none; limiter ceiling −1 dBTP only for safety peaks. Over-compression raises noise floor between triggers.
- Loudness: ASMR sits quieter than normal content — target −16 to −20 LUFS integrated so whispers stay intimate and platform normalization does not pump hiss; verify no section exceeds −14 LUFS short-term by much. (YouTube normalizes to −14; uploading quieter keeps relative dynamics.)
- Music: usually none, or barely audible ambient pad −35 dB under triggers for sleep; licensed only.
- Binaural movement: move sound source slowly around mic head (10–20 s per pass); fast panning feels dizzy, not tingly.
- Helper: `../../../shared/scripts/loudness_normalize.py` with a quieter target; basics: `../../../shared/references/audio-and-color-basics.md`.

## Captions and text

- Upload SRT for whisper/roleplay so deaf/hard-of-hearing and language learners can follow; burned-in text distracts sleep viewers.
- Chapters labeled by trigger with timestamps — viewers replay favorite triggers.
- On-screen text minimal: small, soft, slow fades; no pop-in graphics or SFX stingers.

## Thumbnail and title

- Close-up of hands/prop/face, soft light, calm expression; extract frame with `../../../shared/scripts/thumbnail_extract.py`.
- Title names triggers + use: "ASMR Tapping & Brushing for Sleep (No Talking)"; include "no talking/whisper" — it is a search filter for this audience.
- Avoid shocked faces/bright red text; the thumbnail should feel quiet at small size.

## Export presets

| Deliverable | Spec |
|---|---|
| YouTube | 1920×1080 (or 4K), H.264 CRF 16–18, AAC 320k (audio priority), −16 to −20 LUFS |
| Sleep loop | Seamless loop export, crossfade head/tail 2–5 s, check loop point |
| Shorts/Reels teaser | 1080×1920, best 30–45 s trigger, captions burned, CRF 18 |
| Audio-only | WAV master + MP3 320k for podcast/sleep apps |

Details: `../../../shared/references/export-presets.md`. Never deliver 128k audio — crinkle/whisper detail turns to artifacts.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** Essential Sound for gentle denoise/de-ess; audio crossfades (Constant Power) between blocks; loudness radar check.
- **DaVinci Resolve:** Fairlight for EQ/dynamics/limiter, clip gain per trigger block; free version fully sufficient.
- **CapCut:** usable for visuals/shorts; audio processing is coarse — mix in Resolve/Audacity, finish picture in CapCut if needed.
- Edit audio on headphones at low volume, then QC once on phone speaker to catch rumble/harshness.

## FFmpeg workflow

```bash
# Measure loudness and true peak before deciding processing
ffmpeg -i asmr_raw.wav -af loudnorm=print_format=json -f null -

# Gentle cleanup: rumble removal + light denoise + quiet loudness target
ffmpeg -i asmr_raw.wav -af "highpass=f=70,afftdn=nf=-30,loudnorm=I=-18:TP=-1.5:LRA=7" asmr_clean.wav

# Safety limiter only (catch accidental peaks, keep dynamics)
ffmpeg -i asmr_clean.wav -af "alimiter=limit=0.89" asmr_final.wav

# Combine with video, high audio bitrate
ffmpeg -i video.mp4 -i asmr_final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -shortest asmr_upload.mp4

# Seamless loop: crossfade last 3 s into first 3 s (audio)
ffmpeg -i asmr_final.wav -filter_complex \
"[0]asplit[a][b];[b]atrim=start=0:end=3,afade=t=in:d=3[head];[a]atrim=start=3,afade=t=out:st=357:d=3[tail];[tail][head]acrossfade=d=3" \
loop.wav
```

Recipes: `../../../shared/references/ffmpeg-recipes.md`. Adjust loop timings to actual duration.

## Beginner / Creator / Professional

- **Beginner:** phone/condenser close to source, quiet room at night, one trigger type, gentle levels, headphone QC.
- **Creator:** binaural/stereo mic, trigger chapters, series look, sleep + tingle variants, SRT uploads.
- **Professional:** treated room, dummy-head binaural, 24-bit chain, per-trigger dynamics control, multi-platform audio versions, consistent release ritual.

## Checklist

- [ ] Room quiet; AC/fridge/fans off; room tone recorded and low
- [ ] Mic 10–30 cm from source; peaks −12 to −6 dBFS; headphones monitored
- [ ] Trigger blocks paced slowly; no sudden peaks
- [ ] Audio cleanup gentle; detail preserved; −16 to −20 LUFS
- [ ] Visuals soft/calm; cuts never mid-trigger
- [ ] Chapters per trigger; SRT uploaded; title says no-talking/whisper
- [ ] Full headphone QC at sleep volume done
- [ ] AAC 320k export; loop point checked if looping

## Common mistakes

- Recording far from mic and boosting gain — hiss becomes the loudest trigger.
- Loud intro/outro or ad-style energy in a sleep video.
- Heavy noise reduction that smears crinkles and whispers into water.
- Normalizing to −14 LUFS like a vlog; dynamics and intimacy destroyed.
- Sudden peaks (dropped objects, coughs, notification sounds) left in.
- Fast cuts and bright graphics fighting the calm audio.
- Eating/mouth sounds without noting them for viewers who dislike them.

## Example prompts

- "Use asmr-video: plan a 20-minute no-talking tapping/brushing video — mic placement, gain, trigger order, loudness."
- "My ASMR recordings hiss. Diagnose room/gain/mic causes and give a gentle FFmpeg cleanup chain."
- "Design a sleep ASMR roleplay: pacing, whisper script outline, chapters, thumbnail/title."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
