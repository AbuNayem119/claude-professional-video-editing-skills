---
name: presentation-and-webinar
description: Edit presentations, webinars, conference talks, lectures, and slide-based recordings into clear, chaptered, accessible videos. Use for "edit my webinar", talk recordings, speaker-plus-slides layouts, and training presentations. Not for hands-on follow-along lessons (tutorial-and-online-course) or news reports (news-and-journalism).
---

# Presentation and Webinar Video Editing

## Overview

A presentation video is a speaker and their slides, watched later by people who weren't in the room. The edit must keep slides legible, the speaker present and human, and the structure navigable: chapters, clean audio, captions, and dead time removed without removing content. Most source material is a Zoom/Teams recording or a camera-plus-deck capture — the craft is layout, legibility, and tightening, not effects.

## When to use / not use

- **Use:** webinars, conference talks, keynotes, lectures, pitch decks, internal all-hands/training presentations, panel sessions with slides.
- **Use:** repurposing a talk into chaptered YouTube video, short clips, and a transcript/summary package.
- **Not for:** step-by-step software teaching where viewers follow along on their own screen — use `tutorial-and-online-course`.
- **Not for:** interviews/podcasts without slides, or news packages — use the relevant sibling skills.
- **Not for:** rebuilding the deck itself; flag unreadable slides, but slide redesign is a separate task unless asked.

## Inputs to ask for

1. Recording(s): platform recording (Zoom/Teams/Meet), camera feed, screen/slide capture, separate audio if any; slide deck file (PDF/PPTX) for clean slide grabs.
2. Speaker name/title spelling, event name/date, audience (public, customers, internal/confidential).
3. Agenda/outline with timings; must-keep segments (Q&A, demo, announcements) and must-cut parts (waiting room, tech checks, private chat).
4. Platform and length: YouTube, course/LMS, internal portal, social clips; chapter and caption requirements.
5. Brand template: title card, lower thirds, background/frame, caption language; accessibility requirements.
6. Rights: speaker consent to publish, music/media inside slides, audience faces/questions on camera.

## Workflow (start to finish)

1. **Goal:** agree audience, platform, target length, and whether Q&A stays; decide deliverables (full talk + clips + transcript).
2. **Script/plan:** map the talk to chapters from the agenda; mark intro, agenda slide, section breaks, demo, Q&A, closing/CTA.
3. **Shooting guide (if recording):** speaker camera at eye level, slides 16:9 with ≥24 pt body text, record locally in HD where possible, separate mic track, test share-screen legibility before starting.
4. **Footage organization:** folders `01_recording / 02_slides / 03_audio / 04_graphics / 05_exports`; sync camera, slides, and audio; log chapter timecodes while scrubbing.
5. **Rough cut:** remove pre/post roll, waiting, tech troubleshooting, long silences, repeated sections; keep the talk's logic intact.
6. **Fine cut/pacing:** tighten pauses and filler only where it doesn't make speech unnatural; fix slide/speaker sync so the right slide is up when it's discussed.
7. **B-roll/layout:** speaker+slides layouts (see rules); replace blurry captured slides with clean deck exports; punch in on dense slides/diagrams.
8. **Color:** correct speaker camera (exposure/white balance), keep slides' colors true; consistent background/frame.
9. **Audio:** level speaker(s), clean platform-recording artifacts, duck slide-embedded video audio properly.
10. **Captions/text:** proofread captions (names, jargon), chapter titles, lower thirds, on-screen links/resources.
11. **Thumbnail/title:** speaker + topic promise; title with event/series context.
12. **Export:** platform preset plus clips/transcript if ordered.
13. **Upload/delivery checklist:** chapters in description, SRT uploaded, slides/handout linked, accessibility check, speaker approval if required.

## Pacing and cut rules

