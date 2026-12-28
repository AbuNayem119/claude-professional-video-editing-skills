---
name: audio-and-sound-design
description: Record, clean, mix, and master video audio — dialogue clarity, noise reduction, music ducking, SFX, and loudness (LUFS). Use when the user asks "my audio sounds bad/echoey", "how loud should my video be", "mix music under voice", or "add sound effects". Not for music rights (use copyright-and-music-licensing) or captions (use captions-and-subtitles).
---

# Audio and Sound Design

## Overview

Audio is half the video and most of the perceived quality. Viewers tolerate a soft image; they leave over echo, hiss, or dialogue buried under music. The chain is simple: record close and clean, edit dialogue first, then music, then SFX, then master loudness to platform spec. This skill covers the full chain for creators and small productions, with numbers you can measure instead of guessing.

## When to use / not use

- **Use:** echoey/noisy dialogue, inconsistent levels between clips, music too loud/quiet, loudness for YouTube/TikTok/broadcast, SFX selection and placement, podcast-style audio in video.
- **Use:** choosing mics and recording setup for video.
- **Not:** whether you may legally use a song (copyright-and-music-licensing), caption timing (captions-and-subtitles), AI voice generation specifics (ai-video-editing).

## Inputs to ask for

1. Source: camera mic, lav, shotgun, USB mic, phone? Room type (bare walls = echo).
2. Problem heard: echo, hiss, hum, wind, clipping, levels jumping, music masking voice.
3. Platform/delivery loudness spec (online −14 LUFS default; broadcast/client may differ).
4. Music/SFX assets available and their license status.
5. Editor (Premiere, Resolve/Fairlight, CapCut) or FFmpeg-only.

## Workflow (start to finish)

1. **Goal + spec.** Online: −14 LUFS integrated, true peak ≤ −1 dBTP. TikTok/Reels similar; broadcast often −23 LUFS (EBU R128) or −24 LKFS (ATSC). Confirm before mastering.
2. **Script/plan.** Mark lines needing pristine audio (hook, CTA, sponsor read); plan music cues and silent beats.
3. **Shooting/recording guide.** Mic 15–30 cm from mouth (lav at chest, shotgun just out of frame). Record 10 s room tone. Set gain so peaks hit −12 to −6 dBFS, never 0. Clap for sync. Headphones on — monitor what is actually recording.
4. **Footage organization.** Separate dialogue, music, SFX tracks/buses from the start; label clips; keep raw audio untouched, process copies.
5. **Rough cut dialogue.** Assemble story with dialogue only. Fix sync (waveform align external audio), remove clicks, coughs, long breaths.
6. **Fine cut/pacing.** Tighten pauses (keep natural breaths at phrase ends); J/L-cuts smooth scene changes; room tone fills gaps so cuts don't sound like holes.
7. **Dialogue cleanup chain.** High-pass 70–90 Hz → noise reduction (gentle; artifacts worse than hiss) → de-ess if harsh → EQ (cut mud 200–400 Hz, presence +2–3 dB around 3–5 kHz) → compression 2:1–4:1, 3–6 dB gain reduction → limiter ceiling −1 dBTP.
8. **B-roll audio.** Natural sound under B-roll at low level sells reality; mute camera audio that adds only noise.
9. **Music.** Choose licensed track; edit to structure (intro/build/drop/outro via cuts on beats); duck under dialogue automatically (sidechain) or keyframe: music bed typically −18 to −28 dB below dialogue peaks.
10. **SFX / sound design.** Whooshes on transitions, pops on graphics, risers before reveals, impacts on payoffs. Layer 2–3 sounds max; keep SFX 6–12 dB below dialogue unless the SFX is the point.
11. **Color/captions/text sync.** SFX hits align to visual events within 1–2 frames; caption timing from final dialogue edit.
12. **Thumbnail/title.** No audio, but the title promise sets tone: comedy mix ≠ documentary mix.
13. **Master + export.** Loudness-normalize to spec, true-peak limit, export AAC 256–320 kbps (or WAV for masters). Measure the exported file, not just the timeline.
14. **Upload/delivery checklist.** Listen on phone speaker and earbuds; dialogue intelligible at low volume; no clipping, hum, or sudden jumps.

## Pacing and cut rules

- Audio cuts hide better than video cuts: cut dialogue on breaths/word boundaries, add 5–10 ms crossfades to kill clicks.
- Music edits on beats/bars; a cut mid-bar feels like a mistake even to non-musicians.
- Silence before a reveal (0.3–0.5 s) is sound design; use it deliberately.
- Keep dialogue pace: remove pauses >0.7 s in energetic content, keep them in emotional content.
- SFX density matches visual density; constant whooshes train viewers to ignore them.

## Color

- Mix and grade together in review: warm grade + thin audio (or vice versa) feels unfinished.
- Dark/moody grades pair with lower music energy and more ambience; bright commercial grades with punchy, compressed audio.
- No technical interaction — but final QC checks picture and sound in one pass.

## Audio, music and SFX

