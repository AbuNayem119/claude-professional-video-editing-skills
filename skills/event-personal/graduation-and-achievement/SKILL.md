---
name: graduation-and-achievement
description: Edit graduation and achievement videos — commencement ceremonies, award nights, and milestone celebration films. Use when the user asks to edit graduation footage, cut a ceremony highlight, make an achievement or award montage, or create a graduate's celebration film for family. Not for birthday-and-family-event, wedding-video, or sports-highlights.
---

# Graduation and Achievement

## Overview

Graduation videos mark a threshold: years of work compressed into a name called, a walk across a stage, and family pride. Deliverables: ceremony highlight (3–6 min), personal graduate film (2–5 min, one student's journey), full ceremony edit with chapters (30–120 min), award-night films, and 30–60 s social cuts. The moments that must be perfect are personal — the right name pronounced and spelled, the graduate visible at the handshake/diploma moment, family reactions — while long speeches and processions are trimmed with respect.

## When to use / not use

- **Use:** school/university graduations, award ceremonies, prize-givings, professional qualification celebrations, milestone achievement films (promotion, certification, retirement honor).
- **Not for:** birthdays and general family parties (birthday-and-family-event); weddings (wedding-video); sports trophies as match content (sports-highlights); memorials (memorial-and-tribute); a student's own graduation vlog (youtube-vlog); school recitals as performance (concert-and-stage-performance).

## Inputs to ask for

1. Ceremony footage: official stream/recording, family phone clips, photos from the journey (first day, study years, results day) for montage sections.
2. Graduate/achiever details: exact name spelling, degree/award title, institution, year, honors — verified, not assumed.
3. The personal moments: name-call timestamp, stage walk, diploma handshake, cap throw, family reactions; other graduates who must appear (friends, siblings).
4. Speeches to keep (valedictorian, principal) in full or highlights; school song/anthem handling.
5. Audience/privacy: family-only link, public post, school's official channel; consent for other students' faces, especially minors.
6. Music taste and posting plan (licensing for public posts); school colors/branding for titles.
7. Deliverables and deadline — families often want the social cut the same day.

## Workflow (start to finish)

1. **Goal:** agree deliverables (personal film, ceremony highlight, full edit, social cut), audience, and deadline.
2. **Script/plan:** personal film arc — journey (photos/early clips) → ceremony peak (name call, walk, diploma) → celebration (family, friends, cap throw) → forward look (closing title/quote). Ceremony film follows program order with chapters.
3. **Shooting guide (if filming):** one wide for stage/procession, one close tracking the graduate; family member films reactions; record PA/room audio for name calls; shoot details — gown, cap, diploma, venue sign, group photos; vertical clips for social alongside horizontal.
4. **Organize:** bin by segment (procession, speeches, name calls, awards, closing) plus `personal` (family clips/photos); log the graduate's name-call timestamp first.
5. **Rough cut:** anchor the personal moments, then build around them; ceremony edit assembled in program order.
6. **Fine cut/pacing:** processions and long speech stretches compressed; name-call sequence for the featured graduate(s) in near-real-time.
7. **B-roll:** campus/venue, friends hugging, family cheering, diploma close-up, photo montage of the journey years.
8. **Color:** bright, proud, natural; correct hall/stage lighting, keep gown and school colors accurate.
9. **Audio:** name calls and speeches clear over crowd; music bed for montage; keep the cheer when the name is called.
10. **Captions/text:** name + degree title card, lower-thirds for speakers/award winners, year captions on journey photos.
11. **Thumbnail/title:** graduate in gown smiling with diploma; title with name, institution, year.
12. **Export:** 1080p master, vertical social cut, small messaging copy for family.
13. **Upload/delivery checklist:** privacy/consent check, names verified, link tested, files delivered to family/school, archive originals.

## Pacing and cut rules

- Name-call moment: build 3–5 s (name announced, graduate rises/walks), handshake/diploma in real time, hold reaction/cheer 2–3 s. Never cut away during the handshake.
- Procession: compress to 10–20 s of highlights (faces, gowns, venue) unless it is the full ceremony edit.
- Speeches: best 2–4 lines per speaker in highlights with applause; full speeches only in the ceremony edit with chapters.
- Journey photo montage: 2.5–4 s per photo, chronological, slow zoom; 10–20 photos for a personal film.
- Cap throw / celebration: full-speed then one slow-motion replay (50/60 fps source) if it is the emotional peak.
- Award nights: each winner's walk-up tightened (name, walk, award, photo pose held 2 s); do not rush the pose — families screenshot it.
- Social cut: diploma moment or cap throw in the first 3 s, journey flashes, end on group celebration.

## Color

- Stage/hall lighting: white-balance for faces, protect white shirts/gowns from clipping, keep school colors true.
- Outdoor ceremonies: harsh sun — lift shadows so faces under caps are visible; caps shadow eyes, so expose/grade for faces.
- Mixed sources (official stream, phones): match saturation/contrast toward the main camera; stream footage may already be compressed — avoid heavy re-grading.
- Bright and hopeful grade; avoid dark cinematic looks for a family milestone.
- Journey photos: gentle consistency pass (exposure/white balance), do not over-filter old photos.
- Basics: `../../../shared/references/audio-and-color-basics.md`.

## Audio, music and SFX

- Name calls are the audio peak: PA/room recording cleaned, crowd cheer kept, music ducked fully under the announcement.
- School song/anthem: keep in ceremony edit; in public highlights, check the institution's expectations and music rights before posting.
- Montage music licensed for the posting plan; inspirational licensed tracks beat a copyrighted graduation anthem that gets muted.
- Speeches: denoise, level, keep applause; remove PA feedback squeals where possible.
- Natural SFX: cheers, clapping, cap-throw crowd roar; no added whooshes in the ceremony film.
- Loudness −14 LUFS, true peak ≤ −1 dBTP; verify name-call clarity on a phone speaker.

## Captions and text

- Title card: graduate name, degree/award, institution, year — spelling verified with the family/school; one wrong letter ruins the keepsake.
- Lower-thirds: speakers and award winners in ceremony/award edits; honors designations exactly as awarded.
- Journey montage captions: year or stage ("First day", "Final year") verified with the family.
- Subtitles for speeches when family abroad watches; SRT + burned-in social version.
- School colors in title design if the family/school wants branding; legible type ≥48 px at 1080p, off faces.

## Thumbnail and title

- Thumbnail/cover: graduate in gown holding diploma, face large and joyful; group cap-throw frame for ceremony highlights.
- Title: `Name — Graduation Highlight | Institution, Year`; award films name the award and recipient.
- Social first frame: diploma moment or cap throw, not the title card.
- Extract candidates with `../../../shared/scripts/thumbnail_extract.py`, choose manually (avoid mid-blink/eyes-closed frames).

## Export presets

| Deliverable | Spec |
|---|---|
| Personal graduate film | 1920×1080, H.264 CRF 18, AAC 256–320k, −14 LUFS |
| Ceremony highlight | 1920×1080, 3–6 min, −14 LUFS |
| Full ceremony | 1920×1080, chapters per segment, dialogue-clear mix |
| Social cut | 1080×1920, 30–60 s, burned-in captions |
| Messaging copy | 1280×720, faststart, under platform size limit |

Full table: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **CapCut:** personal/social cuts, photo montage, auto-captions for speeches (verify names); watch template music licensing.
- **Premiere Pro:** multicam ceremony (wide + close), text-based speech trimming, Essential Graphics lower-thirds in school colors.
- **DaVinci Resolve:** color matching stream + phone footage, Fairlight name-call cleanup, tracking for graduate spotlight if needed in a large cohort.
- All editors: convert VFR phone clips to constant fps; log name-call timestamps before cutting.

## FFmpeg workflow

```bash
# Extract the name-call moment from a long ceremony recording (frame-accurate)
ffmpeg -ss 01:12:05 -to 01:12:35 -i ceremony.mp4 -c:v libx264 -crf 18 -c:a aac namecall.mp4

# Fix variable-frame-rate family phone clip
ffmpeg -i phone_clip.mp4 -vf fps=30 -c:v libx264 -crf 18 -c:a aac -ar 48000 phone_cfr.mp4

# Slow-motion cap-throw replay at 50% (60 fps source)
ffmpeg -i capthrow.mp4 -filter_complex "[0:v]setpts=2.0*PTS[v];[0:a]atempo=0.5[a]" \
 -map "[v]" -map "[a]" -r 30 -c:v libx264 -crf 18 -c:a aac capthrow_slowmo.mp4

# Vertical social cut + burned captions, then loudness-normalize master
python ../../../shared/scripts/vertical_reframe.py highlight.mp4 highlight_9x16.mp4
python ../../../shared/scripts/subtitle_burn.py highlight_9x16.mp4 captions.srt highlight_social.mp4
python ../../../shared/scripts/loudness_normalize.py highlight.mp4 highlight_norm.mp4 --lufs -14
```

More recipes: `../../../shared/references/ffmpeg-recipes.md`.

## Beginner / Creator / Professional

- **Beginner:** family phone clips + photos, 2–3 min personal film in CapCut, licensed track, private family link.
- **Creator:** personal film + same-day vertical cut, journey montage with year captions, subtitled speech lines, public post with consent.
- **Professional:** multicam ceremony coverage, full edit with chapters, award-night packages, school-branded graphics, archive for institution and family.

## Checklist

- [ ] Graduate name, degree/award, institution, year verified in writing
- [ ] Name-call, walk, diploma handshake complete and clear; family reaction included
- [ ] Other students/minors shown publicly only with appropriate consent
- [ ] Speeches trimmed respectfully; applause kept; chapters in full edit
- [ ] Music licensed for the posting plan; school song handling agreed
- [ ] Journey photo years verified; faces visible under caps in grade
- [ ] Master + social + messaging versions exported and tested
- [ ] Originals and project archived with family/school

## Common mistakes

- Misspelled graduate name or wrong degree title on the title card.
- Cutting away during the diploma handshake, or burying the name call under music.
- Twenty minutes of procession in a highlight film.
- Posting other minors' faces publicly without consent.
- Copyrighted anthem track muting the family's public post.
- Dark grade where faces under caps disappear.

## Example prompts

- "Use graduation-and-achievement: cut a 4-minute personal film — journey photos, name call complete, cap throw ending."
- "Make a ceremony highlight with chapters in the full edit and best lines from each speech."
- "Turn the award-night footage into a film where every winner's pose is held for family screenshots."
- "Make a 45-second vertical graduation cut, diploma moment in the first 3 seconds."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
