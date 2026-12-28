---
name: video-editing-basics
description: Teach and apply core video editing fundamentals — timelines, cuts, transitions, pacing, footage organization, and export. Use when the user asks "how do I edit a video", "edit my first video", "explain jump cuts", or wants a start-to-finish beginner workflow. Not for deep color work (use color-grading) or retention strategy (use hook-and-retention).
---

# Video Editing Basics

## Overview

Editing is choosing what the viewer sees, in what order, for how long. Every other skill in this repo builds on five fundamentals: a clear goal, organized footage, cuts that serve the story, clean audio, and a correct export. Master the order of operations here first; speed and style come later. A good basic edit is invisible — the viewer remembers the message, not the transitions.

## When to use / not use

- **Use:** first videos, learning an editor, fixing a messy timeline, general "how do I edit this?" questions, building a repeatable workflow.
- **Use:** choosing between cut types, setting up a project, understanding frame rates, resolution, and codecs.
- **Not:** a specific genre end-to-end (use the genre skills), advanced color (color-grading), mixing/mastering depth (audio-and-sound-design).
- **Not:** scripting before shooting (script-and-storyboard) or packaging for clicks (thumbnail-and-title).

## Inputs to ask for

1. Goal: platform (YouTube, TikTok, client delivery), target length, and what the viewer should do or feel after watching.
2. Footage: how many clips, total duration, camera/phone model, resolution and frame rate if known.
3. Editor available: Premiere Pro, DaVinci Resolve, CapCut, or FFmpeg-only.
4. Deadline, and whether music, captions, logo, or brand colors are required.
5. A reference video whose pace/style they like — one link beats ten adjectives.

## Workflow (start to finish)

1. **Goal in one sentence.** "A 6-minute YouTube video teaching X to beginners." If you cannot write it, do not open the timeline yet.
2. **Script/plan.** Even unscripted video needs a beat list: hook, main points in order, payoff, call to action. See script-and-storyboard for depth.
3. **Shooting guide (if not shot yet).** Shoot 16:9 for YouTube, 9:16 for Shorts/Reels/TikTok; 25/30 fps for talking, 50/60 fps if slow motion is planned. Lock exposure and white balance, record 5 s of room tone, clap once if audio is separate.
4. **Organize footage.** Folder structure: `01_raw/ 02_audio/ 03_graphics/ 04_exports/ project/`. Rename or log best takes; never edit from a Downloads folder. Back up raw footage before cutting.
5. **Project setup.** Timeline matches delivery: 1920×1080 (or 1080×1920 vertical), frame rate = majority of footage (usually 25 or 30). Mismatched fps causes judder and audio drift.
6. **Rough cut.** Assemble in story order with generous handles. No effects, no color, no music yet. Watch it fully; if the story works ugly, it will work polished.
7. **Fine cut / pacing.** Trim pauses, filler words, and repeated takes. Cut on action or on the end of a thought. Every clip must earn its seconds.
8. **B-roll.** Cover jump cuts and illustrate claims. B-roll should show what the voice describes, not decorate randomly.
9. **Color.** Correct exposure and white balance first, match clips, then a light look. See color-grading.
10. **Audio.** Clean dialogue, add music under speech, level everything to about −14 LUFS for online video. See audio-and-sound-design.
11. **Captions/text.** Titles, lower thirds, and captions. Most viewers start muted on social platforms. See captions-and-subtitles.
12. **Thumbnail/title.** Package before export so the title promise matches the edit. See thumbnail-and-title.
13. **Export.** H.264 MP4, correct aspect ratio, loudness checked. Presets below.
14. **Upload/delivery checklist.** Watch the exported file start to finish on a phone, check captions, description, chapters, and that the file name is final (`video-title_v3.mp4`, not `final_FINAL2.mp4`).

## Pacing and cut rules

- **Hard cut** is the default. Use a transition only when time, place, or mood changes.
- **Jump cut:** same shot, time removed. Hide with a punch-in zoom (100% → 115–130%), B-roll, or accept it as a style in talking-head video.
- **Cut on action:** cut mid-movement (hand reaching, head turning) and the edit feels invisible.
- **J-cut / L-cut:** audio leads or trails the picture by 0.5–2 s; makes dialogue and scene changes flow.
- **Match cut:** similar shape/movement across two shots; powerful, use sparingly.
- Remove dead air over ~0.7 s in talking video unless the pause is the joke or the emotion.
- Change something visual every 3–8 s in short-form, every 10–20 s in long-form: angle, zoom, B-roll, graphic, or text.
- If a clip does not add information, emotion, or momentum, cut it — "nice shot" is not a reason.

## Color

- Order: exposure → white balance → contrast → saturation → creative look. Never grade before correcting.
- Skin tones are the reference: if faces look orange or green, nothing else matters.
- Shoot and edit in Rec.709 unless you know why you are using Log/HLG; Log footage looks washed out until converted with the camera maker's LUT.
- Keep saturation modest (+5 to +15) for natural video; oversaturation is the most common beginner tell.
- Basics and scopes: [audio and color basics](../../../shared/references/audio-and-color-basics.md).

## Audio, music and SFX

- Viewers forgive soft video; they leave over bad audio. Dialogue clarity is priority one.
- Record close to the mouth; a cheap mic near beats an expensive mic far.
- Music sits under speech, roughly −18 to −28 dB below dialogue peaks, ducked further at key lines.
- Final loudness: −14 LUFS integrated, true peak ≤ −1 dBTP for YouTube/social. Broadcast/client specs differ — ask.
- Only use music you have rights to; see copyright-and-music-licensing.
- SFX (whoosh, pop, click) mark visual events; keep them 6–12 dB below dialogue and use fewer than you think.

