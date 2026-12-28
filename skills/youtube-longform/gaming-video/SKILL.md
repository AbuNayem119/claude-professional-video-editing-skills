---
name: gaming-video
description: "Edit gaming videos: gameplay, montages, funny moments, facecam lets-plays and esports clips with readable HUD and copyright-safe audio. Use for 'edit gameplay', 'gaming montage', 'funny moments', 'facecam video'. Not for live-stream-highlights, youtube-vlog, challenge-and-entertainment, reaction-and-commentary, or tutorial-and-online-course."
---

# Gaming Video Editing

## Overview
Gaming edits live on energy and clarity: viewers must always know what happened, why it was impressive or funny, and what comes next. Cut travel, menus, loading, and dead time ruthlessly; keep reactions; make gameplay readable at phone size. The creator's voice and face carry personality, the gameplay carries proof — neither may bury the other. Typical outputs: 8–15 minute long-form, 30–90 s montages/clips, and vertical cutdowns from the same session.

## When to use / not use
- **Use:** gameplay videos, kill/skill montages, funny-moments compilations, facecam let's-plays, challenge runs inside a game, esports match edits, vertical gaming clips.
- **Use:** rescuing raw capture/VOD material into structured long-form with chapters (for pure stream VOD work, see below).
- **Not use:** highlights whose source/format is a livestream with chat/donations → `live-stream-highlights`; real-life challenge format → `challenge-and-entertainment`; step-by-step guide → `tutorial-and-online-course`; reacting to trailers/other creators → `reaction-and-commentary`; IRL vlog → `youtube-vlog`.

## Inputs to ask for
1. Capture: game, resolution/fps (60 preferred), bitrate, separate tracks (game / voice / facecam / Discord) or baked mix?
2. Format and target: montage, funny moments, full match, let's-play episode; length and platform(s).
3. Best moments/timestamps if known; what the title promises ("only pistols", "world record attempt").
4. Music: licensed/royalty-free tracks, or montage song with rights cleared? In-game music/radio on or off during capture?
5. Channel style: facecam position/size, caption/meme style, branding, profanity policy, sponsor segment.
6. Game's content policy checked (some publishers restrict monetized footage/music)?

## Workflow (start to finish)
1. **Goal:** one-line promise and the single best moment; structure escalates toward it or teases it honestly in the hook.
2. **Script/plan:** for challenge/let's-play, plan the rule, stakes, and episode arc before recording; for montages, pick track and moment list first.
3. **Shooting/capture guide:** capture 1080p60/1440p60 at high bitrate (NVENC/OBS), separate audio tracks, facecam 1080p with good light, in-game music/radio OFF, streamer mode on, notifications silenced, HUD scale readable, record a sync clap; keep 10 s handles before/after big moments.
4. **Footage organization:** `01_capture/ 02_facecam/ 03_voice/ 04_music_sfx/ 05_exports/`; log moments `timecode — label — rating 1–5` while scanning at 2×.
5. **Rough cut:** moments in escalating order (good → better → best last, or best teased first then earned), menus/loading/looting removed.
6. **Fine cut/pacing:** beat/kill-synced cuts, zooms, freeze frames, replays — timed to the joke or play, never covering the action (see Pacing).
7. **B-roll/visuals:** map/scoreboard inserts, item/stat cards, chat or comment screenshots (with permission), meme inserts sparingly.
8. **Color:** fix capture range/exposure, facecam match; games arrive graded.
9. **Audio:** voice forward, game supporting, music ducked, peaks limited; copyright check on every track including in-game audio.
10. **Captions/text:** burned-in for clips, SRT for long-form, on-screen rules/scores.
11. **Thumbnail/title:** game moment + face + 2–3 words; promise matches footage.
12. **Export:** long-form 1080p60/1440p60, vertical clips, montage master; QC HUD readability on a phone.
13. **Upload/delivery checklist:** chapters per match/segment, description credits (game, music licenses), pinned comment, end screen to related video, clip schedule.

