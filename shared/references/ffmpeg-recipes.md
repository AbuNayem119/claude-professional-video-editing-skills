# ffmpeg recipes for video editing

Safe, copy-pasteable commands Claude can run. Rules for every recipe:

- **Never overwrite the input.** Always write a new output file.
- Probe before editing; quote paths; use placeholders the user replaces.
- Prefer stream copy (`-c copy`) for lossless trims/concats when no filters are needed; re-encode when filtering, and say so (slower, small quality cost).
- Check the result with `ffprobe` and by extracting a contact sheet before declaring done.

## Probe a file

```bash
ffprobe -hide_banner -i input.mp4
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,codec_name,duration -of default=noprint_wrappers=1 input.mp4
```

## Trim (fast, keyframe-accurate enough for rough cuts)

```bash
# -ss before -i = fast seek; output starts at nearest keyframe
ffmpeg -ss 00:00:10 -to 00:00:25 -i input.mp4 -c copy clip.mp4
```

## Trim (frame-accurate, re-encode)

```bash
ffmpeg -i input.mp4 -ss 00:00:10 -to 00:00:25 \
  -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k clip.mp4
```

## Concatenate clips (same codec/size/fps)

Create `list.txt`:

```text
file 'clip1.mp4'
file 'clip2.mp4'
```

```bash
ffmpeg -f concat -safe 0 -i list.txt -c copy joined.mp4
```

If clips differ in size/fps, normalize first, e.g. scale+pad to 1920x1080 at 30 fps:

```bash
ffmpeg -i input.mp4 -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,fps=30" \
  -c:v libx264 -crf 18 -c:a aac -b:a 192k normalized.mp4
```

## Crossfade between two clips (xfade, 1 s, offset = first clip length − 1)

```bash
ffmpeg -i a.mp4 -i b.mp4 -filter_complex \
  "[0:v][1:v]xfade=transition=fade:duration=1:offset=9[v];[0:a][1:a]acrossfade=d=1[a]" \
  -map "[v]" -map "[a]" -c:v libx264 -crf 18 -c:a aac output.mp4
```

## Burn in captions (SRT/ASS)

```bash
ffmpeg -i input.mp4 -vf "subtitles=captions.srt:force_style='FontSize=22,PrimaryColour=&HFFFFFF,OutlineColour=&H80000000,BorderStyle=1,Outline=2,Alignment=2,MarginV=40'" \
  -c:v libx264 -crf 18 -c:a copy captioned.mp4
```

For styled captions (karaoke, per-word highlight), author an `.ass` file and use `subtitles=captions.ass`.

## Soft (toggleable) subtitles instead of burn-in

```bash
ffmpeg -i input.mp4 -i captions.srt -c copy -c:s mov_text -metadata:s:s:0 language=eng output.mp4
```

## Loudness normalize (two-pass loudnorm)

Pass 1 — measure:

```bash
ffmpeg -i input.mp4 -af loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json -f null -
```

Pass 2 — apply with the measured values filled in:

```bash
ffmpeg -i input.mp4 -af loudnorm=I=-14:TP=-1.0:LRA=11:measured_I=<I>:measured_TP=<TP>:measured_LRA=<LRA>:measured_thresh=<thresh>:offset=<offset>:linear=true \
  -c:v copy -c:a aac -b:a 192k normalized.mp4
```

Targets: YouTube ≈ −14 LUFS, podcasts ≈ −16 LUFS, broadcast ≈ −23 LUFS (EBU R128). True peak ≤ −1 dBTP.

## Mix voice over music with ducking (sidechain)

```bash
ffmpeg -i voice.mp4 -i music.mp3 -filter_complex \
  "[1:a]volume=0.25[music];[music][0:a]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=300[ducked];[0:a][ducked]amix=inputs=2:duration=first:dropout_transition=0[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k output.mp4
```

## Vertical reframe 16:9 → 9:16 (center crop)

```bash
ffmpeg -i input.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" \
  -c:v libx264 -crf 18 -c:a copy vertical.mp4
```

Offset the crop to keep the subject: `crop=ih*9/16:ih:x:y` where `x` is the left edge in pixels.

## Vertical with blurred background (no content lost)

```bash
ffmpeg -i input.mp4 -filter_complex \
  "[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2[v]" \
  -map "[v]" -map 0:a -c:v libx264 -crf 18 -c:a copy vertical-blur.mp4
```

## Speed change / speed ramp basics

```bash
# 2x faster (video + audio pitch preserved)
ffmpeg -i input.mp4 -filter_complex "[0:v]setpts=0.5*PTS[v];[0:a]atempo=2.0[a]" \
  -map "[v]" -map "[a]" fast.mp4

# 0.5x slow motion (needs high-fps source to stay smooth)
ffmpeg -i input.mp4 -filter_complex "[0:v]setpts=2.0*PTS[v];[0:a]atempo=0.5[a]" \
  -map "[v]" -map "[a]" slow.mp4
```

`atempo` accepts 0.5–100 in modern ffmpeg; chain two `atempo` filters for extreme values on old builds. For smooth ramps inside an editor, keyframe time remapping (Premiere) or Retime (Resolve); with ffmpeg, split at ramp points, retime each segment, then concat.

## Silence removal (rough, for talking heads)

```bash
ffmpeg -i input.mp4 -af silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.3,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.3,areverse \
  -c:v copy trimmed-ends.mp4
```

This trims head/tail silence only. For jump-cutting internal pauses, detect silences with `silencedetect=noise=-40dB:d=0.6`, build a cut list, trim segments, and concat — review every cut; aggressive removal sounds unnatural.

## Thumbnail / contact sheet

```bash
# single frame at 12 s
ffmpeg -ss 00:00:12 -i input.mp4 -frames:v 1 thumbnail.jpg

# contact sheet: one frame every 10 s, tiled
ffmpeg -i input.mp4 -vf "fps=1/10,scale=320:-1,tile=5x4" -frames:v 1 contact-sheet.jpg
```

## Color: convert log-ish/flat footage (starting point only)

```bash
# gentle contrast + saturation lift; tune per camera, this is not a LUT replacement
ffmpeg -i input.mp4 -vf "eq=contrast=1.08:saturation=1.15:brightness=0.01" \
  -c:v libx264 -crf 18 -c:a copy graded.mp4
```

Apply a `.cube` LUT when the user provides one they have rights to:

```bash
ffmpeg -i input.mp4 -vf "lut3d=file=look.cube" -c:v libx264 -crf 18 -c:a copy graded.mp4
```

## Letterbox to 2.39:1

```bash
ffmpeg -i input.mp4 -vf "crop=iw:iw/2.39,pad=iw:iw*9/16:0:(oh-ih)/2:black" \
  -c:v libx264 -crf 18 -c:a copy letterboxed.mp4
```

## Safe export (H.264 master for upload)

```bash
ffmpeg -i input.mp4 -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 18 -preset slow \
  -c:a aac -b:a 320k -movflags +faststart export.mp4
```

See [export-presets.md](export-presets.md) for platform sizes/bitrates and [audio-and-color-basics.md](audio-and-color-basics.md) for loudness and grading fundamentals.
