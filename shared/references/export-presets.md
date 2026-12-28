# Export presets by platform

Starting points, not laws. Platforms re-encode uploads, so deliver a clean, high-bitrate master and let the platform compress. Always confirm current specs on the platform's help pages — they change.

## Universal master (archive / upload source)

| Setting | Value |
|---|---|
| Container | MP4 |
| Video codec | H.264 High profile, yuv420p (or ProRes 422 HQ for archive) |
| Quality | CRF 16–18 (ffmpeg) or 45–60 Mbps at 1080p in GUI editors |
| Frame rate | Match timeline (24/25/30/60); never mix in one export |
| Audio | AAC 320 kbps, 48 kHz stereo (or PCM in ProRes master) |
| Loudness | −14 LUFS integrated, true peak ≤ −1 dBTP (online video) |

## Platform table

| Platform | Aspect | Resolution | Length notes | Captions | Loudness |
|---|---|---|---|---|---|
| YouTube (long) | 16:9 | 1920×1080 (upload 2560×1440 or 3840×2160 if shot so, for better codec allocation) | Chapters help navigation | Upload SRT + auto-captions as backup | −14 LUFS |
| YouTube Shorts | 9:16 | 1080×1920 | ≤ 3 min (shorter usually retains better) | Burned-in + title carries context | −14 LUFS |
| Instagram Reels | 9:16 | 1080×1920 | ≤ 3 min for discovery surfaces; keep UI safe zones clear | Burned-in | −14 LUFS |
| TikTok | 9:16 | 1080×1920 | 15 s–10 min; hook in first 2 s | Burned-in | −14 LUFS |
| Instagram feed video | 4:5 or 1:1 | 1080×1350 / 1080×1080 | First frame is the thumbnail | Burned-in | −14 LUFS |
| Vimeo | 16:9 | Up to source (4K) | ProRes or high-bitrate H.264 | Upload SRT | −14 to −16 LUFS |
| X / Twitter | 16:9 or 1:1 | 1920×1080 max | ≤ 2:20 standard | Burned-in (autoplay is muted) | −14 LUFS |
| Facebook | 4:5 / 9:16 / 16:9 | 1080 wide minimum | Muted autoplay: captions essential | Burned-in + SRT | −14 LUFS |

## Safe zones (vertical 9:16, 1080×1920)

- Keep faces and key text inside the center ~1080×1420 area.
- Top ~220 px: platform UI (username, follow button).
- Bottom ~420 px: caption, audio credit, CTA buttons.
- Right ~140 px column: like/comment/share buttons.
- Burned-in captions: center-bottom third, above the bottom UI (roughly y = 1200–1450 px).

## Bitrate guidance (H.264 upload)

| Resolution / fps | Video bitrate |
|---|---|
| 1080p 24/25/30 | 16–25 Mbps (CRF 18 ≈ this range) |
| 1080p 60 | 24–35 Mbps |
| 1440p 30 | 30–45 Mbps |
| 4K 30 | 55–85 Mbps |
| 1080×1920 30 | 16–25 Mbps |

High-motion content (gaming, sports, confetti, water) needs the top of each range; static talking heads need far less.

## ffmpeg one-liners

YouTube 1080p master:

```bash
ffmpeg -i input.mp4 -vf scale=1920:1080 -r 30 -c:v libx264 -profile:v high -pix_fmt yuv420p \
  -crf 18 -preset slow -c:a aac -b:a 320k -ar 48000 -movflags +faststart youtube.mp4
```

Vertical 1080×1920 (from a vertical timeline):

```bash
ffmpeg -i input.mp4 -vf scale=1080:1920 -r 30 -c:v libx264 -profile:v high -pix_fmt yuv420p \
  -crf 18 -preset slow -c:a aac -b:a 256k -ar 48000 -movflags +faststart vertical.mp4
```

## Pre-upload checklist

- [ ] Correct aspect/resolution/fps for the platform; no black bars baked in by accident
- [ ] Loudness measured (−14 LUFS online), true peak ≤ −1 dBTP, no clipping
- [ ] Captions present (burned-in for short-form/muted autoplay; SRT uploaded for long-form)
- [ ] First frame / thumbnail chosen deliberately
- [ ] Music and assets licensed for this platform and use (commercial vs. personal)
- [ ] File plays start-to-finish locally; audio in sync at head and tail
- [ ] Master archived separately from the upload copy
