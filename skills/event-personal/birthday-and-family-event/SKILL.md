---
name: birthday-and-family-event
description: Edit birthday and family-event videos — kids' and milestone birthdays, anniversaries, baby showers, reunions, and home celebrations. Use when the user asks to edit birthday party footage, make a family recap or photo-and-video montage, or cut a celebration highlight for relatives. Not for wedding-video, graduation-and-achievement, or memorial-and-tribute.
---

# Birthday and Family Event

## Overview

Birthday and family-event videos are memory-keeping for a known audience: relatives near and far, including grandparents on a TV and cousins on phones. Typical deliverables: 2–5 min highlight, 30–60 s social cut, and sometimes a longer 10–30 min full-party edit with games and speeches intact. Warmth and completeness beat polish — every child, elder, and guest who matters must appear, names and ages must be right, and nothing embarrassing survives the cut.

## When to use / not use

- **Use:** kids'/milestone birthdays, anniversaries, baby showers, family reunions, housewarmings, retirement parties, photo-and-video montages for family.
- **Not for:** weddings (wedding-video); graduation/award ceremonies (graduation-and-achievement); funerals and remembrance (memorial-and-tribute); religious festivals and community programs (religious-and-community-program); a creator's public party vlog (youtube-vlog); short-form-only edits (reels-shorts-tiktok).

## Inputs to ask for

1. All footage: cameras, phones from several relatives (expect mixed orientation, frame rates, and quality), plus photos for montages.
2. Who the video is for: private family link, public social post, or both — this decides music licensing and children's privacy.
3. Names, exact spellings, ages/milestone (e.g. "Ayaan turns 5", "50th anniversary"), date, venue.
4. Must-appear people (grandparents, relatives who traveled far) and anyone who should be minimized or excluded.
5. Key moments that must be complete: cake cutting, blowing candles, speeches, games, gift opening, group photo.
6. Music taste and whether the family wants a specific song (licensing warning if posting publicly).
7. Length target and where it will be watched (TV at home, WhatsApp, YouTube unlisted, Instagram).

## Workflow (start to finish)

1. **Goal:** agree audience, length, and deliverables (highlight + social cut + optional full edit) before editing.
2. **Script/plan:** simple arc — arrival/decor → guests and games → cake/speeches peak → dancing/group photo ending. List must-include moments and people as a checklist to tick off.
3. **Shooting guide (if filming):** one wide camera for the room plus a roaming phone/camera for faces; film the cake moment from two angles; get 5 s establishing shots of decor, food, gifts; record speeches close to the speaker; shoot horizontal for the family film and a few vertical clips for social.
4. **Organize:** collect phone clips via a shared album/drive folder; sort by time using file timestamps; convert variable-frame-rate phone video to constant fps before editing to avoid audio drift; bin by section (arrival, games, cake, speeches, party).
5. **Rough cut:** chronological skeleton with the peak moments placed first as anchors, then fill between them; add photo montage section if years-spanning (e.g. baby-to-now for a milestone).
6. **Fine cut/pacing:** trim dead air, duplicate angles of the same moment (keep best 1–2), and long gift-opening stretches to highlights unless the family wants them full.
7. **B-roll:** decor details, food, hands clapping, kids playing — cover jump cuts in speeches and games.
8. **Color:** fix mixed indoor lighting and phone over-saturation; keep skin natural and colors cheerful, not cinematic-dark.
9. **Audio:** speeches and singing clear; music bed under montage; keep genuine laughter and the birthday song (see licensing note).
10. **Captions/text:** name/age title card, lower-thirds for speech givers if many relatives won't know them, subtitles for speeches if family abroad watches.
11. **Thumbnail/title:** happiest face + cake/balloons; title with name, age/milestone, date.
12. **Export:** 1080p master for TV/link, vertical 9:16 social cut, small-file version for WhatsApp/messaging if needed.
13. **Upload/delivery checklist:** private/unlisted link tested, file sent to the organizer, confirm children-privacy settings, archive project + originals folder.

## Pacing and cut rules

- Highlight shots 1.5–4 s; kids' energy cuts faster (1–2 s), elders' speeches and reactions slower (3–6 s).
- Cake cutting and candle blowing: play in near-real-time with the song/countdown; do not speed-ramp the peak moment.
- Games: show setup (2–3 s), best attempts, winner reaction — skip full rounds.
- Photo montage: 2.5–4 s per photo with slow zoom (Ken Burns 105–110% scale), chronological order, one photo per beat of music.
- Cut on laughter and applause peaks; remove pauses >1 s in speeches, keep jokes with reactions.
- Vertical phone clips in a 16:9 film: blurred-background fill or pair two verticals side by side — never stretch.
- End on the group photo or a wave-to-camera, held 3–4 s, not on people leaving.

## Color

- Indoor party light is mixed (warm bulbs, LED, window daylight): white-balance per section, prioritize faces.
- Phone footage is often over-saturated and over-sharpened: pull saturation −10 to −20%, match camera footage toward it slightly rather than forcing phones to match perfectly.
- Bright and cheerful beats moody: lift shadows so grandparents can see faces on a TV; avoid heavy LUTs.
- Cake/white clothing: protect highlights like a wedding dress, just less strictly.
- Flicker from cheap LED/decor lights: deflicker or choose the other angle.
- Basics: `../../../shared/references/audio-and-color-basics.md`.

## Audio, music and SFX

- The birthday song sung by guests is usually fine for private family sharing; posting a commercial recording of a song publicly can be muted/claimed — use licensed/royalty-free tracks for public posts and explain the difference to the family.
- Speeches/toasts: denoise gently, level to consistent dialogue, duck music −12 to −18 dB underneath.
- Keep natural sound: clapping, kids laughing, party poppers — it carries the memory better than added SFX. Add popper/confetti SFX only if the real sound is missing.
- Montage music: one track with a clear build for the cake/photo peak; avoid lyrics that clash with speech sections.
- Loudness −14 LUFS for links/social; check intelligibility on a phone speaker (how most relatives will watch).

