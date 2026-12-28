---
name: drone-video
description: Plan, shoot, and edit drone and aerial videos: safety and legal checks, ND filters, movement design, reveal/orbit/tracking shots, speed ramps, and stabilization. Use when the user says drone video, aerial footage, FPV, orbit shot, or drone reveal. Not for ground travel vlogs (use travel-video), real-estate listings alone (use real-estate-video), or timelapses (use timelapse-and-hyperlapse).
---

# Drone Video

## Overview

Drone footage earns its place by revealing scale, geography, and movement a ground camera cannot. One well-designed 6-second move beats 60 seconds of hovering. This skill covers legal/safety planning, shot design, and an edit that mixes aerials with ground footage so viewers never get motion-sick or bored.

## When to use / not use

- **Use:** aerial establishing shots, property/land tours, travel reveals, FPV fly-throughs, event overviews, inspection/progress footage.
- **Not use:** the video is mainly a person talking/traveling on the ground (travel-video/youtube-vlog), a listing walkthrough (real-estate-video), or a fixed-interval sky/city sequence (timelapse-and-hyperlapse).

## Inputs to ask for

1. Location, date/time, purpose (social, client, property, travel), target length and platform.
2. Drone model, camera settings available (D-Log/HLG, 10-bit?), ND filters owned, batteries/flight time.
3. Permission status: landowner consent, local registration/license, insurance if commercial.
4. Existing footage: resolution, fps, codec; ground footage to intercut; music license.
5. Must-show subjects and any areas/people that must not be filmed.

## Workflow (start to finish)

