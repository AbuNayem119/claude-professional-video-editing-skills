---
name: cinematic-short-film
description: Plan, shoot, and edit a cinematic short film or film-look narrative piece start to finish. Use for "short film", "cinematic edit", "film look", letterbox 2.39:1, slow deliberate pacing, dialogue scenes, or festival/YouTube narrative shorts. Not for music videos (music-video), trailers (trailer-and-teaser), or documentary (documentary).
---

# Cinematic Short Film

## Overview

A short film tells one complete story in 1–20 minutes: one character, one
want, one obstacle, one change. Cinematic editing is storytelling through
restraint — longer takes, motivated cuts, composed frames, deliberate sound
design, and one unified grade. Every cut answers "why now?": new story
information, a reaction, or a shift in emotion. Mood and meaning outrank
information density; if a shot does not change what the audience feels or
knows, it is a candidate for deletion.

## When to use / not use

- **Use:** scripted narrative shorts, film-look brand/travel pieces with a
  story arc, dialogue scenes, festival submissions, portfolio films.
- **Not use:** a song-led piece (music-video), a 30–150 s sell for a longer
  work (trailer-and-teaser), real people telling real stories (documentary),
  scripted jokes (comedy-sketch), vertical social clips (reels-shorts-tiktok).

## Inputs to ask for

Ask, or state assumptions and proceed:

1. Logline in one sentence; target length; where it will be seen
   (festival, YouTube/Vimeo, client, portfolio) — this sets aspect and specs.
2. Script or treatment status; cast, locations, shoot days available.
3. Footage: paths, frame rates, log/flat or baked-in look, dialogue present?
4. Music: licensed track, composer, or sound-design-only? License scope.
5. Reference films (2–3 stills beat 10 adjectives); aspect 16:9, 2.39:1, 4:3.
6. Deliverables: master, subtitles languages, social cutdowns, poster/stills.

## Workflow (start to finish)

1. **Goal.** Write the one-sentence promise: "A [character] wants [goal] but
   [obstacle], and by the end [change]." If it needs "and then" twice, the
   film is two films; cut one.
2. **Script/plan.** 1 page ≈ 1 minute. Structure: hook image (0–30 s) →
   setup → inciting incident by 25% → escalation → climax at 75–85% →
   resolve. Storyboard or shot-list only complex scenes; list coverage per
   scene (master, singles, inserts, reaction, cutaway) before the shoot day.
3. **Shooting guide.** 24/25 fps, shutter 1/50 (180° rule); expose log
   correctly, protect highlights. Record 30 s room tone per location and
   wild lines for every dialogue scene. Slate or clap every take if audio is
   separate. Shoot reactions and inserts — editors starve without them.
4. **Footage organization.** Copy with checksums, never edit originals.
   Folders: `01_footage/scene-take`, `02_audio`, `03_music`, `04_graphics`,
   `05_exports`. Proxy 1080p (or 720p) if 4K+ log stutters; relink before grade.
5. **Selects.** Mark hero takes for performance first, technical quality
   second. A 5-minute film needs roughly 40–80 shots in the final cut.
6. **Paper edit / assembly.** Order scenes, then takes, with hard cuts only.
   Watch start to finish without stopping; note where attention drops.
7. **Rough cut.** Story only: no grade, temp music low, no transitions.
   Screen it for one honest viewer; ask what they thought happened.
8. **Fine cut / pacing.** Trim heads/tails (start late, leave early), hold
   reactions 1–2 s past comfort, build J/L-cuts so scenes flow. Lock picture
   before final sound and grade — changes after lock cost hours.
9. **B-roll and inserts.** Cover time compression, geography, and details the
   dialogue references. In narrative film B-roll is motivated: hands, objects,
   weather, the room after someone leaves.
10. **Color.** Convert log → correct → match → one look (see Color).
11. **Audio.** Dialogue → ambience → effects → music (see Audio).
12. **Captions/text.** Subtitle file, minimal titles, accurate credits.
13. **Thumbnail/title.** Festival poster still + online thumbnail variants.
14. **Export.** Archive master + platform master + cutdowns (see presets).
15. **Upload/delivery checklist.** Specs per festival/platform, subtitle
    files attached, licenses filed, project + masters archived in two places.

