---
name: green-screen-and-vfx
description: Shoot and composite green-screen and simple VFX: lighting, spill control, keying order, background plates, tracking, masks, and clean composites. Use when the user says green screen, chroma key, replace background, virtual set, or add VFX. Not for full 3D/animation work (use animation-and-explainer) or plain background blur on calls.
---

# Green Screen and VFX

## Overview

A clean key is 80% lighting and separation, 20% software. Even green, distance from screen, matched background light, and a disciplined keying order (key → despill → edge refine → color match → grain) beat any "one-click" plugin on bad footage. Plan the background plate before shooting the subject.

## When to use / not use

- **Use:** talking-head virtual backgrounds, product demos, weather/presenter setups, compositing people/objects into plates, simple VFX (screen replacement, object removal, muzzle/light effects, sky replacement).
- **Not use:** full animated explainer (animation-and-explainer), cinematic CGI creatures/environments (specialist VFX pipeline), or fixing a background that could simply be re-shot.

## Inputs to ask for

1. Subject, wardrobe/hair details (fine hair, glasses, reflective items, green clothing = problem), movement range.
2. Background plate: photo/video, its light direction, camera angle/height, resolution.
3. Screen setup: size, material, distance available, lights owned, camera (codec/bit depth — 10-bit 4:2:2 keys far better than 8-bit 4:2:0).
4. Delivery: platform, resolution, deadline; must it look realistic or stylized?
5. Reference frame of the intended final composite.

## Workflow (start to finish)

1. **Goal:** define the composite in one frame — subject size, eyeline, background, light direction. Sketch or mock it before shooting.
2. **Script/plan:** shot list with subject position/movement limits marked on floor; list every element (plate, subject, foreground occluders, graphics).
3. **Shooting guide:** subject ≥1.5–2 m from screen to reduce spill; light screen evenly and separately (two soft lights at 45°, check with false color/zebra — aim uniform, slightly darker than subject key). Light subject to match plate (direction, color temp, contrast). No green wardrobe/props. Camera locked or tracked with markers if moving; shoot a clean plate (empty screen) and a gray/color chart. Record 4K even for 1080p delivery — downscaling hides edge flaws. Shutter 1/50–1/100 to limit motion blur on edges.
4. **Footage organization:** `01_plates`, `02_subject`, `03_graphics`, `04_project`, `05_export`; name takes with shot numbers matching the plan.
5. **Rough cut:** assemble timing with rough keys (default settings) to judge performance/composition before fine keying.
6. **Fine cut/pacing:** trim to performance; add foreground elements (desk edge, plant, light wrap) to sell depth; contact shadow under feet/objects.
7. **B-roll/elements:** overlay dust, light leaks, screen content; keep effects motivated by the scene.
8. **Color/keying order:** (1) pull key, (2) despill green, (3) refine edge (choke/feather 0.5–2 px), (4) match subject color/contrast/black level to plate, (5) light wrap, (6) add matching grain/noise, (7) final grade over whole composite.
9. **Audio:** clean dialogue first; add ambience of the depicted space so ears believe the picture.
10. **Captions/text:** lower-thirds inside safe area; avoid green text/graphics near keyed edges.
11. **Thumbnail/title:** use finished composite frame; do not promise a location the video fakes deceptively where disclosure matters.
12. **Export:** master + platform versions; check edges at 100% and on phone.
13. **Upload/delivery checklist:** disclose virtual/AI backgrounds where platform/client rules require; archive project with plates.

## Pacing and cut rules

- Composite shots can hold longer than normal (presenter format) only if background has subtle life (slow parallax, ambient motion) — frozen plates feel fake within 5 s.
- Cut on movement/gesture; edge flaws are least visible mid-motion, most visible on static close-ups.
- Keep subject movement inside the lit/keyable zone; walking to screen edge breaks light and key.
- Wide establishing composite 3–5 s, then closer angles; do not open on the hardest close-up key.
- VFX beats: build-up → effect (≤2 s) → reaction; lingering on an effect exposes it.

## Color

- Match black levels first: subject blacks vs plate blacks is the biggest "pasted-on" tell.
- White balance subject to plate (warm room plate + blue subject = fake). Shoot chart to measure.
- Despill removes green but shifts skin magenta if overdone — despill only edge/spill areas, protect skin.
- Add plate-matched grain (2–5% ) over subject; clean digital subject on grainy plate stands out.
- Light wrap: bleed plate colors 2–6 px onto subject edge, stronger on bright backgrounds.

## Audio, music and SFX

- Record dialogue close and dry; add reverb/ambience of the depicted space (office, street, studio) at low level.
- Whoosh/impact SFX synced to VFX beats, −10 to −16 dB under dialogue.
- Music bed ducked under speech; final −14 LUFS YouTube.
- Helper: `../../../shared/scripts/loudness_normalize.py`; basics: `../../../shared/references/audio-and-color-basics.md`.

