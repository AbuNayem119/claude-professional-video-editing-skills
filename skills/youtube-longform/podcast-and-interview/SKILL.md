---
name: podcast-and-interview
description: "Edit video podcasts and interviews: multicam sync, remote recording cleanup, speaker cuts, chapters, audiogram and clip cutdowns. Use for 'edit my podcast', 'interview video', 'two-camera conversation', 'podcast clips'. Not for youtube-vlog, reaction-and-commentary, live-stream-highlights, gaming-video, or scripted tutorial-and-online-course."
---

# Podcast and Interview Editing

## Overview
A podcast/interview edit is an audio product with a video layer: if the conversation is clear, well-paced, and easy to follow, simple visuals work; if audio is muddy or speakers talk over each other, no graphics save it. The job is invisible craft — sync cameras, cut to whoever holds the idea, remove friction (long pauses, crosstalk, tech failures) without removing personality, then package with chapters and clips that bring new listeners to the full episode. Typical episode: 30–90 minutes video, plus audio-only feed and 3–10 short clips.

## When to use / not use
- **Use:** video podcasts, remote interviews (Riverside/Zencastr/Zoom-style), in-studio multicam conversations, founder/expert interviews, panel discussions.
- **Use:** turning one recording into full episode + audio feed + audiograms/vertical clips + transcript/show notes.
- **Not use:** solo talking-to-camera vlog → `youtube-vlog`; commenting over someone else's content → `reaction-and-commentary`; cutting a stream VOD → `live-stream-highlights`; teaching with slides/screen → `tutorial-and-online-course`; narrative documentary interview → `documentary`.

## Inputs to ask for
1. Recording setup: cameras per speaker, separate audio tracks or mixed, remote platform, sample rates (48 kHz video standard).
2. Guest name/title spelling, topics/questions list, must-keep and must-cut moments (off-record, legal, sponsor).
3. Target length, platforms (YouTube, Spotify/Apple audio, clips), release schedule, intro/outro assets and music rights.
4. Visual style: wide + singles, split-screen remote, virtual background, lower-third and branding assets.
5. Caption/transcript language, chapter topics, clip goals (how many, vertical/horizontal, captioned).
6. Consent/release confirmed for guest recording and clip reuse, especially for remote guests.

## Workflow (start to finish)
1. **Goal:** one-line episode promise ("how X built Y with no funding") and the 3–5 moments clips will come from.
2. **Script/plan:** question arc with cold-open quote chosen in advance; prepare intro script, sponsor reads, outro CTA; agree off-record signals.
3. **Shooting/recording guide:** separate track per speaker, headphones always (echo is unfixable), local recording on remote platforms, 48 kHz WAV; cameras at eye level, key light, clean background; clap/flash sync point; record 30 s room tone; backup recorder running.
4. **Footage organization:** `01_raw_video/ 02_raw_audio/ 03_graphics/ 04_clips/ 05_exports/`; keep original filenames from the platform plus speaker labels; back up before editing.
5. **Sync and rough cut:** sync by waveform/timecode, build multicam, lay full conversation, cut tech failures and false starts; mark clip candidates and chapter points with markers while listening.
6. **Fine cut/pacing:** tighten pauses (see Pacing), cut to listener reactions, remove repeated points; never reorder answers to change meaning.
7. **B-roll/visuals:** guest photos, product/site screen grabs, charts, quote cards — cover cuts and illustrate claims; credit sources on screen.
8. **Color:** match cameras/remote feeds, natural skin, consistent background exposure across speakers.
9. **Audio:** per-speaker cleanup, leveling, de-noise, final loudness per platform (see Audio).
10. **Captions/text:** corrected SRT + transcript, speaker labels where needed, lower thirds, chapter titles.
11. **Thumbnail/title:** guest face + topic promise; title with searchable keywords, not only a clever quote.
12. **Export:** full video, audio-only MP3/WAV, 3–10 clips (vertical + audiogram), thumbnail; QC sync at start/middle/end.
13. **Upload/delivery checklist:** YouTube chapters/timestamps, podcast host upload with show notes and links, transcript, pinned comment, clip schedule over 5–7 days, guest share kit (clips + thumbnail + links).

