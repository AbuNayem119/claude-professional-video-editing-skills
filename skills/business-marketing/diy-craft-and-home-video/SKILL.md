---
name: diy-craft-and-home-video
description: Edit DIY projects, crafts, woodworking, home renovation, upcycling, and how-to build videos. Use for "DIY project video", "craft tutorial", "woodworking build", "room makeover", or before-and-after home edits. Not for real estate listings (real-estate-video), product ads (product-ad-commercial), or formal courses (tutorial-and-online-course).
---

# DIY, Craft and Home Video

## Overview

DIY video turns a project into a satisfying, followable build: finished result first, then materials, steps in true order, and an honest reveal. Forms include craft tutorials, woodworking builds, room makeovers/renovations, upcycling, and repair how-tos — all judged on clarity (could a viewer replicate it?) and safety (should they?).

## When to use / not use

- **Use:** craft/art tutorials, woodworking and furniture builds, home renovation/makeover, upcycling, garden/home projects, repair how-tos, satisfying process reels.
- **Use:** before/after transformation content with honest process shown.
- **Not for:** selling the finished property — use `real-estate-video`.
- **Not for:** paid tool/product commercials — use `product-ad-commercial`.
- **Not for:** structured multi-lesson courses — use `tutorial-and-online-course`.

## Inputs to ask for

1. Project, audience skill level, placement/length: 6–15 min YouTube build, 45–90 s vertical process, or both.
2. Materials/tools list with quantities, dimensions, cost if shown; plans/templates to link.
3. Footage: overhead bench shots, process close-ups, talking pieces; gaps needing re-shoots or diagrams.
4. Sponsorship: gifted tools/materials, affiliate links — disclosure wording.
5. Safety-critical steps: power tools, chemicals, electrical/plumbing/structural work — who verified the method.
6. Music licensing; brand colors/fonts if channel/shop branding applies.

## Workflow (start to finish)

1. **Goal.** Teach replication, inspire, or sell handmade goods — pacing and detail follow.
2. **Script/plan.** Long build: Finished result 0–15 s → Materials/tools → Steps in build order (measure, cut, assemble, finish) → Mistakes/fixes → Reveal + cost/time recap. Vertical: result 0–3 s → fastest satisfying steps → reveal loop.
3. **Shooting guide.** Overhead camera locked for bench work, 45° angle for depth, close-ups of hands/joinery/finish; consistent background and lighting across sessions; measure/mark shots readable; before shot from same angle as after; 4K for crop-ins on detail.
4. **Organize.** Bins by step; log dimensions/settings per clip; mark mistake/fix moments — keep them, they teach.
5. **Rough cut.** True build order; VO/talking spine explaining why, not just what.
6. **Fine cut/pacing.** Speed-ramp repetitive sanding/painting/stitching; real time for technique and safety steps.
7. **B-roll.** Material texture, tool close-ups, workspace, styled final in use.
8. **Color.** Accurate material/paint colors; consistent workshop lighting; before/after matched.
9. **Audio.** Clear instruction over tool noise; satisfying process sound featured; −14 LUFS.
10. **Captions/text.** Materials/dimensions supers, step numbers, safety warnings, cost recap.
11. **Thumbnail/title.** Finished project hero, before/after split if makeover; title with project + constraint.
12. **Export.** 16:9 master with chapters, 9:16 process reel, plans/link pinned in description.
13. **Upload/delivery checklist.** Dimensions/costs verified, safety warnings present, disclosure done, links checked.

## Pacing and cut rules

- Finished result in first 15 s (long) / 3 s (vertical); never make viewers wait to see if it's worth it.
- Steps in true order; each step: show setup, action, result check before moving on.
- Speed-ramp repetitive work 4–16× with progress visible; return to real time for measuring, cutting lines, glue-ups, finishing coats.
- Jump cuts remove clamp/dry/cure waits, with on-screen time note ("dried 24 h").
- Mistakes shown with fix in ≤ 30 s — hiding them makes replication fail.
- Reveal: slow push/orbit 5–10 s, in-use shot, then cost/time/materials recap end card.

## Color

- Paint, wood, fabric colors accurate — viewers buy materials from your video; white-balance workshop light.
- Before/after same exposure/white balance; no grade that makes "after" glow while "before" is artificially dingy.
- Consistent look across multi-day builds; correct mixed garage daylight/tungsten.
- Detail close-ups: protect highlights on varnish/metal, lift shadow in joinery.

## Audio, music and SFX

- Instruction forward: lav/close mic, tool noise ducked or cut, de-noise workshop echo.
- Process sound (sanding, stitching, brush) featured in satisfying segments; music bed licensed, ducked 12 dB under voice.
- Power-tool audio peaks controlled; no sudden full-volume saw starts. −14 LUFS, ≤ −1 dBTP.
- Muted version must follow via step supers/captions.