## Pacing and cut rules

- Average shot length 3–8 s narrative; 8–15 s for contemplative beats;
  under 2 s only for montage or shock.
- Cut on action, on a look/eyeline, or on a completed thought — not mid-gesture
  unless the interruption is the point.
- Respect screen direction and the 180° rule in dialogue; break them only as
  a deliberate disorientation effect, once.
- J-cut (next scene's audio first) and L-cut (audio trails over reaction)
  make scenes feel continuous; use them at most scene boundaries.
- Transitions: hard cuts by default. Dissolve = time/memory. Fade to black =
  act break. Wipes and spins date a film instantly.
- Slow motion needs 50/60/120 fps source conformed to 24/25; ramping 24 fps
  footage stutters. Speed ramps only at impact or reveal moments.
- The "mute test": story reads with sound off. The "blind test": emotion
  reads with picture off. Fix whichever fails first.

## Color

- Convert log first (maker LUT or Resolve CST to Rec.709), then correct
  exposure/white balance, match adjacent shots, then apply one look.
- Restrained starting point: gentle S-curve, slightly lifted blacks for a
  faded feel *or* deep blacks for noir — pick one; teal-leaning shadows with
  warm, protected skin; saturation controlled, reds not glowing.
- 2.39:1 letterbox sells cinema but shrinks the image on phones; confirm the
  main platform before committing, and shoot with 2.39:1 guides if chosen.
- Fine grain can unify mixed cameras; heavy grain bands after platform
  compression. Add grain last, check at export bitrate.
- Check skin on vectorscope, exposure on waveform; final check on a phone at
  50% brightness. Shared basics: `../../../shared/references/audio-and-color-basics.md`.

## Audio, music and SFX

- Dialogue intelligibility outranks everything: consistent level scene to
  scene, gentle de-noise, room-tone fills so cuts do not drop out.
- Ambience bed under every scene (room, street, wind) at low level glues cuts.
- Music licensed for the exact use (festival ≠ online ≠ commercial). Edit to
  picture: enter on a phrase, build to climax, resolve or cut to silence.
  Duck 4–8 dB under dialogue; a beat of near-silence before a reveal beats
  any whoosh.
- SFX motivated and sparse: footsteps, cloth, doors, weather, breath.
- Loudness: −14 LUFS online, dialogue-led mix for festival/cinema per spec
  (often ≈ −27 LUFS dialogue); true peak ≤ −1 dBTP online.

## Captions and text

- Deliver a timed SRT (or festival-required format) for dialogue; burn in
  only if the brief demands it. Proofread names against the script.
- Titles: one typeface, generous letter-spacing, slow fades (12–24 frames).
  Lower thirds only when identity matters to the story.
- Credits complete and spelled correctly: cast, crew, music, locations,
  thanks. Keep text inside title-safe; check captions clear letterbox bars.

## Thumbnail and title

- Online: one expressive face or striking composition, max 3 words of text,
  readable at phone size; export 1280×720 minimum, test at 10% scale.
- Festival/poster: a single hero still that carries genre and mood; keep a
  clean version without text for programs and press.
- Title should promise tone or mystery, not summarize plot. Avoid ALL-CAPS
  clickbait phrasing on a festival-bound film; it cheapens submissions.

## Export presets

| Deliverable | Spec |
|---|---|
| Online master (YouTube/Vimeo) | 1920×1080 or 3840×2160, H.264 CRF 16–18, AAC 320k, −14 LUFS, SRT sidecar |
| Archive master | ProRes 422 HQ (or 4444 if heavy grade/VFX), PCM 48 kHz |
| Festival | Per festival spec — often ProRes file; DCP via lab if required |
| Social cutdown | 1080×1920 reframe of hero moments, burned-in captions, hook in 2 s |

Full table: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **DaVinci Resolve:** best free color (CST workflow, node-based look);
  Fairlight for dialogue and ambience; use timeline markers per act.
- **Premiere Pro:** Lumetri on an adjustment layer for one-look consistency
  over per-clip correction; Essential Sound dialogue preset as a start;
  Productions or shared project for multi-scene organization.
- **CapCut:** fine for social cutdowns and rough assemblies; color and audio
  depth are too limited for the master film.
- All: lock picture (duplicate timeline as `LOCK_v1`) before grade/mix.

## FFmpeg workflow

Probe, contact sheet, letterbox, loudness, and export. Never overwrite inputs.

```bash
ffprobe -hide_banner -i take01.mp4
ffmpeg -i film.mp4 -vf "fps=1/10,scale=320:-1,tile=5x4" -frames:v 1 contact-sheet.jpg
# Letterbox 16:9 master to 2.39:1 inside a 16:9 frame
ffmpeg -i film.mp4 -vf "crop=iw:iw/2.39,pad=iw:iw*9/16:0:(oh-ih)/2:black" \
  -c:v libx264 -crf 17 -preset slow -c:a copy film-239.mp4
# Apply a look LUT you have rights to (after correction, not instead of it)
ffmpeg -i corrected.mp4 -vf "lut3d=file=look.cube" -c:v libx264 -crf 17 -c:a copy graded.mp4
# Loudness to -14 LUFS and a clean upload master
python ../../../shared/scripts/loudness_normalize.py film.mp4 film-14lufs.mp4 --target -14
ffmpeg -i film-14lufs.mp4 -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 17 \
  -preset slow -c:a aac -b:a 320k -ar 48000 -movflags +faststart film-youtube.mp4
# Poster/thumbnail frame and soft subtitles
python ../../../shared/scripts/thumbnail_extract.py film.mp4 --at 00:01:12 --out poster.jpg
ffmpeg -i film-youtube.mp4 -i subs.srt -c copy -c:s mov_text \
  -metadata:s:s:0 language=eng film-subs.mp4
```

More recipes: `../../../shared/references/ffmpeg-recipes.md`.

## Beginner / Creator / Professional

- **Beginner:** one location, two actors max, natural light, phone at 24/30
  fps locked exposure; cut hard cuts only; free Resolve; licensed library music.
- **Creator:** shot list + coverage discipline, separate audio recorder,
  3-point or motivated lighting, temp score early, test screenings, cutdowns
  planned during the shoot (vertical-safe framing on hero shots).
- **Professional:** script breakdown and schedule, DIT checksums and proxies,
  picture lock discipline, dedicated sound mix and color session, festival
  deliverables (DCP, M&E if dubbing is likely), chain-of-title paperwork.

## Checklist

- [ ] Logline holds; hook in first 30 s; climax at 75–85%; ending resolves
- [ ] Mute test and blind test pass; one honest viewer understood the story
- [ ] Screen direction consistent; every transition motivated
- [ ] Adjacent shots matched; skin believable; grade checked on a phone
- [ ] Dialogue clear on phone speakers; ambience under every scene
- [ ] Music/asset licenses documented for this exact use
- [ ] Subtitles timed and proofread; credits complete and correct
- [ ] Archive master + project backed up in two places

## Common mistakes

- Cutting fast to hide weak shots — fix selects and story instead.
- One LUT at 100% over unmatched shots; crushed blacks, glowing saturation.
- Music wall-to-wall with no ambience or silence; dialogue buried under score.
- Letterboxing a phone-first release into a tiny strip.
- No room tone, no wild lines, no reaction coverage — unfixable in the edit.
- Grading and mixing before picture lock, then redoing both after recuts.

## Example prompts

- "Use cinematic-short-film: plan a 4-minute short from this logline — shot list, coverage, and a one-day schedule."
- "Here is my rough cut and script; tell me where attention drops and which scenes to shorten or cut."
- "Grade these matched clips with a restrained warm/teal look, letterbox 2.39:1, and export a YouTube master plus SRT."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
