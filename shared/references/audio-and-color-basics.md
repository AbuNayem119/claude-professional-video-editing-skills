# Audio and color basics for editors

## Audio

### Loudness targets

| Destination | Integrated loudness | True peak |
|---|---|---|
| YouTube / Reels / TikTok / Shorts | −14 LUFS | ≤ −1 dBTP |
| Podcasts | −16 LUFS (stereo) | ≤ −1 dBTP |
| Broadcast (EBU R128) | −23 LUFS | ≤ −1 dBTP |
| Cinema / festival DCP | Mix to dialogue ≈ −27 LUFS (dialnorm practice) | per spec |

Measure, don't guess: ffmpeg `loudnorm` analysis pass, Resolve Fairlight loudness meter, or Premiere Loudness Radar. Normalize once at the end of the mix, not on every clip.

### Voice chain (starting point)

1. **Cleanup:** high-pass filter 70–90 Hz to remove rumble.
2. **De-ess / harshness:** gentle cut 5–8 kHz only if sibilance bites.
3. **Presence:** +2–3 dB shelf or bell around 3–5 kHz for intelligibility.
4. **Compression:** 3:1–4:1, attack 10–30 ms, release 100–200 ms, aim 3–6 dB gain reduction on peaks.
5. **Limiter:** ceiling −1 dBTP on the master bus.

Fix problems at the source first: mic placement (15–20 cm, slightly off-axis), quiet room, and a second take beat any plugin.

### Music and SFX

- Music under dialogue: typically −18 to −28 dB relative to voice; duck 4–8 dB more when speech starts (sidechain or manual keyframes).
- Cut music on beats/phrases, not mid-bar; use 0.5–2 s fades or a reverb tail at endings.
- SFX support the picture: whooshes on fast moves, risers before reveals, impacts on hits. If you notice the SFX, it is probably too loud.
- **Licensing:** use platform audio libraries or tracks you have licensed for the exact use (commercial, client, monetized). Keep license receipts with the project. "No copyright music" claims on random uploads are not a license.

### Sync and checks

- Check lip sync at the head **and** tail of long timelines (drift hides at the tail).
- Listen once on phone speakers and once on headphones; if dialogue survives the phone, it survives anywhere.
- Room tone: record 30 s of silence on location; use it to fill edit gaps so cuts don't sound like dropouts.

## Color

### Correction before grading

1. **Exposure:** set black/white points; skin should sit in a believable range, not clipped.
2. **White balance:** neutralize using a gray/white reference or skin tones; match cameras before any look.
3. **Contrast & saturation:** gentle S-curve; saturation after contrast.
4. **Shot matching:** match adjacent shots so cuts don't jump in brightness or hue.
5. **Grade/look:** only now add the creative look (teal-orange, faded film, clean commercial, etc.).

### Working with log/flat footage

- Apply the camera maker's conversion LUT (or Resolve Color Space Transform) first, then correct, then grade. Grading log directly without conversion gives muddy, hard-to-match results.
- Expose log correctly in camera; underexposed log lifted in post = noise and banding.
- Deliver in Rec.709 for online video unless the platform/brief says HDR.

### Skin tones and scopes

- Use scopes, not just your monitor: waveform for exposure, vectorscope skin-tone line for faces, parade for white balance.
- Protect skin hue when pushing a look; audiences forgive stylized backgrounds, not green faces.
- Check the grade on a phone at 50% brightness — that is where most viewers are.

### Common color mistakes

- Crushing blacks until shadow detail dies; clipping highlights on skin/sky.
- Oversaturating until reds/oranges glow and band.
- One LUT at 100% on every shot without per-shot correction first.
- Grading on an uncalibrated, over-bright monitor in a bright room.
- Forgetting that platforms re-compress: avoid ultra-fine grain and near-black gradients that band after upload.