- Cut dead time ruthlessly, content carefully: waiting rooms, "can you hear me?", screen-share fumbling, and >2 s silences go; arguments and examples stay.
- Layout rules: slides full-screen when detail matters; speaker large at openings, stories, and Q&A; picture-in-picture speaker ~20–25% width in a corner that never covers slide text.
- Slide legibility test: smallest slide text readable at 1080p on a laptop and at 720p on a phone; if not, punch in, use clean deck slide, or hold longer — never leave an unreadable slide as the only record.
- Hold each slide at least as long as it's discussed; don't cut away mid-sentence to a reaction shot.
- Chapters every 3–8 minutes at real section breaks, titled by topic ("Pricing model"), not "Part 2".
- Q&A: keep questions audible (repeat or caption the question), cut rambling preambles, keep answers whole; drop questions that reveal private/confidential info.
- Filler removal: light touch — removing every "um" makes speech robotic and can change meaning; prioritize long pauses and false starts.
- Total length: a 60 min webinar usually tightens to 40–50 min; if it must stay long, chapters and a summary carry it.

## Color

- Speaker: neutral correction, matched across cameras/panelists; avoid platform "beauty" filters that smear detail.
- Slides: no grade — colors, charts, and brand must match the deck; watch for washed-out screen capture and fix levels only.
- Background/frame graphics in brand colors with enough contrast behind captions and lower thirds.
- Panel grid recordings: crop/arrange so faces are even sizes; don't stretch anyone.

## Audio, music and SFX

- Speech clarity and even levels across speakers: normalize per speaker, gentle compression, light noise reduction for platform recordings.
- Loudness −14 LUFS online / −16 LUFS LMS/internal, true peak ≤ −1 dBTP. See `../../../shared/references/audio-and-color-basics.md`.
- Embedded slide videos/demos: level-match to the speaker so viewers don't reach for volume; check their audio isn't doubled through the room mic.
- Music: title/outro sting only, licensed; no bed under a talk. No SFX on slide transitions.
- Audience mics: mute coughs/keyboard bursts where possible; keep applause/laughter brief and natural.

## Captions and text

- Captions are core accessibility, not an extra: proofread auto-captions for names, product terms, numbers; identify speakers in panels/Q&A.
- Deliver SRT sidecar; burn in for social clips. Transcript with chapter headings is a valued extra deliverable.
- Lower thirds: speaker name + title/organization, verified spelling, shown at first appearance and after long slide sections.
- On-screen text: URLs, resources, and key takeaways held ≥3 s and repeated in the description; don't rely on slide small print.
- Describe key visuals verbally where possible (accessibility); at minimum, ensure charts are also summarized in captions/description.

## Thumbnail and title

- Thumbnail: speaker's face (real frame, expressive) + 3–5 word topic + event/series branding; readable at small size.
- Title: topic promise + speaker/event ("Scaling Postgres — Jane Doe, DevConf 2026"); avoid vague internal titles ("Q3 Sync FINAL v2").
- Webinar replays: add date and "Full recording" clarity; clips get their own specific titles, not "Webinar clip 3".
- Don't promise content cut from the edit (e.g. a demo that was removed).

## Export presets

| Deliverable | Spec |
|---|---|
| YouTube talk/webinar | 1920×1080, 25/30 fps, H.264 CRF 18–20, AAC 192–256 kbps, SRT + chapters |
| LMS/internal portal | 1080p or 720p per portal, −16 LUFS, captions file, smaller file (CRF 21–23) acceptable |
| Social clip | 1080×1920 or 1080×1080, 30–90 s, burned-in captions, speaker-forward layout |
| Audio-only | MP3/AAC 128–192 kbps from cleaned mix, chapter markers if supported |

Details: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** multicam for speaker/slides/panel, Essential Graphics lower thirds, caption track → SRT, markers exported as chapter list.
- **DaVinci Resolve:** Cut page tightening, Fusion layouts/frames, Fairlight per-speaker leveling, subtitle track with proofread pass.
- **CapCut:** fine for short clips with burned-in captions; long talks get unwieldy — prefer Premiere/Resolve.
- Slide replacement trick: export deck pages as PNGs (1920×1080) and lay over captured slides, timed to the narration.