### Moment rating system for the log
| Rating | Meaning | Placement |
|---|---|---|
| 5 | Best moment of session | Hook tease or finale |
| 4 | Strong kill/fail/reaction | Segment peaks |
| 3 | Solid, funny, or informative | Body of video |
| 2 | Filler with context value | Only if pacing needs it |
| 1 | Menus, travel, repeats | Cut |
- Log rating plus one-line label while scanning; sorting by rating builds the structure for you.
- A 12-minute video needs roughly 15–30 rated moments; if you have 6, make a shorter video.
- Save one rating-4 moment for after the mid-roll so the back half doesn't sag.

## Pacing and cut rules
- Hook in 3 s: the clutch, the fail, or the question ("can I win with only…?"). No channel intro before gameplay.
- Montage: cuts on beats/kills, 1–4 s shots; speed-ramp boring movement (200–400%), slow-mo (25–50%) only the decisive frame, then back to real time.
- Funny moments: setup → beat of silence → punchline → reaction hold 0.5–1 s → cut. Don't explain the joke; don't repeat it three times.
- Facecam layout: corner opposite key HUD, roughly 15–25% of frame width for long-form; enlarge (30–40% or full-screen cut) for big reactions, shrink/hide for pure gameplay montages. Never cover crosshair, kill feed, health, or minimap.
- Vertical reframe: stack facecam over center-cropped gameplay or use blurred-fill; reposition so HUD elements that matter stay visible — a crop that removes the point of the clip is a failed clip.
- Replays: once, clearly a replay, with zoom/angle emphasis; ordinary moments don't earn replays.
- Long-form: mini-hook at each segment/match start to survive mid-roll drop-off; chapters per segment.
- Dead time budget: menus/loading/looting/travel only if comedic, strategic, or under ~3 s as a transition.

## Color
- Games arrive graded; correct capture issues only: washed-out or crushed image usually means limited-vs-full RGB range mismatch — fix range first, then exposure.
- Mild saturation/contrast for feed pop; keep HUD text crisp; avoid filters/LUTs that hide enemies, loot rarity colors, or damage indicators.
- Facecam: match exposure/white balance so the creator doesn't look ill next to saturated gameplay; background light separation helps at small size. See [audio-and-color-basics.md](../../../shared/references/audio-and-color-basics.md).

## Audio, music and SFX
- Balance: voice loudest; game audio −10 to −18 dB under voice during talk, up during pure action; teammates/Discord leveled and consented.
- Copyright: in-game music, radio stations, licensed songs in cutscenes, and other players' music can trigger claims/mutes — capture with music off or replace/mute those sections; check the publisher's video/streaming policy.
- Montage music: licensed/royalty-free only, license logged; cut gameplay to phrases/drops, duck or dip at voice lines.
- SFX/memes: recognizable, short, quieter than voice; one style per channel; overuse dates the video and annoys.
- Final −14 LUFS, true peak ≤−1 dBTP; limiter on gunfire/explosions so peaks don't force the whole video quiet.

### On-screen information hierarchy
- Challenge rules stay on screen for the first segment, then shrink to a corner reminder.
- Score/kill counters update immediately after the event they count — late counters confuse.
- Player/enemy names only when identity matters (rival, teammate, streamer lobby).
- Damage numbers and HUD already on screen: don't duplicate them with graphics.
- Patch/version note in description if gameplay balance changed since recording.

## Captions and text
- Shorts/clips: burned-in captions, big, safe zones, punch words highlighted; check game terms, usernames, and callouts spelling.
- Long-form: corrected SRT upload; on-screen text for challenge rules, scores, player names, and timestamps of records.
- Meme text: one font/style per channel, readable in under a second, never over the crosshair/action.

## Thumbnail and title
- One readable game moment (character, boss, explosion, score) + face reaction + 2–3 words max; contrast against the game's usual palette so it stands out in search.
- Title states the feat/rule/stakes with the game name for search ("Winning With Only a Pistol in [Game]"); no fake "world record" claims.
- 1280×720, ≤2 MB, test at phone-feed size; avoid tiny HUD screenshots as thumbnails.
- Prepare variants (face vs no face, text change) for Test & Compare where available.

