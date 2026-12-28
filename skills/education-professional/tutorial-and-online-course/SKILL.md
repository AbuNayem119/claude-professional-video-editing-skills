---
name: tutorial-and-online-course
description: Edit tutorials, how-to videos, online course lessons, software walkthroughs, and screen recordings so viewers can follow along and succeed. Use for "edit my tutorial", coding lessons, course modules, and step-by-step teaching. Not for talks/slides (presentation-and-webinar), news reports (news-and-journalism), or entertainment vlogs.
---

# Tutorial and Online Course Video Editing

## Overview

A tutorial succeeds when a viewer can follow along and get the same result. Editing serves comprehension, not pace for its own sake: show the finished result first, teach one step at a time, zoom into whatever is being mentioned, remove waiting and dead ends, and never cut a step the viewer needs. A clear 18-minute lesson beats a rushed 8-minute one; split into parts when topics branch instead of compressing steps away.

## When to use / not use

- **Use:** software tutorials, coding lessons, how-to and DIY videos, online course modules, product walkthroughs, lectures with screen capture, internal training.
- **Use:** one-tip cutdowns (Shorts/Reels) derived from a full lesson.
- **Not for:** slide talks and webinars with little hands-on demonstration — use `presentation-and-webinar`.
- **Not for:** explaining *why* something works without a follow-along task — use `science-and-history-explainer` or `finance-and-business-explainer`.
- **Not for:** vlogs, ads, documentaries, or reviews where entertainment/persuasion leads.

## Inputs to ask for

1. Screen recording(s) and voice track (separate files preferred); facecam if any; original project files/code viewers need.
2. Learning outcome in one sentence ("By the end you can ___") and viewer level (beginner / intermediate / advanced).
3. Script, outline, or step list; prerequisites (software version, accounts, downloads, prior lessons).
4. Platform and target length: YouTube, course platform (Udemy/Teachable/own LMS), internal training; series/module position.
5. Brand template: intro, lower thirds, chapter cards, caption language(s); links/resources for the description.
6. Known problem spots: mistakes made on camera, long installs/renders, sections to re-record.

## Workflow (start to finish)

1. **Goal:** agree the one outcome, viewer level, and platform; decide lesson length and whether this is one video or a series part.
2. **Script/plan:** outline as numbered steps, each with *say it → show it → confirm the result*. Mark the result-preview shot and recap points.
3. **Shooting guide:** record at 1440p/4K if possible (clean zooms later), UI/font scaling up before recording, clean desktop, notifications off, 1080p minimum. Record voice separately on a close mic; clap or count in to sync facecam.
4. **Footage organization:** folders `01_capture / 02_voice / 03_facecam / 04_assets / 05_exports`; rename takes by step (`step03_create-project_take2.mp4`); note best take per step.
5. **Rough cut:** assemble in teaching order (not recording order): result preview (10–20 s) → what you'll learn + prerequisites → steps in order → recap → next steps/CTA.
6. **Fine cut/pacing:** remove pauses, typing waits, mistakes, repeated explanations (see pacing rules); speed-ramp installs/renders with an on-screen note.
7. **B-roll/graphics:** zoom/punch-in on every menu, button, or code line as it is named; cursor highlight; chapter cards, step numbers, callouts for shortcuts and exact values.
8. **Color:** light correction only (see Color); keep screen colors true so viewers' screens match.
9. **Audio:** clean consistent voice, tame clicks/keyboard, music minimal or none under instruction.
10. **Captions/text:** proofread SRT (technical terms!), chapter timestamps, description with resources and corrections.
11. **Thumbnail/title:** result + tool name + outcome; test legibility at small size.
12. **Export:** platform preset (below); keep a high-bitrate master.
13. **Upload/delivery checklist:** follow-along QC — perform every step using only the exported video — then upload with chapters, SRT, resources, pinned correction comment if needed.

## Pacing and cut rules

- Show the finished result in the first 20 s, then teach how; state prerequisites within the first 60 s.
- One action per segment. Never narrate step 4 while the screen still shows step 3.
- Cut waiting: installs, renders, page loads, long typing (paste, or 4–8× speed-ramp labelled "sped up").
- Keep a mistake only when fixing it teaches something; label it ("Common error: …") and show the fix in full.
- Recap 15–30 s after any section with 3+ sub-steps or a likely failure point.
- Silence: trim gaps over ~0.6 s between sentences; keep natural breaths, don't machine-gun the voice.
- Zoom duration: punch in 0.5 s before the click/mention, hold 1–2 s after, ease out; avoid constant zoom hunting.
- If a step needs >3 minutes of explanation, consider splitting the lesson; note the part number on screen and in the title.

## Color

- Screen capture: no creative grade. Correct only exposure/white balance on facecam so it sits naturally beside the screen.
- Avoid low-contrast themes; dark-mode code needs larger fonts and brighter syntax highlighting to survive compression.
- Facecam: small, consistent corner, never covering the UI being taught; hide it during dense code/UI sections.
- Keep brand colors in graphics consistent across a course; don't recolor UI screenshots — viewers compare with their own screen.

## Audio, music and SFX

- Voice is the product: close mic, light noise reduction, gentle compression, de-ess if needed.
- Loudness: −14 LUFS integrated for YouTube, −16 LUFS for most course platforms, true peak ≤ −1 dBTP. See `../../../shared/references/audio-and-color-basics.md`.
- Music: none or very low (−30 dB or more under voice) during instruction; short stingers between chapters only, never under a step.
- Clicks/keyboard: keep subtle for realism or remove; sudden loud clicks distract and date the recording.
- Re-record unclear lines as voiceover rather than leaving a mumbled step; match room tone so patches don't jump out.

