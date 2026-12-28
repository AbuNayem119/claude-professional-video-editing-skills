---
name: live-stream-highlights
description: "Turn livestream VODs into highlights, compilations and vertical clips: moment mining, chat context, donation/alert cleanup, retention pacing. Use for 'stream highlights', 'cut my VOD', 'Twitch/YouTube stream clips'. Not for gaming-video, podcast-and-interview, reaction-and-commentary, youtube-vlog, or challenge-and-entertainment."
---

# Live Stream Highlights Editing

## Overview
A stream is hours of live context; a highlights video is a standalone story for people who weren't there. The edit mines the VOD for moments (funny, impressive, emotional, controversial-but-safe), rebuilds the context each moment needs in seconds, removes live-only friction (starting-soon screens, tech breaks, donation reading, chat in-jokes with no payoff), and packages it so a cold viewer stays. One 3-hour stream typically yields one 10–20 minute highlights video plus 3–8 vertical clips.

## When to use / not use
- **Use:** Twitch/YouTube/Kick VOD highlights, stream compilations, best-of-the-week/month, IRL stream edits, charity/event stream recaps, clip compilations.
- **Use:** mining old VODs for Shorts/TikTok/Reels clips and channel trailers.
- **Not use:** editing planned gameplay capture (not a stream) → `gaming-video`; seated interview/podcast recording → `podcast-and-interview`; watching/reacting to content live as the format → `reaction-and-commentary` (highlights of it can start here, format rules live there); planned IRL vlog → `youtube-vlog`.

## Inputs to ask for
1. VOD source: platform, duration, download quality, separate tracks (mic/game/alerts/Discord) or baked mix, chat log/replay available?
2. Moment sources: viewer clips, timestamps from mods/community, chat-spike data, streamer memory.
3. Target: highlights length, number of vertical clips, upload channel (main vs clips/VOD channel).
4. Context rules: keep chat overlay? Donation/alert names shown? Sponsors, raids, collab guests and their consent.
5. Copyright risks in VOD: music played on stream, reacted videos, DMCA-muted sections.
6. Style references, profanity policy, topics/people to exclude, embargo or drama to avoid.

## Workflow (start to finish)
1. **Goal:** promise for a cold viewer ("the night chat broke the game") and the single best moment to open or close with.
2. **Script/plan:** segment list from moment log, each with needed context (who, what rule, what stakes) in one line; order by escalation, not stream chronology, unless the story is chronological.
3. **Shooting/streaming guide (for future streams):** record locally in OBS at higher quality than the stream, separate audio tracks, marker hotkey or `!clip` command, stream-deck timestamp notes, music on a separate track that can be muted in the VOD, starting-soon/BRB scenes kept short.
4. **Footage organization:** download VOD before it expires (Twitch VODs are time-limited), folders `01_vod/ 02_clips/ 03_chat/ 04_graphics/ 05_exports/`; keep chat log beside the VOD.
5. **Moment mining:** scan viewer clips first, then chat spikes/emote floods, then 2–4× skim; log `timecode — moment — context needed — rating`.
6. **Rough cut:** moments with minimal context bridges (title card, 3 s setup line, zoom on relevant chat message); remove breaks, queue time, tech fixes.
7. **Fine cut/pacing:** tighten to punchline/reaction, add zooms/captions/SFX sparingly, mini-hook each segment.
8. **B-roll/visuals:** chat screenshots, score/stat cards, guest intro cards, map/recap graphics; blur private info (donor emails, whispers, addresses).
9. **Color:** fix stream compression artifacts as far as possible; match facecam across segments/days in compilations.
10. **Audio:** level mic vs game vs alerts; remove/replace copyrighted music sections; final −14 LUFS.
11. **Captions/text:** burned-in for clips, SRT for long-form, context captions ("chat bet 10k points he would fail").
12. **Thumbnail/title:** moment + face + stakes; never reuse the stream title verbatim ("fun stream!! part 4" means nothing to cold viewers).
13. **Export:** highlights master, vertical clips, optional VOD-channel archive; QC muted sections and sync.
14. **Upload/delivery checklist:** chapters per segment, description links to full VOD/timestamp and guests, pinned comment, end screen, clip posting schedule, credit mods/clippers.

