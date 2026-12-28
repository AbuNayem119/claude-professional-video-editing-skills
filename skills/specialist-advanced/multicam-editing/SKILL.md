---
name: multicam-editing
description: Edit multicam recordings: syncing cameras and audio by timecode, clap, or waveform, live angle switching, and cutting interviews, podcasts, concerts, and events. Use when the user says multicam, multiple cameras, sync angles, or switch cameras. Not for single-camera vlogs (use youtube-vlog) or podcast content planning (use podcast-and-interview).
---

# Multicam Editing

## Overview

Multicam editing turns several simultaneous angles into one coherent video: sync everything to a master clock, cut to whoever/whatever matters, and use reaction/wide shots to hide edits and add energy. The craft is choosing the right angle at the right frame — and never letting sync, color, or audio drift between cameras.

## When to use / not use

- **Use:** podcasts/interviews (2–4 cams), concerts/stage, weddings/events, sports, tutorials with face + hands/screen, panel discussions.
- **Not use:** single camera with punch-ins (youtube-vlog), content/booking/guest prep (podcast-and-interview), or sequential coverage shot at different times (normal editing).

## Inputs to ask for

1. Number of cameras, each file's resolution/fps/codec, total duration, any timecode.
2. Master audio: which recorder/mic is best; separate WAV files?
3. Sync references: clap/flash at start, timecode jam, or waveform-only?
4. Event type and switching style: calm interview, energetic concert, tutorial clarity.
5. Deliverables: full program, highlights, vertical clips per speaker; captions needed?

## Workflow (start to finish)

1. **Goal:** define the program (full length vs highlights) and the switching grammar before touching angles.
2. **Script/plan:** running order/segment list; assign camera roles — Cam A wide/master, B close host, C close guest, D detail/reaction. A wide safety angle always rolling saves every edit.
3. **Shooting guide (if not yet shot):** all cameras same fps/shutter/WB (manual), timecode jam or clap + flash at start and after every card/battery change; record 10 s handles; one camera never stops; audio recorded separately at 48 kHz with a backup.
4. **Footage organization:** `camA/ camB/ camC/ audio/ project/ export/`; rename with camera prefix; proxy workflow if 4K multicam stutters (720p/1080p proxies, relink for export).
5. **Sync:** timecode first; else waveform sync to master audio; else manual clap frame. Verify sync at start, middle, and end — drift of even 2–3 frames over an hour (clock differences) must be corrected by splitting/re-syncing segments.
6. **Rough cut:** build multicam sequence, switch angles live in one pass at 1x–1.5x following speech/action; mark selects and dead sections.
7. **Fine cut/pacing:** refine switch points to frames (cut on breaths, laughs, reactions, musical beats); remove dead air from the master audio first, angles follow.
8. **B-roll:** audience, hands, slides, detail inserts over angle switches to hide cuts and add context; keep screen/slide content legible.
9. **Color:** match cameras before creative grade (see Color).
10. **Audio:** one master mix for all angles (see Audio) — never switch audio with video angles.
11. **Captions/text:** speaker-labeled captions, lower-thirds per person on first appearance.
12. **Thumbnail/title:** best two-shot or reaction frame; title from strongest segment.
13. **Export:** full program + clips (see Export).
14. **Upload/delivery checklist:** chapters per segment, captions uploaded, vertical clips captioned per speaker, project archived with sync map.

## Pacing and cut rules

- Cut to the speaker 0.3–0.5 s before they start (anticipation) or on the first word; late cuts feel like surveillance footage.
- Reaction shots: hold 1.5–3 s on listener during a strong line; do not cut away from a punchline's payoff face.
- Minimum angle hold ~2 s (interviews) to ~1 s (concerts/sports); faster switching reads as panic.
- Wide shot resets geography every 30–60 s in panels, and after any major segment change.
- Avoid cutting between two similar framings (jump in scale <20% looks like a mistake); change size or angle meaningfully.
- Hide audio edits (removed pauses) under reaction/wide/B-roll cuts.
- Concerts: cut on beats/phrase ends, follow solos to the player, wide on choruses/drops.

## Color

- Match in order: exposure → white balance → saturation → skin tones, using a chart or neutral reference shot on all cameras.
- Mixed brands (Sony + Canon + phone): convert each to a common space (CST/LUT) before matching; phone auto-WB drift may need keyframed correction.
- Apply creative look after matching, on an adjustment layer over the whole program.
- Check matched angles side by side on skin, not on walls.

## Audio, music and SFX

