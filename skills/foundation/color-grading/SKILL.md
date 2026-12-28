---
name: color-grading
description: Correct and grade video color — exposure, white balance, shot matching, Log conversion, LUTs, skin tones, and scopes. Use when the user asks "my video looks washed out/orange", "grade this like a film", "fix Log footage", "match two cameras", or "which LUT". Not for general editing flow (use video-editing-basics) or audio levels (use audio-and-sound-design).
---

# Color Grading

## Overview

Color work has two jobs: correction (making footage accurate and consistent) and grading (making it feel a certain way). Correction always comes first. Most "bad color" is really wrong white balance, clipped highlights, or unconverted Log footage — fixable in minutes once you read scopes instead of trusting an uncalibrated screen. This skill covers Rec.709 delivery for online video, with Log/HDR notes where they matter.

## When to use / not use

- **Use:** washed-out Log, orange/green skin, mismatched cameras, day-to-night or cinematic looks, LUT selection and strength, scope reading.
- **Use:** planning color before a shoot (profiles, white balance discipline, wardrobe/palette).
- **Not:** cutting/pacing decisions (video-editing-basics), loudness/mixing (audio-and-sound-design).
- **Not:** print/photo color management; video delivery here is Rec.709 unless a client spec says otherwise.

## Inputs to ask for

1. Camera/phone and picture profile: standard Rec.709, Log (S-Log3, C-Log, V-Log, D-Log), HLG, RAW?
2. Delivery: YouTube/social Rec.709, client master, HDR? Any required LUT or brand look?
3. Lighting conditions and whether white balance was locked or auto.
4. Reference stills/videos for the target look.
5. Editor and monitor: calibrated display? Editing in a bright room ruins judgment.

## Workflow (start to finish)

1. **Goal + look reference.** "Clean natural" vs "teal-orange film" vs "bright commercial" — pick references before touching wheels.
2. **Plan/script stage.** Note scenes needing exact color (products, food, makeup) for gray-card shots.
3. **Shooting guide.** Lock white balance per setup (auto WB drifts mid-clip and is painful to fix). Expose Log footage +1 to +1.7 stops over meter (ETTR) per maker guidance; protect highlights in Rec.709. Shoot a color chart/gray card for 3 s per lighting setup.
4. **Footage organization.** Group clips by camera/scene; grade one hero shot per group, then copy and trim.
5. **Rough/fine cut first.** Grade after picture lock (or near it); grading deleted shots wastes hours. Apply temporary conversion LUT for editing comfort if Log looks flat.
6. **Color management setup.** DaVinci: DaVinci YRGB Color Managed, input = camera space, timeline Rec.709, output Rec.709 Gamma 2.4. Premiere: interpret footage color space correctly; Lumetri working space Rec.709.
7. **Correction — exposure.** Waveform: blacks near 0, whites below 100 IRE (skin highlights ~70–85). Fix exposure before color.
8. **Correction — white balance.** Vectorscope skin-tone line; neutralize a known gray/white. Temperature/tint until whites are white.
9. **Correction — contrast/saturation.** Gentle S-curve; saturation to taste (+5 to +20 typical). Check RGB parade for color casts in shadows/highlights separately.
10. **Shot matching.** Match hero shot across the scene: exposure, WB, then saturation. Mixed cameras: match to the better camera, don't average both into mud.
11. **Creative grade/look.** LUT at 50–80% strength, or manual: split-tone shadows/highlights, hue-vs-hue for skin protection, vignette. Build the look on corrected footage only.
12. **Skin tone pass.** Qualifier/power window if needed; skin hue on the vectorscope line, saturation moderate. Faces are what viewers judge.
13. **Audio/captions/thumbnail stills.** Grade the thumbnail frame slightly brighter/more saturated than the video; captions unaffected but check text contrast over graded image.
14. **Export + QC.** Rec.709 tags embedded; watch export on phone + TV; check banding in skies (export 10-bit or higher bitrate if gradients break). Delivery checklist in [export presets](../../../shared/references/export-presets.md).

## Pacing and cut rules

- Grade changes should not jump mid-scene: match across cuts so color doesn't pulse.
- A look shift can mark story beats (flashback desaturated, dream sequence bloomed) — motivate it, keep it consistent within the beat.
- Punch-in zooms magnify noise/banding; denoise before grading heavy looks.
- Transitions (dissolves) blend two grades; check the midpoint for ugly color mixes.

## Color

- **Scopes over eyes:** waveform (exposure), RGB parade (casts), vectorscope (hue/saturation, skin line), histogram (quick check).
- **Log conversion:** maker LUT or color management transform first (S-Log3→Rec.709 etc.), then correct. A creative LUT on raw Log = double-wrong.
- **LUT strength:** 100% is rarely right; 40–80% preserves skin. LUTs assume correct exposure/WB input.
- **Skin tones:** hue sits on the vectorscope skin-tone line for all ethnicities; saturation varies, hue shouldn't.
- **Saturation vs vibrance:** vibrance protects already-saturated colors and skin; prefer it for natural looks.
- **HSL secondaries:** fix one color (grass too neon, sky too cyan) without wrecking the rest; keep ranges soft to avoid banding.
- **HDR/HLG:** only deliver if platform/client asks; a bad HDR grade looks worse than good SDR. Tone-map deliberately, check on an HDR display.
- Basics refresher: [audio and color basics](../../../shared/references/audio-and-color-basics.md).

