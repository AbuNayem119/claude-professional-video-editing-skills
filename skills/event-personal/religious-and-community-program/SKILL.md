---
name: religious-and-community-program
description: Edit religious and community-program videos — sermons, prayers, festivals, charity and community events, and cultural programs. Use when the user asks to edit a sermon or religious gathering, cut a festival or community-event film, or add accurate subtitles and transliteration to a program recording. Not for wedding-video, concert-and-stage-performance, or memorial-and-tribute.
---

# Religious and Community Program

## Overview

Religious and community videos serve a community: members who could not attend, families abroad, and an archive of shared life. Deliverables include full program recordings (30–180 min) with chapters, sermon/talk edits (15–45 min), festival highlights (3–8 min), and short clips for social outreach. The non-negotiables are respect for rituals, permission from organizers and participants, modest and dignified presentation, and text accuracy — a misquoted scripture line or wrong transliteration undermines the whole video.

## When to use / not use

- **Use:** sermons/talks, prayer gatherings, religious festivals, charity drives, community/cultural programs, school-of-faith events, interfaith/community meetings.
- **Not for:** weddings with religious ceremonies as the main film (wedding-video); funerals and remembrance services (memorial-and-tribute); a choir/band performance video as entertainment (concert-and-stage-performance); birthday parties (birthday-and-family-event); preaching content created as a creator channel vlog (youtube-vlog).

## Inputs to ask for

1. Organizer permission to film and publish, plus venue rules: areas/times where filming is not allowed, whether faces (especially women/children, per community norms) may be shown publicly.
2. Program order with speakers/performers, exact name spellings and titles, and which parts must be complete vs highlightable.
3. Sacred text involved: source/translation to quote, transliteration system the community uses, and who will proofread text before publishing.
4. Audio sources: PA/mixer feed, speaker mic, room recorder; languages spoken and subtitle languages needed.
5. Audience and privacy: public post, community-only/unlisted link, or archive; children's participation and parental consent.
6. Music/recitation rights: performers' permission, and whether recorded backing tracks may be posted.
7. Dress/presentation norms for thumbnails and titles; words or imagery the community avoids.
8. Deadline relative to the festival/occasion, and who approves the final cut.

## Workflow (start to finish)

1. **Goal:** agree deliverables (full program, talk edit, highlight, clips), audience/privacy level, and approver.
2. **Script/plan:** program rundown as the edit map — order of segments, speakers, readings, performances; note sacred moments that must never be cut mid-ritual.
3. **Shooting guide (if filming):** locked wide from the back/side that does not block worshippers, close camera on speaker/performers, no flash or movement during prayer/ritual; record PA feed + room recorder; capture establishing shots of venue, decorations, community arriving — only where permitted.
4. **Organize:** bin by program segment in rundown order; sync PA audio to cameras; log segment timestamps for chapters.
5. **Rough cut:** full program assembled in order, complete rituals intact; highlight built separately from arrival, key moments, community interaction, closing.
6. **Fine cut/pacing:** trim only dead time between segments (setup, long pauses, technical issues); never tighten a ritual, recitation, or prayer for pace.
7. **B-roll:** respectful cutaways — hands, books, decorations, listeners from behind/side where faces are sensitive; community service activity for charity films.
8. **Color:** natural and dignified; correct mixed hall lighting, keep clothing/skin true, no heavy stylized grade.
9. **Audio:** speaker clarity first, recitation/music preserved at natural dynamics, room ambience low.
10. **Captions/text:** subtitles/transliteration proofread by a knowledgeable community member; speaker lower-thirds with correct titles.
11. **Thumbnail/title:** dignified image (venue, speaker, festival decor) approved by organizer; accurate, non-sensational title.
12. **Export:** full program with chapters, highlight, vertical clips if the community uses social outreach.
13. **Upload/delivery checklist:** organizer approval, privacy setting verified, description with credits and program order, archive master + project for the community.

## Pacing and cut rules

- Rituals, prayers, and recitations play complete and uncut; cut only at segment boundaries.
- Talks/sermons: remove pauses >2 s, repetitions, and technical interruptions; keep the speaker's rhetorical pauses — do not edit a sermon like a retention-optimized video.
- Highlight film: shots 3–6 s, slower than entertainment edits; let communal moments (greeting, serving food, children performing) breathe.
- Performances within a program (choir, recitation, cultural dance): hold wide/medium so all participants are visible, like a recital — families look for their members.
- Transitions: hard cuts and gentle dissolves; no flashy effects, speed ramps, or meme edits in sacred contexts.
- Chapters every segment so viewers can find the talk, reading, or performance they missed.
- Social clips: one complete thought or moment (30–90 s), never a decontextualized fragment that changes meaning.

## Color

- Natural skin and clothing colors; modest presentation means no glamour grading, heavy saturation, or beauty filters.
- Hall lighting is often mixed fluorescent/LED/daylight: white-balance per segment, prioritize the speaker's face.
- Festival color (decorations, lights, clothing) should read joyful but true — lift saturation slightly, protect highlights on white garments.
- Low-light evening programs: denoise gently, accept some grain; do not crush shadows where faces disappear.
- Match phone clips from community members toward the main camera; use them briefly for atmosphere.
- Basics: `../../../shared/references/audio-and-color-basics.md`.

## Audio, music and SFX

- Speaker/PA feed is the master; blend room mic low (−16 to −24 dB) for congregational responses, singing, and ambience so it does not sound sterile.
- Recitation and sacred music: preserve natural dynamics and reverb; no pitch/time manipulation, no added backing, no SFX. Confirm performers' permission before posting.
- Background music in highlights: only music appropriate to the community's norms — some communities avoid instrumental music entirely; ask, do not assume. Licensed or community-provided tracks only.
- Clean PA hum/feedback notches, level speakers consistently, remove coughs/mic bumps where possible without cutting words.
- Loudness −14 LUFS online (talks may sit −16 LUFS if dynamics are wide), true peak ≤ −1 dBTP; check speech clarity on phone speaker.
- Keep congregational responses audible; they are part of the program, not noise.

