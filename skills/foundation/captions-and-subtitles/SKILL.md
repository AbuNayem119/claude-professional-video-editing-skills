---
name: captions-and-subtitles
description: Create accurate captions and subtitles — auto-caption cleanup, SRT/VTT timing, burned-in styles, translation, and accessibility. Use when the user asks "add captions/subtitles", "fix auto-captions", "make an SRT file", "translate my video", or "captions for TikTok/Reels". Not for animated title design (use motion-graphics-and-titles) or AI voice tools (use ai-video-editing).
---

# Captions and Subtitles

## Overview

Captions serve three audiences at once: muted scrollers (most social viewing starts silent), deaf/hard-of-hearing viewers, and search algorithms indexing your words. Subtitles translate; captions also describe sound. Done well, they raise retention and reach; done sloppily — wrong names, bad timing, text under platform UI — they cheapen the video. This skill covers workflow, timing rules, styling, and formats for every platform.

## When to use / not use

- **Use:** adding/fixing captions, SRT/VTT creation, burned-in short-form captions, multilingual subtitles, accessibility compliance, caption styling.
- **Not:** designing animated titles/lower thirds as graphics (motion-graphics-and-titles), generating AI narration (ai-video-editing).
- **Not:** translating a script before shooting — that's script-and-storyboard; here we subtitle finished audio.

## Inputs to ask for

1. Platform(s) and format: burned-in, sidecar SRT/VTT, or both?
2. Language(s) spoken and subtitle languages needed; dialect/register notes.
3. Script/transcript available? (Script = fastest accurate captions.)
4. Style: plain readable, word-by-word animated (short-form), brand font/colors.
5. Names, technical terms, numbers that auto-captions will mangle — get the spellings.

## Workflow (start to finish)

1. **Goal + format decision.** Long-form YouTube: upload SRT (searchable, translatable, toggleable). Short-form: burned-in (no toggle exists in feed). Client/accessibility: sidecar + burned-in review copy.
2. **Script/plan.** If scripting first, keep final script; captions then are timing, not transcription. Note on-screen text zones so captions don't collide.
3. **Shooting guide.** Speak clearly, one speaker at a time, avoid talking over music/SFX; spell names aloud once if unsure. Clean audio = accurate auto-captions.
4. **Footage organization.** Keep transcript, SRT versions, and translations in the project folder with language codes (`video.en.srt`, `video.es.srt`).
5. **Rough/fine cut lock.** Caption after picture lock; every later cut invalidates timings. If cuts continue, keep captions in the editor as a track that moves with edits.
6. **Transcribe.** Editor auto-captions (Premiere, Resolve Studio, CapCut) or Whisper locally. Expect 90–97% accuracy on clean speech, worse with accents/music/overlap.
7. **Correct.** Fix names, numbers, homophones (their/there), punctuation, speaker changes. Read every line — auto-caption errors in titles/claims damage credibility and can change meaning.
8. **Time and break lines.** 32–42 characters/line, max 2 lines, min display ~1 s (ideally ≥20 chars/sec reading speed), break at phrase boundaries, never split name/number from its unit.
9. **B-roll/color/audio check.** Captions must not cover faces, products, or lower thirds; white text needs stroke/shadow over bright scenes; re-check after grade.
10. **Style.** Font, size, position per platform safe zones (below). Word-by-word highlight for short-form; plain blocks for long-form/accessibility.
11. **Translate (if needed).** Translate meaning, not words; keep lines shorter (many languages run 15–30% longer than English); local reviewer for anything public/client.
12. **Thumbnail/title.** Captions don't appear there, but keyword-rich caption text supports the title's search terms.
13. **Export.** Sidecar SRT/VTT alongside video; burned-in version rendered from caption track. Name files with language codes.
14. **Upload/delivery checklist.** Upload SRT, set language, check platform auto-translate doesn't override yours, watch 60 s muted on a phone, verify no UI overlap.

## Pacing and cut rules

- Caption appears with the first word, disappears with the last; leading/lagging >0.3 s feels broken.
- Fast speech: shorten text (condense fillers) rather than flashing unreadable lines; verbatim matters for accessibility/legal, condensed is standard for social.
- Word-by-word captions: 1–3 words per chunk, highlight synced to speech; faster than ~3 chunks/sec becomes strobe.
- Pauses: clear captions during long silence/music so viewers know nobody is speaking; add [music] where relevant.
- Speaker changes: new caption block, dash or name label if speakers aren't visible.

## Color

- White text + black stroke (2–4 px at 1080p) or 60–80% opacity black box: readable over any grade.
- Highlight color for word-by-word: brand color with enough contrast on both dark and bright scenes; yellow/green highlights test best in feeds.
- Avoid red text (reads as error, poor contrast for color-blind viewers); never encode meaning by color alone.
- Check captions over the brightest and busiest frames, not average ones.

## Audio, music and SFX

- Caption significant sounds for accessibility: [door slams], [crowd cheers], [music fades]. Social burned-in captions usually skip these; sidecar accessibility tracks include them.
- Lyrics: caption them if music is featured and rights allow; note [instrumental] otherwise.
- Clean dialogue mix (audio-and-sound-design) improves both auto-caption accuracy and human comprehension.
- SFX-synced text pops are graphics, not captions — keep caption track purely speech/sound.