- **Levels cheat sheet:** dialogue peaks −6 to −3 dBFS pre-master; music bed −25 dBFS-ish under speech, −12 dBFS in music-only sections; SFX peaks −18 to −12 dBFS.
- **Loudness:** −14 LUFS integrated online; short-form often −12 to −14; never chase 0 dBFS — platforms turn loud videos down and yours will sound squashed.
- **Echo:** fix at recording (soft furnishings, closer mic); de-reverb plugins are a last resort and sound watery when pushed.
- **Noise reduction:** capture a noise print from room tone; reduce 6–10 dB, not 30. Slight hiss beats robotic artifacts.
- **Hum (50/60 Hz):** notch filter at hum frequency + harmonics; check cables/grounding next shoot.
- **Wind:** high-pass harder (120 Hz) + windscreen next time; some wind is unfixable — cover with music/B-roll or re-record line as voiceover.
- **Music licensing:** library/licensed only, log per video; see copyright-and-music-licensing.
- Deeper basics: [audio and color basics](../../../shared/references/audio-and-color-basics.md).

## Captions and text

- Captions come from the final dialogue mix; re-time after any audio edit.
- Note significant non-speech sounds in captions when relevant ([music], [door slams]) for accessibility.
- On-screen text hits (pop-in) should sync with their SFX within a frame or two.

## Thumbnail and title

- No direct audio role; but audio quality drives retention, which drives how far the thumbnail/title get to work.
- If the hook line is strong, consider it as thumbnail text — promise and sound reinforce each other.

## Export presets

| Delivery | Loudness | Audio codec |
|---|---|---|
| YouTube / social | −14 LUFS, ≤ −1 dBTP | AAC 320 kbps, 48 kHz |
| Shorts/Reels/TikTok | −14 to −12 LUFS | AAC 256–320 kbps |
| Podcast/video podcast | −16 LUFS stereo (−19 mono) | AAC/MP3 192 kbps+ |
| Broadcast EU | −23 LUFS (EBU R128) | Per spec, often WAV stems |
| Client master | Per brief | WAV 48 kHz/24-bit in MOV |

Sample rate 48 kHz for video (44.1 kHz is music-CD legacy; mixing rates causes drift). See [export presets](../../../shared/references/export-presets.md).

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** Essential Sound panel (Dialogue/Music/SFX tags, auto-ducking, loudness match), Loudness Radar meter, Audition round-trip for spectral cleanup.
- **DaVinci Resolve / Fairlight:** bus structure (Dialogue/Music/SFX → Master), built-in loudness metering, Voice Isolation (Studio) for noisy dialogue, ADR tools.
- **CapCut:** volume keyframes, noise reduction toggle, auto-ducking in some versions; check exported loudness externally — meters are basic.
- All: headphones for editing, phone speaker for final check; most viewers hear the phone version.

## FFmpeg workflow

Measure loudness, normalize in two passes, and clean dialogue from the CLI:

```bash
# Measure integrated loudness (first pass)
ffmpeg -i "video.mp4" -af "loudnorm=print_format=json" -f null -

# Normalize to -14 LUFS, -1 dBTP, keeping video untouched
ffmpeg -i "video.mp4" -af "loudnorm=I=-14:TP=-1:LRA=11" -c:v copy -c:a aac -b:a 320k "video_loud.mp4"

# Dialogue cleanup: high-pass + gentle noise reduction + compression
ffmpeg -i "voice.wav" -af "highpass=f=80,afftdn=nf=-25,acompressor=threshold=-18dB:ratio=3:attack=5:release=150" "voice_clean.wav"

# Duck music under voice with sidechain compression
ffmpeg -i "voice.wav" -i "music.wav" -filter_complex "[1:a][0:a]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=300[ducked];[0:a][ducked]amix=inputs=2:duration=first" "mix.wav"

# Extract audio for podcast version
ffmpeg -i "video.mp4" -vn -c:a libmp3lame -b:a 192k "episode.mp3"
```

Helper: [loudness_normalize.py](../../../shared/scripts/loudness_normalize.py) automates two-pass loudnorm. Recipes: [ffmpeg recipes](../../../shared/references/ffmpeg-recipes.md).

## Beginner / Creator / Professional

- **Beginner:** mic close, Essential Sound/CapCut cleanup, library music ducked, loudness preset export.
- **Creator:** consistent dialogue chain saved as preset, SFX library, music edited to structure, phone-speaker QC.
- **Professional:** bus mixing, stems delivery (dialogue/music/SFX separate), broadcast loudness specs, ADR, calibrated monitoring.

## Checklist

- [ ] Dialogue intelligible on phone speaker at low volume
- [ ] Peaks ≤ −1 dBTP; integrated loudness at spec (−14 LUFS online)
- [ ] Music ducks under speech; no masking of key lines
- [ ] No clicks, hum, or level jumps between clips
- [ ] Room tone fills edit gaps; breaths natural
- [ ] SFX synced to visuals and not overused
- [ ] Music/SFX licenses logged
- [ ] Export measured, not just timeline

## Common mistakes

- Music at the same level as dialogue ("it sounded fine on my speakers").
- Recording far from the mic in a bare room, then expecting plugins to fix echo.
- Normalizing peaks to 0 dBFS instead of loudness to LUFS.
- Noise reduction cranked until voices sound underwater.
- 44.1 kHz audio in a 48 kHz timeline drifting out of sync.
- Forgetting true-peak limiting; platform re-encode clips the audio.

## Example prompts

- "My voice echoes in my room recordings — fix it in post and tell me how to record better."
- "What LUFS and true peak for YouTube, TikTok, and a client broadcast master?"
- "Mix this music track under my voiceover with ducking in Premiere."
- "Build me a dialogue cleanup chain for Resolve Fairlight."
- "Which SFX should I add to this product video, and where exactly?"

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