## Captions and text

- Burned-in captions for Shorts/Reels/TikTok; uploadable SRT sidecar for YouTube long-form (plus burned-in if style demands).
- 32–42 characters per line, max 2 lines, on screen at least ~1 s per line.
- Keep text inside safe zones: avoid the bottom 15% and right edge on vertical video (platform UI lives there).
- One font family, two weights maximum, high contrast with stroke or shadow.

## Thumbnail and title

- Title states the promise; thumbnail shows the emotion/result. They complement, never duplicate word-for-word.
- 3–5 words on the thumbnail, readable at phone size, one clear subject.
- Design the thumbnail from a real frame or a posed still before publishing, not as an afterthought. Depth: thumbnail-and-title.

## Export presets

| Destination | Size | Codec | Bitrate (guide) | Audio |
|---|---|---|---|---|
| YouTube 1080p | 1920×1080 | H.264 MP4 | 12–16 Mbps VBR 2-pass | AAC 320 kbps, −14 LUFS |
| YouTube 4K upload | 3840×2160 | H.264/H.265 | 35–45 Mbps | AAC 320 kbps |
| Shorts/Reels/TikTok | 1080×1920 | H.264 MP4 | 10–16 Mbps | AAC 256–320 kbps |
| Client master | Native res | ProRes 422 / DNxHR | — | WAV/PCM in MOV |
| Small preview | 1280×720 | H.264 | 5–8 Mbps | AAC 192 kbps |

- Frame rate: export at timeline rate (25/30); do not upscale 1080p to fake 4K unless uploading to YouTube for its better codec — a legitimate trick, label it honestly in your own notes.
- More presets: [export presets](../../../shared/references/export-presets.md).

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** Media Browser for ingest, bins mirroring your folders, `Q`/`W` ripple-trim to playhead, Lumetri for color, Essential Sound for dialogue. Proxies (720p) for 4K on weak machines.
- **DaVinci Resolve (free is enough to start):** Cut page for assembly, Edit page for fine work, Color page with nodes, Fairlight for audio, Deliver page presets. Best free color tools in the industry.
- **CapCut (desktop/mobile):** fastest for vertical short-form; auto-captions, templates, background removal. Watch template licensing and export without watermark settings.
- All three: learn 10 shortcuts (split, ripple delete, zoom timeline, play, undo, mark in/out) before learning effects.

## FFmpeg workflow

Probe before you cut, and never re-encode when a stream copy will do:

```bash
# Inspect a clip (resolution, fps, audio)
ffprobe -hide_banner -i "input.mp4"

# Fast trim without re-encoding (keyframe-accurate)
ffmpeg -ss 00:00:10 -to 00:00:45 -i "input.mp4" -c copy "clip.mp4"

# Accurate trim with re-encode
ffmpeg -i "input.mp4" -ss 00:00:10 -to 00:00:45 -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k "clip.mp4"

# Concatenate same-format clips
ffmpeg -f concat -safe 0 -i "list.txt" -c copy "joined.mp4"

# Standard 1080p YouTube export
ffmpeg -i "edit.mov" -vf "scale=1920:1080:flags=lanczos" -c:v libx264 -b:v 14M -maxrate 16M -bufsize 28M -pix_fmt yuv420p -c:a aac -b:a 320k -movflags +faststart "youtube_1080p.mp4"
```

Helpers: [silence_cut.py](../../../shared/scripts/silence_cut.py) removes dead air; more recipes in [ffmpeg recipes](../../../shared/references/ffmpeg-recipes.md).

## Beginner / Creator / Professional

- **Beginner:** one editor, hard cuts only, auto-captions, library music, export preset defaults. Goal: finish and publish.
- **Creator:** templates for titles/captions, B-roll library, punch-in zooms, retention-aware pacing (hook-and-retention), thumbnail system.
- **Professional:** proxies and media management, color-managed pipeline, loudness specs per client, versioning, QC checklist, archived project with media relinked.

## Checklist

- [ ] Goal sentence written; target length and platform known
- [ ] Footage backed up and organized; project fps/resolution correct
- [ ] Rough cut watched fully before effects
- [ ] Pauses/filler trimmed; every clip earns its place
- [ ] Dialogue clear, music ducked, −14 LUFS / ≤ −1 dBTP
- [ ] Captions present and proofread; text inside safe zones
- [ ] Color corrected before any look; skin tones natural
- [ ] Thumbnail + title promise matches the video
- [ ] Export watched on a phone before upload/delivery

## Common mistakes

- Editing effects before the story works; polishing a broken rough cut.
- Timeline fps different from footage fps (judder, sync drift).
- Music louder than dialogue; no loudness check at all.
- Transitions on every cut; star wipes are not a style.
- Exporting vertical video with black bars instead of reframing to 9:16.
- No backup: one dead drive ends the project and the channel archive.

## Example prompts

- "I've never edited. Walk me through editing my first 5-minute YouTube video in CapCut."
- "My timeline is a mess of 200 clips — how do I organize and rough-cut this?"
- "Explain jump cuts, J-cuts, and match cuts with examples from my footage."
- "What export settings for a 1080p talking-head video for YouTube?"
- "Review my edit plan and tell me what to cut first."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