## Captions and text

- Captions must not sit over keyed hair/edges where contrast fails — use boxed captions.
- Screen-replacement text: match perspective, blur, and brightness of the original screen.
- Lower-thirds: keep clear of subject outline; animate in from frame edge, not through the subject.

## Thumbnail and title

- Finished composite, subject large, background recognizable in 1 s; extract with `../../../shared/scripts/thumbnail_extract.py`.
- If the hook is the effect, show mid-effect frame with a reaction face.
- Title must not claim a real location/event that was composited where that misleads viewers/clients.

## Export presets

| Deliverable | Spec |
|---|---|
| Master | 3840×2160 or 1920×1080, ProRes 422 / H.264 CRF 14–16, AAC 320k |
| YouTube | 1080p/4K H.264 CRF 16–18, −14 LUFS (higher bitrate hides edge artifacts) |
| Social vertical | 1080×1920 reframe, subject centered, burned captions |
| Client review | 1080p CRF 20 with timecode/watermark if required |

Details: `../../../shared/references/export-presets.md`. Low-bitrate exports destroy keys — never deliver CRF >20 composites.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** Ultra Key (Aggressive for hair, then refine), Lumetri for match; After Effects Keylight + Key Cleaner/Advanced Spill Suppressor for hard shots.
- **DaVinci Resolve:** Color page qualifier/3D keyer, Fusion Delta Keyer for pro work; free version is capable.
- **CapCut:** auto chroma key works for simple, well-lit social clips; check hair/glasses edges, export at max bitrate.
- Whatever the tool: view alpha/matte alone to spot holes (glasses, armpits, between fingers).
- Hard hair/veil/smoke: pull two keys — a solid core matte plus a soft edge matte — and combine them.
- Motion blur mismatch (sharp subject, blurry plate) is a tell: match shutter/blur before adding effects.
- Track graphics/screen replacements with corner-pin + blur/grain matched to the plate, not pasted flat.
- Render a 5-second test composite and approve it before keying the full timeline.

## FFmpeg workflow

```bash
# Basic chroma key composite over a background video (tune color/similarity/blend)
ffmpeg -i subject_green.mp4 -i background.mp4 -filter_complex \
"[0:v]chromakey=0x00B140:0.18:0.08[ck];[1:v][ck]overlay=shortest=1" \
-c:v libx264 -crf 16 -c:a copy composite.mp4

# Key over a still image plate, scale subject to fit
ffmpeg -loop 1 -i plate.jpg -i subject_green.mp4 -filter_complex \
"[1:v]scale=1920:1080,chromakey=0x00B140:0.15:0.06[ck];[0:v][ck]overlay=shortest=1" \
-c:v libx264 -crf 16 -pix_fmt yuv420p composite_still.mp4

# Despill green fringe (reduce green channel dominance) before keying
ffmpeg -i subject_green.mp4 -vf "despill=type=green:mix=0.6:expand=0" -c:v libx264 -crf 14 despilled.mp4

# Extract a frame to inspect edges at 100%
ffmpeg -ss 00:00:05 -i composite.mp4 -frames:v 1 edge_check.png
```

Recipes: `../../../shared/references/ffmpeg-recipes.md`. FFmpeg keying suits simple, even screens; hair/transparent objects need a real keyer.

## Beginner / Creator / Professional

- **Beginner:** even screen light, subject 2 m out, one-click key, still background, 1080p.
- **Creator:** matched plate lighting, despill + light wrap + grain, moving background parallax, 4K capture.
- **Professional:** 10-bit 4:2:2, tracked camera, multi-pass keys (core + edge), clean plates, set extension, QC at 200% zoom.

## Checklist

- [ ] Plate planned; light direction/color matched on subject
- [ ] Screen evenly lit; subject ≥1.5 m away; no green wardrobe
- [ ] Clean plate + chart shot; 4K/10-bit where possible
- [ ] Key → despill → edge → color match → grain order followed
- [ ] Matte checked alone; hair/glasses/fingers intact
- [ ] Black levels matched; contact shadow present
- [ ] Ambience sells the space; loudness −14 LUFS
- [ ] Disclosure of virtual background where required

## Common mistakes

- Lighting subject and screen with one light — hotspots and spill everywhere.
- Subject touching the screen: green bounce on skin/hair, hard shadows on screen.
- Green clothes/props; reflective glasses showing the screen.
- Over-choking the key: hair and fingers eaten away.
- Perfect key, wrong color/black level — still looks pasted.
- Frozen background plate behind a moving presenter.
- Delivering low-bitrate export that blocks and fringes edges.

## Example prompts

- "Use green-screen-and-vfx: plan a presenter setup in a small room — lights, distances, camera settings, plate choice."
- "My key has green fringe and eaten hair. Diagnose from my setup and give keying order + settings."
- "Composite this subject over a background video with FFmpeg and explain similarity/blend tuning."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