## Captions and text

- Materials/tools supers with quantities/dimensions as they appear; full list recap + description.
- Step numbers and measurement supers readable at phone size; metric/imperial both if audience is mixed.
- **Tool safety warnings:** eye/ear protection, guards, dust mask, ventilation for finishes/chemicals — shown worn, not just mentioned; warnings before the step, not after.
- **Home safety:** electrical, plumbing, gas, and structural work flagged "qualified professional / local code" where required; no instructions that bypass safety devices.
- **Disclosure:** gifted tools/materials and affiliate links early in-video and in description; honest tool verdicts including downsides.
- Cost/time supers truthful: include materials actually used, note tools assumed owned.

## Thumbnail and title

- Thumbnail: finished project large, hands/scale for size, ≤ 4 words ("$30 Bookshelf Build"); before/after split for makeovers with matched angles.
- Title: project + constraint/benefit — "Build a Floating Shelf (No Visible Brackets)" beats "DIY Shelf Project".
- Reel cover: most satisfying process frame or reveal, project name in safe zone.

## Export presets

| Placement | Spec |
|---|---|
| YouTube build/tutorial | 1920×1080 (3840×2160 if shot 4K), H.264 CRF 17–18, SRT, chapters per step |
| Reels/TikTok/Shorts | 1080×1920, 30–90 s, burned-in step captions |
| Feed post | 1080×1350 (4:5) |
| Shop/product page | 1920×1080 or 1080×1080, muted-safe, result first |
| Archive master | Source resolution, CRF 16, plus plans/project files |

Details: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** multicam overhead/45° sync, Essential Graphics dimension supers, auto-captions, speed-ramp keyframes.
- **DaVinci Resolve:** Fusion measurement callouts, Fairlight tool-noise control, color matching across sessions.
- **CapCut:** fast process reels and captions; keep long builds in Premiere/Resolve for dimension accuracy.
- Template materials/step supers per series; wrong dimension is the top correction and a safety issue.

## FFmpeg workflow

```bash
# YouTube build master
ffmpeg -i build_edit.mov -vf scale=1920:1080 -c:v libx264 -crf 17 -preset slow \
  -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart build_16x9.mp4
# Speed-ramp a repetitive segment 8x (video + muted audio)
ffmpeg -i sanding.mp4 -vf "setpts=0.125*PTS" -an -c:v libx264 -crf 17 sanding_fast.mp4
# Vertical process reel with captions
ffmpeg -i reel_edit.mov -vf "scale=1080:1920,subtitles=captions.ass" \
  -c:v libx264 -crf 18 -c:a aac -b:a 256k build_9x16.mp4
```

Helpers: `../../../shared/scripts/vertical_reframe.py`, `subtitle_burn.py`, `loudness_normalize.py`, `thumbnail_extract.py`; recipes in `../../../shared/references/ffmpeg-recipes.md`.

## Beginner / Creator / Professional

- **Beginner:** phone overhead + tripod, one small project, result first, materials super, safety gear shown.
- **Creator:** multi-angle builds, chapters, cost breakdowns, vertical process reels, plans linked.
- **Professional:** workshop studio coverage, sponsored-build workflow with honest verdicts, shop deliverables, safety review.

## Checklist

- [ ] Finished result shown early; steps in true build order
- [ ] Materials, dimensions, cost/time verified and on screen
- [ ] Safety gear worn and warnings before hazardous steps
- [ ] Electrical/structural work flagged for professionals/code
- [ ] Gifted tools/affiliates disclosed; before/after matched honestly
- [ ] Chapters, captions, plans link; master + reel exported

- [ ] Dimensions proofread in both unit systems if shown
- [ ] Dry/cure wait times noted on screen
- [ ] Safety warnings placed before hazardous steps
- [ ] Plans/template link tested in description
- [ ] Cost recap includes all materials used
- [ ] Before/after angles and lighting matched

## Common mistakes

- Hiding the finished result until minute 8.
- Missing dimensions/materials, so viewers cannot replicate.
- Speed-ramping the one technique step viewers needed to see.
- No eye/ear/dust protection on camera; unsafe tool handling normalized.
- Before/after with different lighting/angles exaggerating the makeover.
- Undisclosed gifted tools praised without downsides; fake low cost excluding materials.

## Example prompts

- "Edit this build footage into a 10-minute woodworking video: result first, materials list, chapters per step, cost recap."
- "Cut a 60 s vertical process reel from this makeover with step captions and a matched before/after reveal."
- "Check this DIY video for missing dimensions, safety warnings, and disclosure before I publish."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