## Captions and text

- **Safe zones (vertical 1080×1920):** keep captions above bottom ~320 px (platform caption/UI zone), away from right ~120 px (action buttons), below top ~140 px. Center-lower third is safest.
- **Safe zones (16:9):** bottom 8–10% margin; avoid lower-third collision by moving captions up when graphics appear.
- **Sizes:** burned-in short-form ~54–72 px at 1080×1920 (bold sans); long-form sidecar size is viewer-controlled. On-screen keyword text larger than captions.
- **Fonts:** bold sans-serifs (Inter, Montserrat, Roboto, Arial Bold); avoid thin weights and script fonts for captions.
- **Line rules:** 32–42 chars/line, 2 lines max, sentence case (ALL CAPS only for short-form style, harder to read long).
- **Formats:** SRT (universal), VTT (web, styling), SCC/CEA-608 (broadcast), ASS (styled fansub/anime). YouTube accepts SRT/VTT; keep a master SRT.

## Thumbnail and title

- No captions on thumbnails; thumbnail text is 3–5 big words (thumbnail-and-title).
- Caption keywords matching title terms help search; don't keyword-stuff captions unnaturally.

## Export presets

| Deliverable | Format |
|---|---|
| YouTube long-form | Video MP4 + `title.en.srt` sidecar (+ translations) |
| Shorts/Reels/TikTok | Burned-in captions in 1080×1920 MP4 |
| Client/accessibility | MP4 + SRT + VTT, verbatim, sound descriptions |
| Broadcast | Per spec: SCC/CEA-608/708 or EBU-STL |
| Review copy | Burned-in, timecode optional |

Encode text files UTF-8; wrong encoding turns accents into mojibake. See [export presets](../../../shared/references/export-presets.md).

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** Text panel → Transcribe → Create captions; style via Essential Graphics; export SRT or burn in. Text-Based Editing doubles as caption source.
- **DaVinci Resolve:** Studio auto-subtitles from timeline audio; subtitle track styling; export SRT. Free version: import SRT made elsewhere (e.g., Whisper).
- **CapCut:** auto-captions with word-highlight templates — fastest short-form route; proofread names, templates love mangling them; export without captions + SRT if needed for other platforms.
- All: save a caption style preset per channel/brand.

## FFmpeg workflow

Burn, extract, convert, and generate captions with Whisper from the CLI:

```bash
# Transcribe with Whisper to SRT (local, free)
whisper "video.mp4" --model medium --output_format srt --language en

# Burn SRT into vertical video with readable styling
ffmpeg -i "short.mp4" -vf "subtitles='captions.srt':force_style='FontName=Arial Bold,FontSize=20,PrimaryColour=&HFFFFFF,OutlineColour=&H000000,BorderStyle=1,Outline=2,Alignment=2,MarginV=60'" -c:a copy "short_captioned.mp4"

# Extract embedded subtitle track to SRT
ffmpeg -i "video.mkv" -map 0:s:0 "captions.srt"

# Convert SRT to WebVTT for web players
ffmpeg -i "captions.srt" "captions.vtt"

# Shift captions 1.5 s later (sync fix) without re-encoding video
ffmpeg -itsoffset 1.5 -i "captions.srt" -i "video.mp4" -map 1:v -map 1:a -map 0:s -c copy -c:s mov_text "video_synced.mp4"
```

Helper: [subtitle_burn.py](../../../shared/scripts/subtitle_burn.py) wraps burn-in with safe-zone presets. Recipes: [ffmpeg recipes](../../../shared/references/ffmpeg-recipes.md).

## Beginner / Creator / Professional

- **Beginner:** CapCut/YouTube auto-captions, fix names/numbers, burned-in for short-form, SRT upload for long-form.
- **Creator:** Whisper/editor transcription + correction pass, branded caption style, multilingual SRTs for top audience languages.
- **Professional:** verbatim accessibility tracks with sound descriptions, broadcast caption formats, translation review workflow, caption QC report.

## Checklist

- [ ] Every line proofread; names/numbers correct
- [ ] ≤42 chars/line, ≤2 lines, readable duration (≥1 s)
- [ ] Timing synced within ~0.3 s of speech
- [ ] Safe zones respected on each platform; no UI/face overlap
- [ ] Contrast holds over brightest frames
- [ ] Correct format per platform; UTF-8 encoding; language codes in filenames
- [ ] Watched muted on phone; story understandable silently

## Common mistakes

- Publishing raw auto-captions with wrong names, prices, or claims.
- Captions in the bottom UI zone on TikTok/Reels — hidden behind platform text.
- Three-line walls of text flashing for half a second.
- Captioning before picture lock, then re-timing everything after cuts.
- Translating word-for-word into lines too long to read.
- Forgetting that burned-in captions can't be turned off or translated by viewers.

## Example prompts

- "Add word-by-word captions to my 40-second Reel and keep them out of the UI zone."
- "Turn this transcript into a correctly timed SRT for YouTube."
- "Fix these auto-captions — names and numbers are wrong."
- "Translate my English SRT to Spanish, keeping lines readable."
- "What caption style and size for 1080×1920 TikTok vs 16:9 YouTube?"

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
