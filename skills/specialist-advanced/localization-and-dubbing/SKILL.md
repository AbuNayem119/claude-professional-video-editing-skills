---
name: localization-and-dubbing
description: Localize videos for other languages and cultures: subtitle translation and timing, dubbing and voice-over, on-screen text replacement, and cultural adaptation. Use when the user says translate subtitles, dub this video, add Spanish/Hindi/Bengali version, or localize. Not for same-language captions (use captions-and-subtitles) or voice cloning without consent.
---

# Localization and Dubbing

## Overview

Localization is re-creating the viewing experience in another language, not word-for-word translation. Subtitles preserve the original voice; dubbing replaces it; voice-over sits between. Choose per audience and budget, respect reading speed and lip-sync limits, adapt culture (humor, units, examples), and never clone a voice without the speaker's explicit consent.

## When to use / not use

- **Use:** YouTube multi-language audio/subtitles, course/ad/product videos for new markets, film/short subtitling, re-versioning social content per region.
- **Not use:** same-language accessibility captions only (captions-and-subtitles), translating a document with no timing (plain translation), or imitating a real person's voice without consent — refuse that part.

## Inputs to ask for

1. Source video + accurate transcript/SRT in the source language (fix this first; errors multiply).
2. Target language(s) and dialect/region (e.g., es-ES vs es-MX, pt-BR vs pt-PT), audience age/literacy.
3. Method: subtitles, dub, voice-over, or hybrid; budget and deadline per language.
4. Glossary: brand/product names, terms that must not be translated, pronunciation notes.
5. Assets: clean music/SFX stem (M&E track) for dubbing, editable project/graphics for on-screen text, font support for target script.

## Workflow (start to finish)

1. **Goal:** define success per market — comprehension, sales, watch time — and pick method: subtitles (fast, cheap, keeps voice), dub (best for kids, ads, low-literacy audiences), VO (documentary/tutorial standard in many markets).
2. **Script/plan:** lock the source transcript with timecodes; mark jokes, idioms, units, dates, currency, and cultural references for adaptation, not literal translation.
3. **Shooting guide (if re-shooting pickups):** shoot clean plates without burned-in text; record room tone; leave pauses at sentence ends to ease dub fitting.
4. **Footage organization:** `lang/<code>/` folders per language with `01_transcript`, `02_subtitles`, `03_audio`, `04_export`; one master glossary file; version numbers on every file (`video_es-MX_subs_v3.srt`).
5. **Rough cut (translation pass):** native-level translator adapts meaning, register (formal/informal "you"), and humor; second linguist reviews. Machine translation is a draft only — human post-edit for anything public/commercial.
6. **Fine cut/pacing (subtitle timing):** spot subtitles to speech: in on voice start, out before next line; max 2 lines, ~42 characters/line, reading speed ≤17–20 chars/sec adults (≤13–15 kids), min duration 1 s, max ~7 s, ≥2-frame gap between subtitles. Break lines at phrase boundaries, never split name/number from its unit.
7. **B-roll/graphics localization:** replace on-screen text, signs, prices, units (km↔miles, °C↔°F), date formats; check RTL layout (Arabic/Hebrew/Urdu) and script fonts (Bengali, Devanagari, Thai line-breaking).
8. **Color:** unchanged, except check subtitle contrast against bright scenes (add box/outline).
9. **Audio (dubbing):** cast voices matching age/energy, not imitating identity; record to picture, fit lines to lip flaps (start/end sync matters most; perfect phoneme sync is rarely achievable — prioritize meaning + timing). Mix dub over M&E stem; keep original music/SFX levels. Voice cloning only with documented consent of the speaker, disclosed where platform/law requires.
10. **Captions/text:** deliver target SRT/WebVTT plus forced-narrative subtitles for on-screen text in dubbed versions.
11. **Thumbnail/title:** translate title/description/thumbnail text per market; test that the promise still matches the localized cut.
12. **Export:** one master per language + subtitle sidecars (see Export).
13. **Upload/delivery checklist:** native speaker QC watch-through (not just text check), metadata localized, language tags set, glossary updated for next video.

## Pacing and cut rules

- Subtitled speech feels faster: if source is dense (>160 wpm), condense subtitles to meaning; viewers cannot read verbatim transcripts.
- Dub lines must fit the original duration ±10%; rewrite shorter/longer rather than time-stretching voice beyond ±5% (chipmunk/demon artifacts).
- Keep pauses and reactions in dubs — silence is part of performance; fill only where original speaks.
- Songs: subtitle lyrics (meaning) unless a singable adaptation is commissioned; never machine-translate rhyme literally.
- Comedy timing: place the punchline word at the same frame as the original reveal, even if word order must change.

## Color

- No re-grade per language; keep one picture master so versions stay identical.
- Subtitle style: white text, black outline/shadow or 60–75% black box; test on brightest scene.
- If burned-in text is replaced, match original color/position so the edit is invisible.
- Check skin-tone-safe contrast for lower-third name spellings in target script.

## Audio, music and SFX

