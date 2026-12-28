---
name: video-restoration-and-upscale
description: Restore and upscale old, damaged, or low-resolution video: VHS/tape capture, deinterlacing, denoising, AI upscaling, color correction, and audio cleanup with honest limits. Use when the user says restore old video, upscale to 4K, fix VHS, or enhance blurry footage. Not for editing new footage (use video-editing-basics) or color looks (use color-grading).
---

# Video Restoration and Upscale

## Overview

Restoration recovers what is in the source; it cannot invent detail that was never recorded. AI upscalers predict plausible detail — sometimes wrong (faces, text, logos). Work non-destructively, keep originals untouched, compare before/after at 100% zoom, and tell the client plainly what will and will not improve.

## When to use / not use

- **Use:** VHS/Hi8/DV tapes, old phone clips, archival/family footage, low-res downloads you own rights to, noisy/dark/shaky legacy video, preparing old content for YouTube/client archive.
- **Not use:** normally-shot modern footage needing a look (color-grading), cutting a new story from good footage (video-editing-basics), or "enhancing" someone else's copyrighted video for re-upload.

## Inputs to ask for

1. Source: format (VHS, DV, file), resolution, fps, interlaced?, duration, condition (dropouts, mold, tracking lines).
2. Rights/ownership and purpose: family archive, YouTube, client delivery, broadcast?
3. Target: resolution (1080p/4K), platform, file size limits, deadline, budget for AI tools/render time.
4. Priorities ranked: faces, text legibility, noise, color, audio intelligibility, stabilization.
5. Playback hardware available (working VCR/camcorder, capture device) or files only.

## Workflow (start to finish)

1. **Goal:** define "good enough" in writing — e.g., "faces recognizable, hiss reduced, 1080p upload" — not "make it 4K quality."
2. **Plan:** test on a representative 30–60 s clip first (faces + motion + dark scene); get approval before processing hours of footage.
3. **Capture/shooting guide (tape):** clean heads, use S-Video/composite best output, capture lossless (Lagarith/FFV1/Huffyuv) at native resolution — PAL 720×576, NTSC 720×480 — never upscale during capture. Capture audio at 48 kHz WAV. Note timecode/dropout points. Fragile/moldy tapes: stop, use a professional transfer service.
4. **Footage organization:** `00_originals_readonly/`, `01_capture_lossless/`, `02_restored/`, `03_export/`; checksums for originals; never overwrite a source file.
5. **Rough cut (repair order):** deinterlace first (QTGMC/bwdif, keep field rate: 50i→50p), then denoise, then stabilize, then upscale, then color, then sharpen/grain last. Wrong order bakes artifacts in.
6. **Fine cut/pacing:** trim leaders, tracking-roll segments, dead tape; keep chapter markers per event/date for family archives.
7. **B-roll:** for documentaries/memorials, restored clips intercut with photos/documents; label restored/AI-enhanced footage honestly where context requires.
8. **Color:** fix white balance/exposure, faded-color recovery, avoid clipping already-crushed blacks (see Color).
9. **Audio:** hiss/hum removal, EQ, loudness (see Audio).
10. **Captions/text:** transcribe speech (often the most valuable restoration), date/place titles from family/client notes — mark uncertain dates as approximate.
11. **Thumbnail/title:** use the clearest restored frame; do not AI-generate a misleading thumbnail face.
12. **Export:** archival master + viewing copies (see Export).
13. **Upload/delivery checklist:** deliver originals back, restored master, viewing copy, and a note listing processes used and known limits/artifacts.

## Pacing and cut rules

- Restoration is not re-editing: preserve original timing unless the brief asks for a highlights cut.
- Highlights version: 3–8 s per moment, chronological, no jump-cutting people mid-sentence in memorial/family pieces.
- Remove only true dead material (lens cap, floor shots, >10 s tracking noise) and log removals for the client.
- Frame-rate: keep native cadence (25/30, or 50/60 after deinterlace); frame interpolation to 60 fps creates soap-opera motion and warped hands — offer only as an alternate version.
- Aspect ratio: keep 4:3 with pillarbox or blurred fill; never stretch to 16:9 (faces fatten, circles become ovals).

## Color

- Correct in order: black/white points → white balance (find a neutral: shirt, wall, paper) → saturation (old tape fades unevenly; reds bleed first) → skin tones last check.
- VHS chroma is low-resolution: expect color fringing on edges; chroma denoise before saturation boosts.
- Faded film/tape: gentle S-curve; if highlights are clipped in source, they stay clipped — say so.
- AI colorization of B/W footage is interpretation, not recovery: flag it, keep a B/W restored version too.
- Match shots within an event before grading across events; old auto-exposure pumps — keyframe exposure smoothing if needed.

## Audio, music and SFX

- Capture audio separately at 48 kHz; fix hum (50/60 Hz notch + harmonics), hiss (spectral denoise, conservative — over-denoising makes voices underwater).
- Dialogue intelligibility beats silence: high-pass 80 Hz, gentle compression, de-ess, loudness −16 LUFS for archive viewing, −14 LUFS YouTube.
- Wow/flutter and speed drift on tape: pitch may be off; correct only with a reference (known music/speech), note the change.
- Missing/damaged audio: licensed period-appropriate music bed under titles, clearly a replacement.
- Helper: `../../../shared/scripts/loudness_normalize.py`; basics: `../../../shared/references/audio-and-color-basics.md`.