### Episode structure template (45–75 min)
| Block | Timing | Job |
|---|---|---|
| Cold open quote | 0:00–0:40 | Tension or best insight |
| Intro + guest credibility | 0:40–2:00 | Why listen to this person |
| Origin/context | 2–12 min | Story setup, first chapter |
| Core topics | 12–50 min | 3–5 chapters, clip moments |
| Rapid/personal segment | 50–65 min | Personality, shareable answers |
| Closing advice + CTA | Final 3 min | One takeaway, where to follow guest |
- Mark clip candidates during the rough cut; re-finding them later costs more than the edit.
- If a topic runs long, move it to a bonus clip rather than bloating the episode.

## Pacing and cut rules
- Cold open: strongest 15–40 s quote or tension, then intro ≤20 s. No 2-minute biography before the guest speaks.
- Pauses: keep natural thinking pauses (0.3–0.8 s); tighten dead air over ~1.5 s; keep the pause before a punchline or emotional answer.
- Cut on ideas, not every sentence: stay on the speaker for the point, cut to listener reaction for emphasis (nods, surprise), back before the next point. Constant switching every 2 s feels frantic.
- Crosstalk: keep the clearer/more important line, duck or cut the other; if both matter, let one finish and note the interruption honestly.
- Remote lag: trim the 0.5–1 s network gap before answers so conversation feels present, without making speakers sound interrupted.
- Chapter every 5–12 minutes in long episodes; each chapter title is a searchable claim or question.
- Sponsor/ad reads at natural breaks (often ~15–25 min and near the end), clearly separated; don't bury the best moment after a mid-roll with no tease before it.
- Clips: self-contained 30–90 s, hook in first 2 s, one idea, end on the payoff line — no "as I said earlier" without context.

## Color
- Match skin tones and white balance between studio cameras and remote webcams before any look; remote guests often arrive overexposed or green from room lighting.
- Gentle contrast/saturation; backgrounds slightly darker than faces so speakers pop on a phone.
- Fix, don't stylize: heavy grades on talking heads look like a filter and date quickly. See [audio-and-color-basics.md](../../../shared/references/audio-and-color-basics.md).

## Audio, music and SFX
- Per-speaker chain: high-pass 70–90 Hz, de-noise/de-reverb lightly, compression 2:1–3:1, de-ess, level-match speakers within ~1 LU of each other.
- Loudness: YouTube video −14 LUFS; podcast audio −16 LUFS stereo / −19 LUFS mono (Apple/Spotify practice), true peak ≤−1 dBTP (−2 dBTP safer for MP3 encoding).
- Remote audio problems: echo (no headphones) — gate/duck the echoing track; dropouts — patch from backup/local track; drift on long recordings — re-sync every 15–20 min or stretch by the measured offset.
- Music: licensed intro/outro sting only, ducked fast; no music bed under conversation. SFX essentially none except segment transitions.
- Mouth clicks, keyboard, notifications: cut or repair; a clean transcript pass finds most of them.

### Show-notes and transcript package
- 100–200 word episode summary with searchable names/topics, written for humans first.
- Timestamped chapters copied from the edit markers — same titles on YouTube and podcast apps.
- Guest links, book/product links with affiliate disclosure where required.
- Transcript with speaker labels, corrected names, and paragraph breaks every 3–5 lines.
- Quote cards: 3–5 exact quotes checked against audio, never paraphrased inside quotation marks.

## Captions and text
- Corrected SRT for the full episode (names, companies, technical terms are where auto-captions fail); speaker labels when voices are similar or off-screen.
- Transcript doubles as show notes/SEO and clip-finding text; include timestamps.
- Clips/audiograms: burned-in word-by-word or phrase captions, speaker name on first line, safe zones for platform UI.
- Lower thirds: name + role on first appearance and after long breaks; quote cards for key claims with attribution.

## Thumbnail and title
- Guest face large, host smaller or absent; 2–4 word topic text maximum; expression that matches the episode's tension, not a fake shock face.
- Title: searchable topic + specific promise ("Building a $1M Business With No Ads — Guest Name"); curiosity without misquoting the guest.
- 1280×720, ≤2 MB, readable at phone size; consistent series template so subscribers recognize the show, varied color/photo per episode.
- Clip thumbnails/titles stand alone: a viewer who never sees the full episode must understand the clip's promise.