- Request or build an M&E (music & effects) stem before dubbing; without it, dubbing over the original mix sounds amateur.
- Dub loudness: dialogue −14 LUFS YouTube / −16 LUFS general; music ducked 8–12 dB under dub dialogue.
- Match room reverb of original scene (add subtle reverb outdoors/indoors) so voices sit in the picture.
- Keep original laughter/crowd/SFX from M&E; re-record only speech.
- Pronunciation check: brand names, place names, numbers read in target convention.
- Helper: `../../../shared/scripts/loudness_normalize.py`.

## Captions and text

- Deliver SRT (UTF-8) + WebVTT; burned-in only for social cutdowns (`../../../shared/scripts/subtitle_burn.py`).
- Speaker identification in subtitles when off-screen/multiple speakers: dash or name label, consistent style.
- Numbers: digits for prices/measurements; spell out small numbers in dialogue per language convention.
- SDH (deaf/hard-of-hearing) versions add [sound cues] where the platform/audience needs them.
- Proofread rendered subtitles, not just the text file — line breaks and encoding break in export.
- Keep a per-language style sheet (names, terms, register, punctuation) so episode 20 matches episode 1.
- Right-to-left scripts: check punctuation/number order in the actual player, not only the editor preview.

## Thumbnail and title

- Localize thumbnail text (≤3 words) with a font supporting the script; keep face/expression, change words.
- Titles: keyword research in target language, not literal translation; keep length ≤60 characters where possible.
- Avoid culture-specific gestures/colors/numbers that read negatively in the target market; ask the reviewer.

## Export presets

| Deliverable | Spec |
|---|---|
| Subtitled master | Same as source master (1080p/4K H.264 CRF 16–18) + SRT/WebVTT sidecar per language |
| Dubbed master | Picture copy + new AAC 320k / WAV 48 kHz dub mix, −14 LUFS |
| YouTube multi-audio | One upload, additional audio tracks + subtitle tracks per language where supported |
| Social per market | 1080×1920, burned-in target subtitles, CRF 18 |

Details: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** Captions workspace (import/export SRT, style presets), Essential Graphics for text replacement, audio track per language.
- **DaVinci Resolve:** subtitle track with character/line limits visible, Fairlight ADR tools for dubbing to picture.
- **CapCut:** auto-translate captions for drafts/social; always human-proof — idioms and names fail silently.
- Keep one timeline, duplicate per language; never re-edit picture per language or versions drift.

## FFmpeg workflow

```bash
# Mux an extra subtitle track (soft subs, selectable)
ffmpeg -i master.mp4 -i subs_es-MX.srt -map 0 -map 1 -c copy -c:s mov_text -metadata:s:s:0 language=spa master_es.mp4

# Replace audio with dubbed mix, keep picture untouched
ffmpeg -i master.mp4 -i dub_es-MX.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -shortest dubbed_es.mp4

# Burn in subtitles for social cutdown (helper handles styling)
python ../../../shared/scripts/subtitle_burn.py vertical.mp4 subs_bn.srt vertical_bn.mp4

# Check subtitle timing/encoding quickly
ffprobe -v error -show_streams master_es.mp4

# Loudness-normalize dubbed version
python ../../../shared/scripts/loudness_normalize.py dubbed_es.mp4 dubbed_es_norm.mp4 --lufs -14
```

Recipes: `../../../shared/references/ffmpeg-recipes.md`.

## Beginner / Creator / Professional

- **Beginner:** corrected auto-subtitles translated + human proofread, one language, SRT upload.
- **Creator:** glossary, native reviewer, localized title/thumbnail/metadata, multi-audio tracks, per-language analytics.
- **Professional:** full dub with casting/ADR direction, M&E stems, cultural consultant, legal review (claims, disclaimers per market), QC report per language.

## Checklist

- [ ] Source transcript locked and corrected before translation
- [ ] Dialect/region and register chosen; glossary applied
- [ ] Subtitles ≤42 chars/line, ≤20 cps, timed to speech
- [ ] Units, dates, currency, humor culturally adapted
- [ ] Dub fits lip timing; voice consent documented if cloned
- [ ] On-screen text replaced; RTL/script fonts checked
- [ ] Native-speaker QC watch-through done
- [ ] Title/thumbnail/metadata localized; language tags set

## Common mistakes

- Literal translation: idioms, jokes, and slogans become nonsense or offensive.
- Subtitles too long/fast to read; three lines covering the picture.
- Dubbing without an M&E stem — original voices bleed under the dub.
- Wrong dialect/register for the market; formal where the brand is casual.
- Cloning a creator's/celebrity's voice without consent.
- Forgetting on-screen text, prices, and units while translating dialogue.
- Machine translation published with no human review.

## Example prompts

- "Use localization-and-dubbing: subtitle this 10-minute tutorial into Bengali and Spanish (Mexico), with timing rules and a glossary."
- "Plan a Hindi dub for this product ad: casting notes, script adaptation, M&E needs, and mix specs."
- "Check my SRT for reading speed and line breaks, then give FFmpeg commands to mux and burn versions."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