## Captions and text

- Transcribe with Whisper-type tools, then human-correct names/places; deliver SRT + burned-in optional version for elderly viewers (large font, high contrast).
- Date/place lower-thirds: verify with client; use "c. 1998" when unsure — never invent precision.
- Keep original on-screen text legible; if AI upscale garbles text, prefer the lower-res honest version for that shot.

## Thumbnail and title

- Choose a sharp, well-exposed restored frame with a face; light denoise/sharpen only.
- Before/after split thumbnails work for restoration showcases — use real frames, same timestamp, no extra AI pass on the "after."
- Title states source + result honestly: "1994 Family VHS Restored to HD," not "4K Remaster" if upscaled.

## Export presets

| Deliverable | Spec |
|---|---|
| Archival master | Lossless/near-lossless: FFV1 or ProRes 422 HQ, native fps, 48 kHz WAV/PCM |
| YouTube | Upscaled 1920×1080 or 2560×1440, H.264 CRF 16–18, AAC 320k, −14 LUFS |
| Family viewing | 1080p MP4 CRF 18–20, large-caption version optional |
| Phone share | 720p CRF 20, ≤200 MB per file where possible |

Details: `../../../shared/references/export-presets.md`. Upscaling 480p→4K rarely beats 1080p; it multiplies file size and artifact visibility.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** Lumetri color, Warp Stabilizer (careful with rolling shutter), Essential Sound denoise; deinterlace via Interpret Footage only as a fallback.
- **DaVinci Resolve:** Studio version has temporal/spatial noise reduction and Super Scale; free version + FFmpeg QTGMC-style pre-process is a strong combo. Fairlight for hum/hiss.
- **CapCut:** quick AI upscale/denoise for social clips; limited control, check faces/text at 100% before trusting output.
- **Dedicated AI tools** (Topaz Video AI etc.): test clip first, compare models (proteus/artemis-type), watch eyes/teeth/text warping frame by frame.

## FFmpeg workflow

```bash
# Probe: resolution, field order, fps
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,field_order -of default=noprint_wrappers=1 input.mpg

# Deinterlace (bwdif, double rate: 50i -> 50p), lossless intermediate
ffmpeg -i capture.avi -vf "bwdif=mode=send_field:parity=auto" -c:v ffv1 -level 3 -c:a pcm_s16le deinterlaced.mkv

# Denoise + upscale to 1080p height, keep 4:3 (pillarbox), lanczos
ffmpeg -i deinterlaced.mkv -vf "hqdn3d=4:3:6:4,scale=1440:1080:flags=lanczos,pad=1920:1080:(ow-iw)/2:0,unsharp=5:5:0.6" -c:v libx264 -crf 16 -preset slow -c:a aac -b:a 192k restored_1080p.mp4

# AI-upscale alternative via super-resolution filter (where available) — test first
ffmpeg -i clip.mp4 -vf "sr=dnn_backend=tensorflow:scale_factor=2" -c:v libx264 -crf 16 upscaled.mp4

# Audio: hum notch + hiss reduction + loudness
ffmpeg -i restored.mp4 -af "highpass=f=80,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11" -c:v copy final.mp4

# Before/after comparison stills at same timestamp
ffmpeg -ss 00:01:23 -i original.mp4 -frames:v 1 before.png
ffmpeg -ss 00:01:23 -i final.mp4 -frames:v 1 after.png
```

Recipes: `../../../shared/references/ffmpeg-recipes.md`.

## Beginner / Creator / Professional

- **Beginner:** one-click denoise/upscale on a copy, keep original, 1080p export, honest expectations.
- **Creator:** lossless capture, deinterlace→denoise→upscale order, test-clip approval, SRT transcript, before/after showcase.
- **Professional:** calibrated capture chain, QTGMC, shot-by-shot repair (dropout concealment, deflicker), archival FFV1 masters with checksums, written restoration report.

## Checklist

- [ ] Originals preserved read-only with backup + checksum
- [ ] Test clip approved before full processing
- [ ] Deinterlaced before denoise/upscale; native cadence kept
- [ ] Faces/text checked at 100% for AI warping
- [ ] Aspect ratio unstretched; color corrected, not over-saturated
- [ ] Audio hum/hiss reduced, voices natural, loudness set
- [ ] Transcript/dates verified or marked approximate
- [ ] Archival master + viewing copy + process note delivered

## Common mistakes

- Upscaling first, then denoising — noise becomes permanent "detail."
- Stretching 4:3 to 16:9; cropping heads to fill the frame.
- Over-denoising: waxy skin, smeared motion, underwater voices.
- Trusting AI faces/text without frame checks; promising "true 4K."
- Overwriting/deleting originals after "enhancement."
- Frame interpolation on everything; hands and lips warp.
- Capturing tape straight to low-bitrate MP4 and upscaling that.

## Example prompts

- "Use video-restoration-and-upscale: I have 3 hours of PAL VHS family tapes — plan capture, repair order, and deliverables."
- "This 480p clip needs to go on YouTube at 1080p. Give me an FFmpeg deinterlace/denoise/upscale pipeline and its limits."
- "AI upscale made faces look plastic. Diagnose my settings and suggest a gentler chain."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