## Captions and text

- Title card: name, age/milestone, date — spelling confirmed by the organizer; playful font is fine, legibility first (≥54 px at 1080p).
- Subtitle speeches when family abroad or hard-of-hearing relatives will watch; SRT for YouTube, burned-in for social/WhatsApp.
- Lower-thirds for relatives in a reunion video (name + relation) — this is often the most-valued text in the whole edit.
- Date/place captions on photo montages spanning years ("2019", "first day of school") — verify years with the family.
- Avoid covering faces with text; keep vertical-cut captions in the safe zone (see `../../../shared/references/export-presets.md`).

## Thumbnail and title

- Thumbnail/cover: the birthday person smiling with cake or balloons, face large; for anniversaries, the couple then-and-now split works well.
- Title: `Name's 5th Birthday — Family Highlight (Date)` for private links; shorter and warmer for public posts.
- Social cut first frame: cake moment or biggest laugh, not the title card.
- Extract candidates with `../../../shared/scripts/thumbnail_extract.py`, then pick manually — auto frames catch mid-blink faces.

## Export presets

| Deliverable | Spec |
|---|---|
| Family highlight (link/TV) | 1920×1080, H.264 CRF 18, AAC 256–320k, −14 LUFS |
| Social cut | 1080×1920, 30–60 s, burned-in captions |
| Messaging copy (WhatsApp etc.) | 1280×720, ~8–12 Mbps, faststart, under platform size limit |
| Full-party edit | 1920×1080, chapters per section, dialogue-clear mix |
| Archive | Master file + originals folder kept by the family |

Full table: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **CapCut:** genuinely suitable here — auto-captions, photo montage templates, vertical reframe, stickers for kids' birthdays; watch template music licensing for public posts.
- **Premiere Pro:** best for many phone clips (auto-reframe, Essential Sound dialogue), text-based speech trimming, multicam cake moment.
- **DaVinci Resolve:** best color matching across mixed phones/cameras, Fairlight leveling for speeches, free version covers everything needed.
- All editors: convert VFR phone clips first; use proxies if the family sends hours of 4K phone video.

## FFmpeg workflow

```bash
# Fix variable-frame-rate phone clip to constant 30 fps (prevents audio drift)
ffmpeg -i phone_clip.mp4 -vf fps=30 -c:v libx264 -crf 18 -c:a aac -ar 48000 phone_clip_cfr.mp4

# Vertical phone clip into 16:9 with blurred background fill
ffmpeg -i vertical.mp4 -filter_complex \
 "[0:v]split[a][b];[a]scale=1920:1080,boxblur=20:5[bg];[b]scale=-1:1080[fg];[bg][fg]overlay=(W-w)/2:0" \
 -c:v libx264 -crf 18 -c:a aac filled_16x9.mp4

# Trim dead air from a long speech/game clip (helper), then normalize loudness
python ../../../shared/scripts/silence_cut.py speech.mp4 speech_tight.mp4
python ../../../shared/scripts/loudness_normalize.py highlight.mp4 highlight_norm.mp4 --lufs -14

# Social vertical cutdown + burned captions
python ../../../shared/scripts/vertical_reframe.py highlight.mp4 highlight_9x16.mp4
python ../../../shared/scripts/subtitle_burn.py highlight_9x16.mp4 captions.srt highlight_social.mp4

# Small messaging copy
ffmpeg -i highlight.mp4 -vf scale=1280:720 -c:v libx264 -crf 23 -preset medium \
 -c:a aac -b:a 128k -movflags +faststart highlight_small.mp4
```

More recipes: `../../../shared/references/ffmpeg-recipes.md`.

## Beginner / Creator / Professional

- **Beginner:** phone footage + CapCut template, 2–3 min highlight, one royalty-free track, title card, private link for family.
- **Creator:** highlight + vertical social cut, photo montage section, subtitled speeches, consistent bright grade, public post only with permission for kids shown.
- **Professional:** multi-camera coverage, full-party edit with chapters, reunion lower-thirds research, licensed music, gallery delivery, archive of originals for the family.

## Checklist

- [ ] Every must-appear person is in; nobody embarrassing or excluded-by-request appears
- [ ] Names, age/milestone, date, and photo years confirmed
- [ ] Cake/speeches complete; audio clear on a phone speaker
- [ ] Music licensed appropriately for private vs public sharing
- [ ] Children's privacy: public post only with parents' permission; link privacy set
- [ ] Vertical clips filled, not stretched; VFR clips converted, audio in sync at tail
- [ ] Highlight + social + messaging versions exported and tested
- [ ] Originals and project archived with the family

## Common mistakes

- Forgetting a grandparent or the relative who traveled farthest.
- Posting children's faces publicly without parents' permission, or using a commercial song that gets the family video muted.
- Ten minutes of gift opening with no trimming; duplicate phone angles of the same moment back-to-back.
- Dark "cinematic" grade that grandparents can't see on their TV.
- Misspelled name or wrong age on the title card.
- Audio drift from unconverted variable-frame-rate phone clips.

## Example prompts

- "Use birthday-and-family-event: cut a 3-minute highlight from these phone clips — cake moment complete, everyone in."
- "Make a photo-and-video montage for a 50th anniversary, then-and-now photos with year captions."
- "Turn the family reunion footage into a 5-minute film with name-and-relation lower-thirds."
- "Make a 45-second vertical cut of the birthday highlight with burned-in captions for social."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