## Captions and text

- Accurate captions are essential: accessibility, non-native speakers, search, muted viewing. Auto-captions must be proofread — commands, code identifiers, and product names are where they fail.
- Deliver an SRT sidecar for YouTube/course platforms; burn in only for vertical cutdowns.
- On-screen text: step titles, shortcuts, URLs, exact values — large, high contrast, held long enough to copy (minimum ~2 s, longer for URLs/code).
- Code on screen must be readable at 1080p on a laptop; if not, zoom or show fewer lines.
- Chapters with descriptive titles matching step names; description lists timestamps, downloads, versions used, and any corrections.

## Thumbnail and title

- Thumbnail: finished result large + tool/logo + 2–4 words ("Build a REST API"), readable at 10% size; avoid tiny UI screenshots as the whole thumbnail.
- Title formula: outcome + tool + qualifier ("…in 15 Minutes", "Beginner Course", year/version if it matters).
- Course lessons: consistent series template with lesson number; don't clickbait a lesson inside a paid course — clarity wins.
- A/B test on YouTube when available; keep the promise the first 20 s actually delivers.

## Export presets

| Deliverable | Spec |
|---|---|
| YouTube tutorial | 1920×1080 or 2560×1440, 30 fps, H.264 CRF 18, AAC 256–320 kbps, SRT sidecar |
| Course platform | Per platform spec; usually 1080p H.264, captions file required, −16 LUFS |
| Internal training | 1080p, smaller file (CRF 20–22) acceptable, captions burned or sidecar per policy |
| Short tip cutdown | 1080×1920, one tip only, burned-in captions, link to full lesson |

Details: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** markers for chapters, Essential Graphics for step callouts, silence-removal tools cautiously (check no step audio is eaten); caption track → export SRT.
- **DaVinci Resolve:** Cut page for fast assembly, Fusion callouts, subtitle track with proofread pass; Fairlight for voice cleanup and loudness metering.
- **CapCut:** good for vertical tip cutdowns and auto-captions (still proofread); weak for long multi-track lessons.
- Purpose-built options (Camtasia, ScreenFlow) excel at cursor effects/callouts if already available — not required.

## FFmpeg workflow

Probe first; never overwrite the input. Recipes: `../../../shared/references/ffmpeg-recipes.md`.

```bash
ffprobe -hide_banner -i capture.mp4
# Trim frame-accurately (re-encode)
ffmpeg -i capture.mp4 -ss 00:04:10 -to 00:12:45 -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k trimmed.mp4
# Speed up a long install 6x (video + audio)
ffmpeg -i install.mp4 -filter:v "setpts=PTS/6" -filter:a "atempo=6.0" -c:v libx264 -crf 18 install_fast.mp4
# Punch-in crop on a 1440p capture to 1080p around a menu (x:y = top-left)
ffmpeg -i capture.mp4 -vf "crop=1920:1080:320:180" -c:v libx264 -crf 18 -c:a copy zoomed.mp4
# Loudness-normalize to -14 LUFS
ffmpeg -i lesson.mp4 -af loudnorm=I=-14:TP=-1:LRA=11 -c:v copy -c:a aac -b:a 256k lesson_norm.mp4
# Burn captions for a vertical cutdown; extract a thumbnail frame
ffmpeg -i tip.mp4 -vf "subtitles=tip.srt:force_style='FontSize=22,Outline=2'" -c:a copy tip_captioned.mp4
ffmpeg -ss 00:00:12 -i lesson.mp4 -frames:v 1 -q:v 2 thumb.jpg
```

Helpers: `../../../shared/scripts/silence_cut.py` (trim pauses), `../../../shared/scripts/loudness_normalize.py`, `../../../shared/scripts/subtitle_burn.py`, `../../../shared/scripts/thumbnail_extract.py`, `../../../shared/scripts/vertical_reframe.py` (tip cutdowns).

## Beginner / Creator / Professional

- **Beginner:** laptop screen record + free editor; script the steps, record voice after picture if talking live is hard; auto-captions + proofread.
- **Creator:** separate voice track, zoom/callout template, chapter cards, series thumbnail system, one vertical tip per lesson.
- **Professional:** multi-lesson course design, motion-graphics package, localized captions, follow-along QC by a second person, versioned masters and an update plan when the software changes.

## Checklist

- [ ] Result shown in first 20 s; prerequisites and versions stated
- [ ] Every step visible, zoomed when named, in teaching order; nothing needed was cut
- [ ] Text/code readable at 1080p on a laptop; cursor easy to follow
- [ ] Waits sped up or cut and labelled; mistakes kept only when instructive
- [ ] Voice clear, consistent, −14/−16 LUFS; music never competes with instruction
- [ ] Captions proofread (terms/commands); chapters match steps; resources linked
- [ ] Follow-along test passed using only the exported video
- [ ] Thumbnail/title promise matches what the lesson delivers

## Common mistakes

- Recording at small font size, then exporting unreadable UI.
- Cutting a "boring" step viewers actually need, or narrating ahead of the screen.
- Music competing with instruction; inconsistent voice levels between takes.
- Auto-captions with wrong commands/terms left unproofread.
- No result preview — viewers leave before knowing if it's worth it.
- Teaching on an outdated software version without saying so.

## Example prompts

- "Use tutorial-and-online-course: tighten this screen recording, zoom into each menu I mention, add chapters and a proofread SRT."
- "Structure this coding lesson: result first, steps numbered, recap at the end, export 1440p for YouTube."
- "Cut a 40-second vertical tip from step 3 of this tutorial with burned-in captions and a link back to the full lesson."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