## Export presets
| Deliverable | Spec |
|---|---|
| YouTube episode | 1920×1080 (2560×1440 upscale optional), H.264 CRF 18, AAC 320 kbps, −14 LUFS |
| Podcast audio | MP3 128–192 kbps stereo (96 kbps mono speech), −16 LUFS stereo, ID3 title/artwork |
| Vertical clip | 1080×1920, burned-in captions, speakers stacked or active-speaker crop |
| Audiogram | 1080×1080 or 1080×1920, waveform + captions + episode artwork |
Full table: [export-presets.md](../../../shared/references/export-presets.md).

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)
- **Premiere Pro:** multicam sequences with audio-follow cuts, text-based editing for pause/filler removal, Essential Sound dialogue leveling, auto-ducking for stings.
- **DaVinci Resolve:** multicam clip sync by waveform, Fairlight per-speaker buses and noise reduction, subtitle track export to SRT.
- **CapCut desktop:** fast clip cutdowns and word captions from the finished episode; not ideal for 90-minute multicam masters.
- Remote platforms (Riverside/Zencastr etc.): always download separate local tracks, never edit the compressed mixed call recording if locals exist.

## FFmpeg workflow
Sync-check, extract audio feed, normalize, cut clips, burn captions, build a simple audiogram:
```bash
ffmpeg -i episode.mp4 -vn -c:a libmp3lame -b:a 160k episode.mp3
python ../../../shared/scripts/loudness_normalize.py episode.mp4 episode_yt.mp4 --target -14 --tp -1
python ../../../shared/scripts/loudness_normalize.py episode.mp3 episode_pod.mp3 --target -16 --tp -2
ffmpeg -ss 00:24:10 -i episode.mp4 -t 55 -c:v libx264 -crf 18 -c:a aac -b:a 192k clip_raw.mp4
python ../../../shared/scripts/vertical_reframe.py clip_raw.mp4 clip_vertical.mp4 --mode stack
python ../../../shared/scripts/subtitle_burn.py clip_vertical.mp4 clip_captions.srt clip_final.mp4
ffmpeg -i clip_final.mp4 -filter_complex "[0:a]showwaves=s=1080x240:mode=cline[wave];[0:v][wave]overlay=0:H-h" -c:a copy audiogram.mp4
```
Verify A/V sync after every re-encode of long episodes; a 100 ms drift is noticeable on close-ups.

## Beginner / Creator / Professional
- **Beginner:** one camera or remote split-screen, separate audio tracks, template intro/lower thirds, chapters + SRT, two clips per episode.
- **Creator:** 3-camera studio or polished remote setup, clip pipeline (5–7 clips/week), guest share kit, retention review per chapter.
- **Professional:** producer + editor split, sound mix pass, legal/consent log, multi-language captions, sponsor reporting, archive of raw tracks for future clip mining.

### Guest and release QC
- Guest name, title, company spelled as they spell it; pronunciation checked in intro.
- Off-record, legal, and sponsor-sensitive sections confirmed removed with the host.
- Clip permissions and embargo date confirmed before clips are scheduled.
- Audio feed artwork, episode number, and explicit flag correct in podcast host.
- Guest share kit sent: links, 2–3 clips, thumbnail, suggested caption.

## Checklist
- [ ] Speakers synced start/middle/end; no echo, drift, or level jumps
- [ ] Cold open hooks; intro ≤20 s; chapters every 5–12 min from 0:00
- [ ] Pauses tightened, meaning unchanged, off-record material removed
- [ ] −14 LUFS video / −16 LUFS audio; true peak ≤−1 dBTP
- [ ] SRT + transcript corrected; lower thirds and credits accurate
- [ ] Thumbnail/title honest and searchable; guest name spelled correctly
- [ ] Clips self-contained and captioned; show notes, links, guest kit ready

## Common mistakes
- Editing the mixed call recording when separate local tracks exist.
- Music bed under conversation, or speakers at wildly different levels.
- Cutting every pause until guests sound robotic and rushed.
- Reordering answers or trimming qualifiers so a claim changes meaning.
- No chapters/transcript — long episodes become unsearchable and unskippable.
- Clips that need episode context, or captions with wrong names/terms.

## Example prompts
- "Use podcast-and-interview: sync these two camera angles and separate WAVs, tighten pauses, add chapters and SRT, export YouTube + MP3."
- "Cut five vertical clips with burned-in captions from this 70-minute interview; pick self-contained moments and title each one."
- "Clean this remote recording: level both speakers, remove echo and long gaps, normalize to −16 LUFS for podcast upload."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