### Moment-mining priority order
| Source | Signal strength | Notes |
|---|---|---|
| Viewer clips with high views | Highest | Pre-validated by audience |
| Chat spike / emote flood | High | Check what chat reacted to |
| Mod/streamer timestamps | Medium | Reliable but biased to planned bits |
| Donation/raid moments | Medium | Only if reaction is content |
| 2–4x skim finds | Lowest | Fills gaps, verify by watching |
- Mine clips and chat data before scrubbing raw VOD; scrubbing first wastes hours.
- Keep a rejects list with reasons so compilation editors don't re-review dead moments.
- For weekly series, cap mining time (e.g. 45 min per stream) or the pipeline collapses.

## Pacing and cut rules
- Hook in 3–5 s with the best/funniest moment or its setup; no "welcome to the stream" intro, no starting-soon screen.
- Context budget: ≤5–10 s setup per moment. If a moment needs 60 s of explanation, use a title card/voiceover line or drop the moment.
- Segment length 30 s–3 min; cut on reaction peak, not after chat discussion dies down. Hold the laugh/reaction 0.5–1 s, then move.
- Escalate: good → better → best last, or best first as hook then rebuild. Flat chronological order loses cold viewers by minute three.
- Chat on screen only when chat is the joke/context; zoom/highlight the relevant message, remove unreadable chat walls.
- Alerts/donations: keep only if the reaction is the content; cut routine thank-yous, follow alerts, and sub trains unless they change the story.
- Breaks/tech issues: compress to a 2–3 s gag ("40 minutes later…") or remove entirely.
- Compilations across days: date/context cards between segments so outfit/game changes don't confuse.

## Color
- VODs are compressed: mild sharpening/contrast, avoid heavy saturation that amplifies artifacting; upscale exports (1440p) help YouTube allocate bitrate.
- Match facecam exposure/white balance across segments and days; fix green/blue LED color casts on skin.
- Keep game/HUD colors accurate; don't grade away readability. See [audio-and-color-basics.md](../../../shared/references/audio-and-color-basics.md).

## Audio, music and SFX
- Typical VOD mix problems: mic too quiet vs game, alert sounds clipping, Discord guests uneven, music baked in. Separate local tracks fix most; baked mixes need ducking/leveling compromises.
- Copyright: music played on stream (even "stream-safe" playlists gone wrong), reacted content, and game radio can claim/mute the upload — mute, replace with licensed music, or cut those moments; check platform muted-section reports before editing around them.
- Level voices first, game −10 to −18 dB under speech, alerts tamed with limiting; final −14 LUFS, true peak ≤−1 dBTP.
- SFX/memes: match channel style, quieter than voice; don't add fake chat/alert sounds.

### Context-card templates
- "Earlier: chat voted for the hardest difficulty" — one line, 2–3 s, before the moment.
- "This boss took 47 attempts" — numbers create stakes faster than narration.
- Guest/collab card: name, channel, why they're here, shown once per video.
- Bet/prediction card: what chat predicted, updated when the result lands.
- Keep cards in series style; random fonts make compilations feel stitched together.

## Captions and text
- Vertical clips: burned-in captions, speaker/context labels, safe zones; hook text in first frame ("chat made him delete the save").
- Long-form: corrected SRT; context captions for in-jokes, bets, rules, guest names — cold viewers lack live context.
- Blur/redact: donor real names/emails, private messages, addresses, doxxing in chat screenshots. When in doubt, crop chat out.

## Thumbnail and title
- Title is a new promise, not the stream title: stakes + outcome tease + game/topic keyword for search.
- Thumbnail: face reaction + the moment's object/result + 2–3 words; readable at phone size; consistent series look for weekly highlights.
- Don't thumbnail a moment that isn't in the video, and don't spoil the best payoff fully — tease it.
- 1280×720, ≤2 MB; variants for Test & Compare where available.

