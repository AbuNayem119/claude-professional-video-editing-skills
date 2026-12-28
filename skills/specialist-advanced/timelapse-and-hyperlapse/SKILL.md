---
name: timelapse-and-hyperlapse
description: Shoot and edit timelapses and hyperlapses: interval math, exposure and flicker control, deflicker, stabilization, and speed design. Use when the user says timelapse, hyperlapse, day-to-night, clouds moving fast, or construction progress video. Not for drone aerials (use drone-video) or slow-motion/speed-ramp edits of normal footage.
---

# Timelapse and Hyperlapse

## Overview

Timelapse compresses time by shooting frames at intervals; hyperlapse adds camera movement between frames. Success is math plus stability: correct interval for the event, locked exposure/focus to prevent flicker, a rock-solid (or precisely moved) camera, and deflicker/stabilization in post. Plan duration before pressing record — you cannot recover frames you did not shoot.

## When to use / not use

- **Use:** clouds/city/traffic, sunrise/sunset/day-to-night, construction/plant growth, crowd/event build-up, travel hyperlapse walk/drive-throughs.
- **Not use:** aerial moves (drone-video), merely speeding up normal video 8x (speed ramp in your editor), or real-time process tutorials (tutorial-and-online-course).

## Inputs to ask for

1. Subject/event and how fast it changes (clouds, shadows, people, construction days).
2. Target clip length and playback fps (e.g., 10 s at 25 fps = 250 frames) and total real time available to shoot.
3. Camera: intervalometer built-in? RAW stills or video frames? Tripod/slider/gimbal available?
4. Movement: static, pan/tilt (motion timelapse), or hyperlapse walk/drive.
5. Delivery: platform, resolution, music/voiceover, day-to-night (holy grail) needed?

## Workflow (start to finish)

1. **Goal:** one line — what change should the viewer see (storm arriving, city waking, building rising)?
2. **Script/plan — interval math:** frames needed = clip seconds × fps (10 s × 25 = 250). Interval = total shoot time ÷ frames (shoot 50 min = 3000 s ÷ 250 = 12 s interval). Reference intervals: clouds 2–5 s, sunset 3–8 s, traffic/crowds 1–2 s, shadows/architecture 10–30 s, construction 5–60 min, plant growth 10–30 min. Shoot 20% extra frames for edit handles.
3. **Shooting guide:** tripod weighted, legs not extended more than needed; manual focus, manual white balance, manual exposure (auto anything = flicker). Shoot RAW stills for day-to-night/exposure ramping, JPEG/video for simple clips. Long shutter (ND filter, shutter ≈ half the interval, e.g., 1–2 s at 4 s interval) smooths people/water. Cover viewfinder, disable image stabilization on tripod, fresh battery/card, format card, test frame composition with foreground interest.
4. **Hyperlapse movement:** pick a fixed anchor point in frame, move camera equal steps (10–30 cm walking, 1–3 m driving) between frames, keep anchor centered; shorter focal length (16–24 mm) hides steps; shoot 2–3x needed frames, stabilize in post.
5. **Footage organization:** `seq_01_raw/` stills numbered, `02_deflickered`, `03_render`, `04_export`; never rename originals out of sequence; back up before card reuse.
6. **Rough cut:** assemble sequence at timeline fps, choose best section, set clip duration by frame count.
7. **Fine cut/pacing:** ease speed (hold real-time intro 1–2 s, ramp into timelapse), cut on visual beats (light change, peak motion).
8. **B-roll:** real-time details before/after (hands, faces, environment) to ground the compressed time.
9. **Color:** grade one frame, apply to sequence; day-to-night needs exposure ramping (bulb ramping device/app or RAW exposure interpolation in post).
10. **Audio:** no usable location audio at intervals — music/SFX design (see Audio).
11. **Captions/text:** time/place labels, elapsed-time counter if it adds meaning (verify real elapsed time).
12. **Thumbnail/title:** peak-color frame (sunset midpoint, storm front).
13. **Export:** high-bitrate master — timelapse detail dies under compression (see Export).
14. **Upload/delivery checklist:** check flicker on full-screen playback, loop point if social loop, archive RAW sequence.

## Pacing and cut rules

- 5–15 s per timelapse shot in a mixed edit; standalone hero timelapse 20–45 s with internal change (light/weather) sustaining it.
- Too-fast interval (subject jumps) feels chaotic; too-slow (nothing moves) feels broken — if unsure, shoot shorter interval and drop frames in post.
- Ramp in/out: 12–24 frames of speed ease at head/tail beats a hard start.
- Hyperlapse: constant perceived speed; remove frames where anchor drifted, rather than warping everything.
- Loopable social timelapses: match first/last frame brightness/composition; 6–10 s loops perform well.
- People should flow like water, not teleport: 1–2 s intervals plus long shutter for crowds.
- Construction: same framing every session — mark tripod position, note focal length/height, align in post.
- Remove bird/insect/plane single-frame intrusions by duplicating the neighboring frame.
- If light changes fast (sunset), shorten interval rather than letting exposure jump between frames.
- Preview at full speed before leaving location: reshoot is cheap now, impossible tomorrow.

## Color