1. **Goal:** one sentence — what should the viewer feel/know (scale, beauty, layout, speed)? Pick 3–5 hero moves, not 20 random flights.
2. **Script/plan:** storyboard each move: start frame, end frame, direction, duration 5–10 s. Plan a ground shot before/after each aerial.
3. **Safety/legal check (before every flight):** check current local rules — registration/licensing, max altitude (often 120 m / 400 ft AGL), no-fly zones (airports, military, prisons, emergency scenes), visual line of sight, night rules, and distance from people/roads. Rules differ by country and change; verify in the official app/authority source that day, never from memory. Get landowner permission; respect privacy — do not hover over private property or film identifiable people without consent where required. Check wind (stay under the drone's rated limit, commonly <10 m/s), rain, battery health, propellers, GPS lock, return-to-home altitude above obstacles.
4. **Shooting guide:** shoot 4K/25 or 30 fps (50/60 only if slow motion planned), shutter ≈ 2× fps (1/50 at 25 fps) using ND filters (ND8–ND64 in bright sun) to keep motion blur natural. Lowest ISO (100), manual white balance, D-Log/HLG if grading, else normal profile. Expose for highlights; zebras on.
5. **Movement design:** one axis at a time for beginners — reveal (rise + tilt down), push-in, pull-back, orbit (keep subject centered, radius constant), lateral tracking, top-down, FPV dive (advanced, legal spotter). Start/stop moves slowly; record 3 s extra at both ends for edit handles. Fly each hero move twice.
6. **Footage organization:** folders `01_raw/drone`, `01_raw/ground`, `02_selects`, `03_project`, `04_export`; rename `YYYYMMDD_location_move_take01.mp4`; back up cards before formatting (two copies).
7. **Rough cut:** lay ground story first, drop aerials where they add information; trim to the smooth middle of each move — cut acceleration/deceleration wobbles.
8. **Fine cut/pacing:** speed-ramp long moves (100% → 200–400% mid-move → 100%), cut on movement direction, match screen direction between shots.
9. **B-roll:** ground details, maps, close-ups of subject; aerials are punctuation, not the whole sentence (exception: pure aerial showcase ≤60 s).
10. **Color:** convert D-Log with correct LUT, match ground camera, protect sky highlights (see Color).
11. **Audio:** drone props are unusable — mute them; music + natural ground ambience (see Audio).
12. **Captions/text:** location labels, altitude/distance callouts only if meaningful.
13. **Thumbnail/title:** best top-down or reveal frame (see Thumbnail).
14. **Export:** platform presets below; check banding in sky gradients.
15. **Upload/delivery checklist:** confirm no restricted locations/people are identifiable against permission; credit pilot/location if required; archive project + raw selects.

## Pacing and cut rules

- Hero aerials: 4–8 s each in a mixed edit; 2–4 s in fast social cuts. Longer only if the move keeps revealing new information.
- Never open with a static hover; open mid-move or with the reveal payoff in the first 3 s.
- Cut out gimbal jerks, yaw corrections, and horizon tilts — trim or stabilize, never leave them.
- Alternate scale: wide aerial → ground close-up → medium aerial. Three wides in a row flattens impact.
- Speed ramps need a clear reason (travel distance); ramping every shot looks like a template.
- End on a pull-back or top-down that resolves the geography, ≤5 s, then outro/CTA.

## Color

- D-Log/HLG: apply manufacturer conversion LUT first, then exposure/WB, then creative grade. Grading log directly without conversion gives washed skin/sky.
- Sky banding is the #1 drone defect: export 10-bit master if source is 10-bit, add slight grain/dither, avoid aggressive saturation in blues.
- Match drone and ground cameras on a neutral reference (road, roof, skin) before adding a look.
- Polarizing ND (ND/PL) deepens sky/water but can unevenly darken wide skies — check corners.
- Golden hour (30–45 min after sunrise/before sunset) gives long shadows and depth; midday top-down works for patterns/coastlines.

## Audio, music and SFX

- Delete prop audio entirely; never leave it under music "for realism" — it reads as a lawnmower.
- Build a bed: licensed music (epic/cinematic for reveals, lo-fi/ambient for slow orbits) + ground ambience recorded on site (wind, water, birds) at −30 to −40 dB under music.
- Whoosh SFX on fast passes/dives, timed to closest approach; keep −12 dB below music peaks.
- Voiceover: record indoors, −14 LUFS integrated for YouTube; duck music 6–10 dB under VO.
- See `../../../shared/references/audio-and-color-basics.md` and helper `../../../shared/scripts/loudness_normalize.py`.

## Captions and text

- Burned-in location labels: lower-third, ≤4 words, hold ≥2.5 s, fade 6 frames.
- For property/inspection: label boundaries, compass direction, measurements — verify figures, never estimate on screen.
- Upload SRT for any VO; auto-captions corrected for place names.
- Avoid text over the moving center of frame; keep in lower/upper thirds, safe from platform UI.

## Thumbnail and title

- Pick a top-down pattern, coastline curve, or subject-centered orbit frame; extract candidates with `../../../shared/scripts/thumbnail_extract.py`.
- One subject, high contrast, readable at 10% size; add ≤3 words only if the image lacks a story.
- Title promises the reveal: place + superlative/scale ("Above the Clouds: [Place] by Drone"), matched by the first 15 s.

## Export presets

| Deliverable | Spec |
|---|---|
| YouTube 4K master | 3840×2160, 25/30 fps, H.264/H.265 CRF 16–18, AAC 320k, −14 LUFS |
| YouTube HD | 1920×1080, CRF 18 (upload 1440p/4K anyway for better codec) |
| Reels/Shorts/TikTok | 1080×1920, reframe subject-centered, CRF 18, burned captions |
| Client master | ProRes 422 / DNxHR HQ + H.264 viewing copy |

Details: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** Warp Stabilizer (Subspace Warp, smoothness 5–15%) for micro-jitter; Time Remapping for ramps; Lumetri with input LUT for D-Log.
- **DaVinci Resolve:** Color page CST (DJI D-Log → Rec.709), stabilizer in Inspector (Similarity/Translation), speed curves in Edit page; free version handles 4K.
- **CapCut:** stabilization + speed curves are quick for social cuts; check export resolution/bitrate manually, remove watermark/end card.

## FFmpeg workflow

```bash
# Probe footage
ffprobe -v error -show_streams -show_format drone_take01.mp4

# Trim the smooth middle of a move (accurate re-encode)
ffmpeg -ss 00:00:04 -to 00:00:11 -i drone_take01.mp4 -c:v libx264 -crf 16 -preset slow -an clip_reveal.mp4

# Speed ramp segment at 3x (video only; drone audio is discarded)
ffmpeg -i clip_long.mp4 -filter:v "setpts=0.333*PTS" -an -c:v libx264 -crf 16 clip_fast.mp4

# Stabilize shaky clip (two-pass vidstab)
ffmpeg -i shaky.mp4 -vf vidstabdetect=shakiness=5:accuracy=15 -f null -
ffmpeg -i shaky.mp4 -vf "vidstabtransform=smoothing=30,unsharp=5:5:0.8" -c:v libx264 -crf 16 -an stabilized.mp4

# Vertical reframe for Reels/Shorts (helper keeps subject centered)
python ../../../shared/scripts/vertical_reframe.py input.mp4 output_9x16.mp4

# Add music bed and normalize loudness
ffmpeg -i edit.mp4 -i music.wav -map 0:v -map 1:a -c:v copy -shortest -af loudnorm=I=-14:TP=-1.5:LRA=11 final.mp4
```

Recipes: `../../../shared/references/ffmpeg-recipes.md`.

## Beginner / Creator / Professional

- **Beginner:** one-axis moves, normal color profile, auto exposure locked, fly in open areas, 3 hero shots per video.
- **Creator:** ND filters + manual settings, D-Log, speed ramps, mixed ground/aerial story, licensed music log.
- **Professional:** pre-flight risk assessment + permissions file, dual-operator/spotter where required, 10-bit ProRes workflow, insurance, shot list signed off by client, archived flight logs.

## Checklist

- [ ] Local rules, no-fly zones, altitude limit, permissions checked today
- [ ] Wind/battery/GPS/RTH altitude verified; privacy of people/property respected
- [ ] ND + shutter ≈2× fps, ISO 100, WB locked, handles recorded
- [ ] Moves trimmed to smooth sections; no yaw jerks left in
- [ ] Prop audio removed; music licensed; −14 LUFS
- [ ] Sky banding checked; drone/ground color matched
- [ ] Thumbnail frame + title promise delivered in first 15 s
- [ ] Raw + project backed up twice before card format

## Common mistakes

- Flying first, checking rules later — fines, confiscation, and takedowns follow.
- Hovering shots with no movement or reveal; viewers leave in 5 s.
- No ND filter: 1/2000 shutter makes motion stuttery and cheap.
- Leaving prop noise in the mix.
- Over-saturated teal sky with banding; grading D-Log without conversion LUT.
- Every shot a speed ramp; no ground footage to give scale/human connection.
- Filming identifiable people/private property without consent.

## Example prompts

- "Use drone-video: plan 5 shots for a coastal property at golden hour, DJI Mini, ND filters available."
- "Edit these 12 drone clips + ground footage into a 60-second Reel with speed ramps and licensed-music placeholders."
- "My aerial footage looks jittery and the sky bands — diagnose settings and give an FFmpeg stabilize/export workflow."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