## Export presets
| Deliverable | Spec |
|---|---|
| Highlights (YouTube) | 1920×1080 or 2560×1440 upscale, 60 fps if source, H.264 CRF 17–19, AAC 320 kbps, −14 LUFS |
| Vertical clips | 1080×1920, facecam stacked or active crop, burned-in captions, 30–90 s |
| Compilation archive | Same as highlights; keep moment log with project |
Full table: [export-presets.md](../../../shared/references/export-presets.md).

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)
- **Premiere Pro:** markers from clip timestamps, multicam if local recording exists, text-based editing to find quotable lines in transcript.
- **DaVinci Resolve:** Cut page fast assembly from a moment bin, Fairlight leveling for baked mixes, subtitle export.
- **CapCut:** fastest vertical clips with auto-captions from exported moments; verify fps/bitrate on export.
- Tools: platform clip pages, chat-replay downloaders, and VOD chat analyzers find spikes faster than scrubbing — verify each candidate by watching it.

## FFmpeg workflow
Extract moments by timestamp, stack facecam, reframe, normalize, burn captions:
```bash
ffmpeg -ss 01:23:45 -i vod.mp4 -t 75 -c:v libx264 -crf 18 -c:a aac -b:a 320k moment_01.mp4
ffmpeg -i vod.mp4 -af silencedetect=noise=-40dB:d=2 -f null - 2>breaks.log
python ../../../shared/scripts/vertical_reframe.py moment_01.mp4 clip01_vertical.mp4 --mode stack
python ../../../shared/scripts/subtitle_burn.py clip01_vertical.mp4 clip01.srt clip01_final.mp4
python ../../../shared/scripts/loudness_normalize.py highlights.mp4 final.mp4 --target -14 --tp -1
python ../../../shared/scripts/thumbnail_extract.py final.mp4 --at 00:00:08 --out thumb.jpg
ffmpeg -i final.mp4 -vf scale=2560:1440:flags=lanczos -c:v libx264 -crf 18 -preset slow -c:a aac -b:a 320k upload.mp4
```
Use stream-copy (`-c copy`) only for rough extraction; re-encode final cuts to avoid keyframe-accurate trim errors.

## Beginner / Creator / Professional
- **Beginner:** viewer clips + timestamps, one highlights video per stream, template context cards, captions on clips.
- **Creator:** local OBS recording with separate tracks, mod timestamp system, weekly highlights + daily clips, retention review per segment.
- **Professional:** dedicated editor/clipper team, moment database across VODs, rights/consent log for guests and music, multi-platform clip variants, archive before VOD expiry.

### Rights and privacy QC
- Every music/reacted segment decision logged: kept, muted, replaced, or cut.
- Donor names, whisper content, and personal details blurred or cropped.
- Collab guests credited with links; their own clips not reused without agreement.
- Platform muted-section/copyright report checked after upload, not just before.
- Raw VOD downloaded and archived before expiry date.

## Checklist
- [ ] Hook in 5 s; every moment understandable by a cold viewer
- [ ] No starting-soon/BRB/tech-break dead time; alerts only when they're content
- [ ] Copyrighted music/reacted sections muted, replaced, or cut; muted-section report checked
- [ ] Private info blurred (donors, whispers, addresses); guests credited/consented
- [ ] Voice clear, −14 LUFS; captions/context text accurate
- [ ] New title/thumbnail promise; chapters, VOD link, pinned comment ready
- [ ] VOD and project archived before platform expiry

## Common mistakes
- Uploading near-raw VOD chunks and calling them highlights.
- Keeping live context (donation reads, chat in-jokes) that cold viewers can't follow.
- Chronological flat order with the best moment buried at minute 18.
- Leaving copyrighted stream music in → claims/mutes on the highlights video.
- Chat overlay covering gameplay/HUD for the whole edit.
- Reusing the stream title/thumbnail for a cold audience.

## Example prompts
- "Use live-stream-highlights: mine this 3-hour VOD using these clip timestamps, cut a 12-minute highlights video, best moment last."
- "Make six vertical clips from this stream with context captions and facecam stacked; flag any copyrighted-music sections."
- "Weekly compilation: combine the top moments from these four VODs with date cards and chapters, export 1440p60."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