- Master audio = best recorder (lav/boom/board feed), synced once; camera audio is sync reference and emergency backup only.
- Dialogue −14 LUFS YouTube / −16 LUFS podcast; consistent level per speaker (clip gain before compression).
- Room tone under edits; crossfade 4–10 frames at every audio cut.
- Concerts: board feed + audience/room mics blended; check phase if combining sources.
- Music/SFX only where format allows (intros, transitions); never under interview answers.
- Helpers: `../../../shared/scripts/silence_cut.py` for pause tightening, `../../../shared/scripts/loudness_normalize.py` for final level.

## Captions and text

- Speaker labels when voice is off-camera or speakers sound similar.
- Lower-third name/title on first appearance per person, hold 3–4 s, consistent style.
- Slide/screen inserts: full-frame ≥4 s if text must be read; picture-in-picture otherwise.
- Upload SRT; chapters titled by topic/guest segment.

## Thumbnail and title

- Two-shot with expressions, or single strongest reaction; extract via `../../../shared/scripts/thumbnail_extract.py`.
- Faces large, ≤3 words; do not use a wide stage shot as thumbnail — unreadable small.
- Title names guest/topic + tension; chapters mirror title keywords.

## Export presets

| Deliverable | Spec |
|---|---|
| Full program YouTube | 1920×1080 (or 4K), H.264 CRF 16–18, AAC 320k, −14 LUFS |
| Podcast audio | WAV master + MP3 192k, −16 LUFS |
| Vertical clips | 1080×1920 per speaker, burned captions, CRF 18 |
| Client/event master | ProRes 422 + H.264 viewing copy |

Details: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** Create Multi-Camera Source Sequence (audio sync), multicam monitor angle switching with number keys, proxies for 4K.
- **DaVinci Resolve:** Multicam clip from bin (waveform/timecode sync), Cut page for fast switching, Fairlight for per-speaker levels.
- **CapCut:** manual stack-and-cut only; fine for 2 angles/short clips, painful beyond that — say so and suggest Resolve free.
- Flatten/commit multicam only at the end; keep the multicam sequence editable until delivery approved.

## FFmpeg workflow

```bash
# Check fps/duration of each camera before syncing
for f in camA.mp4 camB.mp4 camC.mp4; do ffprobe -v error -show_entries format=duration -show_entries stream=r_frame_rate -of csv "$f"; done

# Offset a camera by its sync delay (e.g., B started 2.35 s late) into a common timeline
ffmpeg -itsoffset 2.35 -i camB.mp4 -c copy camB_synced.mp4

# Replace camera audio with master recorder audio (offset applied)
ffmpeg -i camA.mp4 -itsoffset 0.42 -i master_audio.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -shortest program.mp4

# 2x2 angle-check grid to verify sync visually
ffmpeg -i camA.mp4 -i camB.mp4 -i camC.mp4 -i camD.mp4 -filter_complex \
"[0:v]scale=640:360[a];[1:v]scale=640:360[b];[2:v]scale=640:360[c];[3:v]scale=640:360[d];[a][b]hstack[top];[c][d]hstack[bot];[top][bot]vstack" \
-c:v libx264 -crf 20 -an grid_check.mp4

# Vertical clip reframed on one speaker
python ../../../shared/scripts/vertical_reframe.py program.mp4 clip_9x16.mp4
```

Recipes: `../../../shared/references/ffmpeg-recipes.md`.

## Beginner / Creator / Professional

- **Beginner:** 2 cameras + phone audio backup, clap sync, switch on speaker change, wide safety always on.
- **Creator:** 3–4 matched cameras, separate audio recorder, proxies, chapters + vertical clips pipeline.
- **Professional:** timecode/genlock, live-switched ISO recording, matched color pipeline, redundant audio, director's switching script.

## Checklist

- [ ] All cameras same fps/WB; sync verified start/middle/end (no drift)
- [ ] Master audio chosen; camera audio muted in program
- [ ] Wide safety angle covers every segment
- [ ] Cuts anticipate speech; reactions held; no similar-framing jumps
- [ ] Cameras color-matched on skin before look
- [ ] Lower-thirds + speaker captions + chapters done
- [ ] Full program, audio version, vertical clips exported
- [ ] Project archived with sync offsets noted

## Common mistakes

- Syncing only the start; drift makes lip-sync wrong by the end.
- Switching audio with angles — levels and room tone jump every cut.
- Cutting to a speaker after they finish the interesting line.
- No wide shot: every edit is a jump, geography never established.
- Unmatched camera colors; each angle looks like a different day.
- Over-switching every 0.5 s in calm interviews.
- Editing 4K multicam without proxies and blaming the software.

## Example prompts

- "Use multicam-editing: sync 3 podcast cameras + Zoom audio, no timecode, clap at start — give the workflow."
- "Cut this 60-minute panel into a tight program: switching rules, reaction shots, chapters, vertical clips."
- "My B camera drifts out of sync after 30 minutes. Explain causes and the fix in Resolve/Premiere."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