## Export presets
| Deliverable | Spec |
|---|---|
| YouTube gameplay | 2560×1440 or 1920×1080, 60 fps if captured, H.264 CRF 17–19 / 24–45 Mbps, AAC 320 kbps, −14 LUFS |
| Vertical clip | 1080×1920, facecam stacked, burned-in captions, ≤60–90 s |
| Montage | Match capture fps, top-of-range bitrate for high motion |
High motion needs bitrate: [export-presets.md](../../../shared/references/export-presets.md); recipes: [ffmpeg-recipes.md](../../../shared/references/ffmpeg-recipes.md).

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)
- **Premiere Pro:** multicam facecam/gameplay, auto-ducking, caption styles, speed-ramp keyframes; nest facecam layout presets per format.
- **DaVinci Resolve:** Fairlight limiting for gunfire peaks, Fusion zooms/replays, Cut page for moment assembly.
- **CapCut desktop/mobile:** fastest vertical clips, auto-captions, meme templates; verify 60 fps export is preserved.
- OBS/capture: separate tracks via multi-track recording saves the edit; a baked mix limits every later fix.

## FFmpeg workflow
Trim moments, stack facecam, reframe vertical, normalize, extract thumbnail:
```bash
ffmpeg -ss 00:41:20 -i capture.mp4 -t 38 -c:v libx264 -crf 18 -r 60 -c:a aac -b:a 320k moment1.mp4
ffmpeg -i gameplay.mp4 -i facecam.mp4 -filter_complex "[1:v]scale=480:-1[fc];[0:v][fc]overlay=W-w-24:H-h-24" -c:a copy stacked.mp4
python ../../../shared/scripts/vertical_reframe.py stacked.mp4 clip_vertical.mp4 --mode stack
python ../../../shared/scripts/loudness_normalize.py longform.mp4 final.mp4 --target -14 --tp -1
python ../../../shared/scripts/subtitle_burn.py clip_vertical.mp4 clip.srt clip_final.mp4
python ../../../shared/scripts/thumbnail_extract.py final.mp4 --at 00:07:15 --out thumb.jpg
ffmpeg -i final.mp4 -vf scale=2560:1440:flags=lanczos -c:v libx264 -crf 18 -preset slow -c:a aac -b:a 320k upload_1440p60.mp4
```
Keep frame rate constant (CFR) — variable-fps capture causes sync drift; convert first if audio slides.

## Beginner / Creator / Professional
- **Beginner:** single capture with facecam overlay, music off in game, moment log, jump cuts, Audio Library music, chapters.
- **Creator:** separate tracks, layout presets, caption/meme system, clip pipeline from every session, retention review per segment.
- **Professional:** editor + thumbnail designer, licensed music log, publisher-policy compliance, multi-platform versions, archive of raw capture for compilations.

### Capture-quality QC
- No dropped-frame stutter in big fights; frame rate constant through export.
- Facecam sync checked on a loud reaction near start and end.
- Discord/teammate voices consented and leveled; private conversation removed.
- Streamer-mode protections intact: no IPs, friend requests, or private messages shown.
- Description credits game, music licenses, and any clip contributors.

## Checklist
- [ ] Hook in 3 s; best moment teased or saved last honestly
- [ ] Gameplay readable on phone; facecam never covers HUD/crosshair/action
- [ ] Voice clear; game/music balanced; no copyright-risk audio (incl. in-game)
- [ ] Captions accurate for game terms/names; jokes land without explanation
- [ ] Correct color range; 60 fps preserved; −14 LUFS, peak ≤−1 dBTP
- [ ] Thumbnail/title promise matches footage; chapters and credits written

## Common mistakes
- Uploading raw VOD/capture chunks with menus, loading, and dead time.
- Game/music audio drowning the creator's voice.
- Vertical crop that removes HUD, kill feed, and the point of the clip.
- Meme SFX on every cut; replays of ordinary moments; slow-mo everywhere.
- In-game radio/licensed music left on → claim, mute, or blocked video.
- Facecam covering the minimap/health bar for the entire video.

- Export one phone-size preview and watch it fully before scheduling the upload.
- Archive the project, moment/source log, and license notes together.

## Example prompts
- "Use gaming-video: cut this 2-hour capture into a 10-minute funny-moments video, best clutch last, chapters included."
- "Make five vertical clips from these timestamps with facecam stacked on top and captions burned in."
- "Montage edit: sync these kills to the licensed track, speed-ramp the travel, export 1440p60 at −14 LUFS."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