## Audio, music and SFX

- Color and audio both set mood: a warm grade with cold, thin audio feels broken. Review grade with final mix playing.
- Music-video/concert grades can push saturation and contrast harder; dialogue scenes need restraint.
- No loudness interaction, but QC exports check both: −14 LUFS and Rec.709 tags in the same pass.

## Captions and text

- White captions need stroke/shadow over bright graded skies and snow; test worst-case frames.
- Brand text colors: verify they survive the grade (a LUT can shift logo colors — apply graphics after grade or protect with a mask).
- Lower-third backgrounds at 60–80% opacity keep text readable over any grade.

## Thumbnail and title

- Export thumbnail stills from graded footage, then push exposure +0.2–0.4 stops and saturation slightly for feed pop.
- Skin in thumbnails: warm and bright beats moody; moody thumbnails underperform in browse.
- Keep thumbnail palette complementary to subject (orange subject/teal background is cliché because it works).

## Export presets

| Delivery | Settings |
|---|---|
| YouTube/social SDR | Rec.709, H.264/H.265, 1080p 12–16 Mbps, yuv420p, BT.709 tags |
| Gradient-heavy (skies, fog) | 10-bit HEVC or ProRes master, higher bitrate to avoid banding |
| Client master | ProRes 422 HQ / DNxHR HQX, Rec.709 Gamma 2.4 |
| HDR (only if requested) | HLG or PQ, 10-bit, metadata embedded, verified on HDR display |
| Stills/thumbnail | PNG or high-quality JPEG from graded timeline |

Wrong color tags (untagged or BT.601) cause washed-out uploads — verify with ffprobe.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **DaVinci Resolve:** node tree — 01 exposure/WB, 02 contrast, 03 look/LUT, 04 skin, 05 vignette. Color Managed workflow; Gallery stills for matching; scopes always on.
- **Premiere Pro:** Lumetri panels in order (Basic Correction → Creative → Curves → HSL Secondary); Adjustment Layer for scene-wide look; comparison view for matching.
- **CapCut:** filters are LUTs at fixed strength — use Adjust (exposure, temp, HSL) manually for control; avoid stacking filters.
- All: grade in a dim, neutral room; screen brightness ~100–120 nits for SDR judgment.

## FFmpeg workflow

Convert Log with a LUT, fix tags, and check scopes data from the command line:

```bash
# Check color metadata of a file
ffprobe -v error -show_streams -select_streams v:0 "input.mp4" | grep -E "color_|pix_fmt"

# Apply a conversion/creative LUT at full strength
ffmpeg -i "slog3.mp4" -vf "lut3d='SLog3_to_Rec709.cube'" -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a copy "rec709.mp4"

# Basic correction: exposure lift, contrast, saturation, slight warm shift
ffmpeg -i "input.mp4" -vf "eq=brightness=0.03:contrast=1.08:saturation=1.15,colorbalance=rs=0.05:bs=-0.05" -c:v libx264 -crf 17 -c:a copy "corrected.mp4"

# Tag output explicitly as Rec.709 (prevents washed-out uploads)
ffmpeg -i "graded.mov" -c:v libx264 -b:v 14M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 320k "youtube.mp4"

# Extract a graded still for thumbnail/QC
ffmpeg -ss 00:01:23 -i "graded.mp4" -frames:v 1 -q:v 2 "still.jpg"
```

More color recipes: [ffmpeg recipes](../../../shared/references/ffmpeg-recipes.md) and [audio and color basics](../../../shared/references/audio-and-color-basics.md).

## Beginner / Creator / Professional

- **Beginner:** shoot standard profile, lock WB, fix exposure + temperature + saturation only; one gentle LUT at 60%.
- **Creator:** Log workflow with conversion LUT, hero-shot matching, saved looks per series, scope-checked skin.
- **Professional:** color-managed pipeline, calibrated monitor, chart-based matching, HDR deliverables, versioned grades per platform.

## Checklist

- [ ] Picture profile known; Log converted before creative LUT
- [ ] Exposure set on waveform; highlights not clipped unintentionally
- [ ] White balance neutral; skin on vectorscope skin line
- [ ] Shots matched within each scene; no color pulsing across cuts
- [ ] LUT strength <100% unless proven; brand colors intact
- [ ] Export tagged Rec.709; checked on phone and TV
- [ ] No banding in gradients at delivery bitrate

## Common mistakes

- Creative LUT straight onto unconverted Log footage.
- Grading on a bright, uncalibrated laptop in sunlight.
- Auto white balance drifting inside a single clip.
- Oversaturating until skin goes orange and grass goes neon.
- Matching shots by eye without scopes, then discovering casts on a TV.
- Forgetting color tags on export — upload looks washed out.

## Example prompts

- "My S-Log3 footage looks gray and flat — walk me through converting and grading it in Resolve."
- "Skin looks orange in my indoor videos. How do I fix white balance properly?"
- "Match my iPhone and Sony A7 footage in the same timeline."
- "Give me a teal-and-orange grade recipe that keeps skin natural."
- "Which scopes should I watch, and what should they look like for a talking-head video?"

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