- Grade for the sequence's midpoint light; sunrise/sunset color shifts are the content — do not white-balance them away.
- Deflicker before grading: luminance smoothing across frames (LRTimelapse, Resolve deflicker, FFmpeg `deflicker` filter).
- RAW workflow: edit keyframes (start/middle/end), interpolate settings across sequence for day-to-night.
- Protect highlights in sky; slight saturation lift for compressed playback, check banding in gradients.

## Audio, music and SFX

- Music drives perceived speed: ambient/piano for clouds/sunset, driving electronic for city/traffic, matched to cuts on beats.
- Layer subtle real-time ambience (city hum, birds, wind) under music at −35 dB for place.
- Whoosh/riser into the timelapse start; resolve on the final frame for standalone clips.
- Voiceover explains elapsed time/process where educational; duck music 8 dB.
- Final −14 LUFS YouTube; helper `../../../shared/scripts/loudness_normalize.py`.

## Captions and text

- Label location + real duration ("6 hours in 12 seconds") only when accurate.
- Construction/progress: date stamps per phase, verified from file metadata/log.
- Keep text out of the moving sky/center; lower-third, hold ≥3 s.

## Thumbnail and title

- Most dramatic light frame, strong foreground silhouette; extract with `../../../shared/scripts/thumbnail_extract.py`.
- Title states transformation + time compression; thumbnail shows peak moment, not first frame.

## Export presets

| Deliverable | Spec |
|---|---|
| Master | 3840×2160 from stills, ProRes 422 / H.264 CRF 14–16, 25/30 fps |
| YouTube | 4K upload even for HD viewing (better codec), CRF 16, −14 LUFS |
| Social vertical | 1080×1920 crop/reframe, CRF 16–18, loop-checked |
| GIF/preview | 720p, 15–20 fps, palette-optimized (FFmpeg) |

Details: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** import image sequence (check "Image Sequence"), interpret fps, Warp Stabilizer for hyperlapse; LRTimelapse + Lightroom for holy-grail ramping.
- **DaVinci Resolve:** import stills as sequence, deflicker (Studio) or temporal NR, stabilizer in Color/Inspector for hyperlapse.
- **CapCut:** speed tools suit video-based timelapse; stills sequences are clumsy — render sequence in FFmpeg/Resolve first, finish in CapCut.

## FFmpeg workflow

```bash
# Assemble stills sequence at 25 fps into a master
ffmpeg -framerate 25 -i seq_%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 14 -preset slow timelapse_master.mp4

# Deflicker (luminance smoothing across frames)
ffmpeg -i timelapse_master.mp4 -vf "deflicker=size=10:mode=pm" -c:v libx264 -crf 16 deflickered.mp4

# Speed up existing video 20x as a quick timelapse (drops frames)
ffmpeg -i realtime.mp4 -filter:v "setpts=0.05*PTS" -an -c:v libx264 -crf 16 fast.mp4

# Stabilize hyperlapse (two-pass vidstab)
ffmpeg -i hyperlapse.mp4 -vf vidstabdetect=shakiness=8:accuracy=15 -f null -
ffmpeg -i hyperlapse.mp4 -vf "vidstabtransform=smoothing=40:crop=black,unsharp=5:5:0.8" -c:v libx264 -crf 16 hyper_stable.mp4

# Add music and normalize
ffmpeg -i deflickered.mp4 -i music.wav -map 0:v -map 1:a -c:v copy -shortest -af loudnorm=I=-14:TP=-1.5:LRA=11 final.mp4
```

Recipes: `../../../shared/references/ffmpeg-recipes.md`.

## Beginner / Creator / Professional

- **Beginner:** phone timelapse mode, tripod, clouds/sunset, 5–10 s clip, music bed.
- **Creator:** intervalometer + RAW, manual everything, ND long-shutter, deflicker, hyperlapse with anchor point.
- **Professional:** motion-control slider/pan-tilt, bulb ramping day-to-night, multi-day construction rigs with weather housing/power, 6K+ stills for reframing.

## Checklist

- [ ] Interval math done: frames = seconds × fps; 20% extra shot
- [ ] Manual focus/WB/exposure; stabilization off on tripod
- [ ] Tripod solid; composition has foreground; battery/card sized for duration
- [ ] Sequence assembled, deflickered, flicker checked full-screen
- [ ] Hyperlapse stabilized; bad frames removed
- [ ] Grade applied across sequence; sky banding checked
- [ ] Music/SFX designed; −14 LUFS
- [ ] RAW sequence + master archived

## Common mistakes

- Auto exposure/WB/focus left on — flicker and focus hunting ruin the sequence.
- Interval too long for clouds/people: subject teleports between frames.
- Bumping tripod mid-sequence; no foreground, so motion has no reference.
- Day-to-night on auto without ramping: exposure steps visible as pulses.
- Hyperlapse steps uneven, anchor wandering — stabilization cannot save it.
- Exporting low bitrate: sky gradients band, detail mushes.
- Not shooting handles; best moment starts before frame one.

## Example prompts

- "Use timelapse-and-hyperlapse: I want a 12-second sunset clip at 25 fps and have 60 minutes — calculate interval and settings."
- "My timelapse flickers badly. Diagnose causes and give deflicker workflow in Resolve and FFmpeg."
- "Plan a walking hyperlapse through a market: step size, anchor point, focal length, stabilization."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