## Captions and text

- **Accuracy rule:** scripture/sacred quotations, transliteration, and translations are proofread by a knowledgeable person from the community before publishing — editor does not guess spelling or diacritics.
- Use the community's established transliteration system consistently (do not mix systems in one video); include original script alongside transliteration if the audience reads both.
- Subtitles in the spoken language plus translation if the community is multilingual; SRT for long programs, burned-in for social clips.
- Speaker lower-thirds: name + correct title/role, spelling confirmed with organizer.
- Dates: give both civil and religious-calendar dates if the community uses both, verified with organizer.
- Respectful typography: clean, legible (≥42 px at 1080p), no decorative fonts over sacred text; keep text off faces.

## Thumbnail and title

- Thumbnail: venue, festival decoration, speaker mid-talk, or community serving/gathering — dignified, organizer-approved, consistent with modesty norms for faces shown.
- No sensational or clickbait titles ("You won't believe…") on religious content; title states program, speaker, occasion, date accurately.
- For talk clips, title = the talk's actual topic in the speaker's own framing.
- Extract candidates with `../../../shared/scripts/thumbnail_extract.py`; organizer approves the final choice.

## Export presets

| Deliverable | Spec |
|---|---|
| Full program | 1920×1080, chapters per segment, AAC 256–320k, −14 to −16 LUFS |
| Talk/sermon edit | 1920×1080, SRT subtitles uploaded, description with timestamps |
| Festival highlight | 1920×1080, 3–8 min, −14 LUFS |
| Social clip | 1080×1920 or 1:1, 30–90 s, burned-in captions |
| Archive | ProRes/high-bitrate master + project held by community |

Full table: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** text-based editing from transcripts for talk cleanup (verify every cut against audio), multicam speaker coverage, markers → chapters, Essential Sound dialogue.
- **DaVinci Resolve:** Fairlight PA cleanup and leveling, subtitle tracks with styling, color matching across hall lighting, render queue for program + highlight + clips.
- **CapCut:** short outreach clips with burned-in captions only; verify auto-captions word-by-word, especially sacred terms and names — auto-caption errors here are serious.
- All editors: keep a text-proofing pass as a separate step with the community reviewer, not an afterthought.

## FFmpeg workflow

```bash
# Replace camera audio with synced PA recording (tune offset by waveform)
ffmpeg -i cam_wide.mp4 -itsoffset 0.850 -i pa_feed.wav -map 0:v -map 1:a \
 -c:v copy -c:a aac -b:a 320k -shortest program_pa.mp4

# Extract one segment (e.g. the talk) from the full program, frame-accurate
ffmpeg -ss 00:24:10 -to 00:58:40 -i program.mp4 -c:v libx264 -crf 18 -c:a aac talk.mp4

# Tighten dead time between segments only (helper), then loudness-normalize
python ../../../shared/scripts/silence_cut.py talk.mp4 talk_tight.mp4
python ../../../shared/scripts/loudness_normalize.py talk_tight.mp4 talk_norm.mp4 --lufs -14

# Burn proofread subtitles into a social clip (never unproofread auto-captions)
python ../../../shared/scripts/vertical_reframe.py clip.mp4 clip_9x16.mp4
python ../../../shared/scripts/subtitle_burn.py clip_9x16.mp4 clip_proofread.srt clip_social.mp4

# Thumbnail candidates from the highlight
ffmpeg -i highlight.mp4 -vf "fps=1/10,scale=1280:-1" thumbs/thumb_%03d.jpg
```

More recipes: `../../../shared/references/ffmpeg-recipes.md`.

## Beginner / Creator / Professional

- **Beginner:** one camera + PA/room audio, full program with chapters, accurate title card, community-only link, text proofread by organizer.
- **Creator:** program + talk edit + festival highlight + captioned social clips, consistent dignified branding, subtitle languages for the community.
- **Professional:** multicam coverage, PA multitrack mix, multilingual subtitles with proofing workflow, archive system for the community, approval process documented.

## Checklist

- [ ] Organizer/venue permission and filming restrictions respected
- [ ] Rituals/prayers/recitations complete and uncut; cuts only at segment boundaries
- [ ] Faces/children shown publicly only per community norms and consent
- [ ] Sacred text, transliteration, names, titles, dates proofread by community reviewer
- [ ] Music/recitation appropriate to norms and permitted for posting
- [ ] Speaker audio clear; congregational responses audible; loudness measured
- [ ] Chapters, description credits, privacy setting verified
- [ ] Organizer approved final cut and thumbnail before publishing
- [ ] Master archived with the community

## Common mistakes

- Cutting mid-ritual or tightening a prayer/recitation for pace.
- Publishing unproofread auto-captions with wrong sacred terms, names, or transliteration.
- Showing faces publicly against community norms or without children's parental consent.
- Adding instrumental background music where the community avoids it.
- Sensational clickbait titles/thumbnails on religious content.
- Sterile PA-only audio with congregational responses removed, or room-only audio where the speaker is unintelligible.

## Example prompts

- "Use religious-and-community-program: assemble the full program with chapters, rituals complete, PA audio synced."
- "Cut a 5-minute festival highlight that respects filming restrictions and shows the community serving food."
- "Subtitle this talk with transliteration — flag every term I must get proofread before publishing."
- "Make a 60-second outreach clip from the sermon, one complete thought, burned-in captions."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