## FFmpeg workflow

Probe first; never overwrite the recording. Recipes: `../../../shared/references/ffmpeg-recipes.md`.

```bash
ffprobe -hide_banner -i webinar.mp4
# Trim pre/post roll frame-accurately
ffmpeg -i webinar.mp4 -ss 00:02:30 -to 00:47:10 -c:v libx264 -crf 19 -preset medium -c:a aac -b:a 192k talk.mp4
# Replace a blurry captured slide with a clean deck PNG for a segment (overlay)
ffmpeg -i talk.mp4 -loop 1 -i slide12.png -filter_complex "[1]scale=1920:1080[s];[0][s]overlay=0:0:enable='between(t,612,705)'" -c:a copy talk_slides.mp4
# Speaker picture-in-picture over slides (speaker 480 wide, bottom-right, 24px margin)
ffmpeg -i slides.mp4 -i speaker.mp4 -filter_complex "[1]scale=480:-1[pip];[0][pip]overlay=W-w-24:H-h-24" -c:a copy layout.mp4
# Loudness-normalize to -14 LUFS; extract audio-only version
ffmpeg -i talk.mp4 -af loudnorm=I=-14:TP=-1:LRA=11 -c:v copy -c:a aac -b:a 256k talk_norm.mp4
ffmpeg -i talk_norm.mp4 -vn -c:a libmp3lame -b:a 160k talk.mp3
# Burn captions for a clip; grab a thumbnail frame
ffmpeg -i clip.mp4 -vf "subtitles=clip.srt:force_style='FontSize=22,Outline=2'" -c:a copy clip_captioned.mp4
ffmpeg -ss 00:01:05 -i talk.mp4 -frames:v 1 -q:v 2 thumb.jpg
```

Helpers: `../../../shared/scripts/silence_cut.py` (dead-time removal — review cuts), `../../../shared/scripts/loudness_normalize.py`, `../../../shared/scripts/subtitle_burn.py`, `../../../shared/scripts/thumbnail_extract.py`, `../../../shared/scripts/vertical_reframe.py` (clips).

## Beginner / Creator / Professional

- **Beginner:** trim head/tail of the platform recording, auto-captions proofread, chapters in description, upload.
- **Creator:** speaker+slides layout template, clean slide replacement, lower thirds, clips + transcript package.
- **Professional:** multicam polish, motion-graphics package, localized captions, accessibility audit, analytics-driven clip selection.

## Checklist

- [ ] Dead time/tech issues removed; talk logic and Q&A meaning intact
- [ ] Slides legible at 1080p (and 720p phone); blurry slides replaced from deck
- [ ] Speaker layout never covers slide text; right slide up when discussed
- [ ] Audio even across speakers, −14/−16 LUFS; embedded videos level-matched
- [ ] Captions proofread (names/jargon); speakers identified; SRT delivered
- [ ] Chapters at real sections with topic titles; resources in description
- [ ] Consent/rights confirmed (speaker, audience, slide media); confidential parts cut
- [ ] Thumbnail/title accurate; speaker approval obtained if required

## Common mistakes

- Publishing the raw recording with waiting room, tech checks, and private chat visible.
- Slides too small/blurry to read, speaker PiP covering the bullet being discussed.
- Auto-captions with wrong names/terms; no chapters on a 60-minute video.
- Cutting Q&A questions so answers float without context.
- Volume jumps between speaker, panelists, and embedded videos.
- Internal/confidential material left in a public upload.

## Example prompts

- "Use presentation-and-webinar: tighten this 60-minute webinar, speaker+slides layout, chapters, proofread captions, export for YouTube."
- "Turn this conference talk into a chaptered video plus three 60-second vertical clips with burned-in captions."
- "Clean this internal training recording: remove tech checks, replace blurry slides from the deck, add lower thirds and SRT."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
