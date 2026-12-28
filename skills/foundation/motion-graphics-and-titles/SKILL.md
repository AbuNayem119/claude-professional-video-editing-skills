---
name: motion-graphics-and-titles
description: Design titles, lower thirds, logo animations, and motion graphics that clarify without distracting. Use when the user asks "make an intro/title animation", "lower thirds for my video", "animate my logo/text", "kinetic typography", or "graphics for my tutorial". Not for caption tracks (use captions-and-subtitles) or thumbnail design (use thumbnail-and-title).
---

# Motion Graphics and Titles

## Overview

Motion graphics are information with movement: titles that orient, lower thirds that identify, diagrams that explain, logo stings that brand. The rule is hierarchy — one message per graphic, readable in the time it's on screen, styled consistently so viewers learn your visual language. Animation should feel like physics (ease in, settle, ease out), never like a template demo. This skill covers design, timing, and implementation in Premiere, Resolve/Fusion, CapCut, and FFmpeg.

## When to use / not use

- **Use:** intros/outros, lower thirds, chapter titles, list/callout graphics, animated logos, kinetic typography, explainer diagrams, social text animations.
- **Use:** building a reusable graphics package/template for a channel or brand.
- **Not:** speech captions (captions-and-subtitles), static thumbnail art (thumbnail-and-title), full 3D/VFX compositing beyond editor tools.
- **Not:** fixing weak content with graphics; if the point is unclear in words, animation won't save it.

## Inputs to ask for

1. Brand assets: logo (vector/PNG with transparency), colors (hex), fonts (licensed for video use?).
2. Graphic list: what must appear, exact text, when (timestamps or script beats).
3. Platform/aspect: 16:9, 9:16, 1:1 — safe zones and sizes differ.
4. Style references: minimal/corporate, bold creator, cinematic, playful.
5. Editor available; After Effects/Fusion access or editor-only?

## Workflow (start to finish)

1. **Goal + graphic list.** From script/beat sheet, list every graphic with its job: identify, emphasize, explain, brand. Cut any graphic with no job.
2. **Script/plan.** Write graphic text in the AV script column; ≤7 words per title, name + role for lower thirds.
3. **Shooting guide.** Leave headroom/negative space where titles will sit; shoot clean plates (empty background) for tracking graphics; note brand-color wardrobe conflicts.
4. **Footage organization.** Graphics folder: logos, fonts, templates, rendered alphas (ProRes 4444 / WebM VP9 alpha). Name by function (`lowerthird_name_v2`).
5. **Rough cut.** Place placeholder text at correct timings; judge pacing before animating anything.
6. **Fine cut/pacing.** Lock timings: graphics enter on the spoken keyword, exit before the next idea.
7. **Design system.** One font family, 2 weights, brand palette + neutrals, consistent corner radius/shadow. Build master templates (MOGRT, Fusion macro, CapCut template).
8. **Animate.** Ease curves (ease-out entrances, ease-in exits), 0.3–0.6 s moves, overshoot only for playful styles. Stagger list items 0.1–0.2 s apart.
9. **B-roll integration.** Track callouts to objects, mask text behind subjects for depth, match graphic motion to camera motion.
10. **Color.** Graphics after grade or protected from it; brand colors must survive export (check hex after render).
11. **Audio.** Whoosh/pop synced to movement within 1–2 frames, 6–12 dB below dialogue; logo sting audio short and consistent.
12. **Captions/text collision check.** Graphics and captions never overlap; move one, shrink the other, or sequence them.
13. **Thumbnail/title.** Reuse the graphic system (font/colors) in thumbnails for channel recognition.
14. **Export + delivery.** Render graphics with alpha for reuse; export video per platform; archive templates with fonts noted. Checklist below.

## Pacing and cut rules

- Reading time: title on screen ≥1 s + 0.3 s per word; lower thirds 3–5 s.
- Intro sting ≤2–3 s for creator content (longer only for film/client branding, and never before the hook).
- Animate in fast (0.3–0.5 s), hold still while reading, out fast (0.2–0.4 s). Constant motion = unreadable.
- One animated element at a time per graphic; everything moving = nothing noticed.
- List graphics: reveal items as spoken, keep previous items dimmed/visible for progress.
- Cut graphics on beat/keyword; a title lingering into the next topic feels like a mistake.

- Match graphic motion direction to camera/subject movement; opposing motion feels like a collision.
- Preview graphics at phone size and full speed — designs that read in a paused editor often fail in feed.

## Color

- Contrast first: text vs background ≥4.5:1 where possible; add scrim/shadow/stroke over video.
- Brand palette limited: primary, accent, neutral. Rainbow graphics read as amateur.
- Dark text on light brand panels or white on dark — pick one system per package.
- Check colors after platform compression; saturated reds/blues bleed — desaturate slightly for small text.

## Audio, music and SFX

- Every significant motion gets a sound: whoosh (move), pop (appear), click (list item), ding (result). Quiet and short.
- Logo sting: 1–2 s sonic logo, same every video — audio branding viewers recognize muted-off.
- Music dips slightly under dense graphic/explainer sections so narration + reading isn't competing.
- Sync is judged in frames: SFX 2+ frames late feels sloppy even if viewers can't say why.

## Captions and text

- Graphics ≠ captions: captions carry speech at bottom; graphics carry structure (titles, lists) elsewhere. Coordinate positions.
- Type sizes (1080p): main title 60–110 px, lower-third name 40–56 px, role 28–36 px, list items 44–64 px. Vertical: scale up ~1.3×.
- Safe zones: 16:9 keep 5% margins; 9:16 avoid top 140 px, bottom 320 px, right 120 px (platform UI).
- Left-align lists; center only hero titles. Line length ≤ ~35 characters for titles.

## Thumbnail and title

- Same font/colors as graphics package = instant channel recognition in feed.
- Thumbnail text bigger and fewer words than any in-video title; don't reuse a lower-third design as thumbnail.
- Animated end screens: 5–10 s, elements placed for platform end-screen zones (YouTube: avoid bottom-right timestamp area).

## Export presets

| Asset | Format |
|---|---|
| Graphics with transparency | ProRes 4444 (MOV) or WebM VP9 alpha |
| Logo sting master | ProRes 422/4444, 48 kHz audio |
| Final video 16:9 | 1920×1080 H.264, 12–16 Mbps |
| Final video 9:16 | 1080×1920 H.264, 10–16 Mbps |
| Template package | MOGRT / Fusion .setting + font list + usage notes |

Render alpha graphics at timeline resolution/frame rate to avoid scaling artifacts. See [export presets](../../../shared/references/export-presets.md).

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** Essential Graphics + MOGRT templates (After Effects-built), responsive design (time/position), keyframe easing via graph editor; keep template controls few and labeled.
- **DaVinci Resolve:** Fusion page for node-based titles, Text+ with modifiers (follower for kinetic type), save as macro/template for reuse across projects.
- **CapCut:** text templates and animation presets are fast for short-form; customize font/colors to brand, avoid recognizable default templates, check commercial-use terms.
- After Effects remains the deep tool; export MOGRTs so editors never need AE for routine graphics.

## FFmpeg workflow

Generate title cards, lower thirds, and overlays without an editor:

```bash
# Title card: text over brand-color background, 3 s, with fade
ffmpeg -f lavfi -i "color=c=0x111827:s=1920x1080:d=3:r=30" -vf "drawtext=fontfile='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf':text='Chapter One':fontcolor=white:fontsize=96:x=(w-text_w)/2:y=(h-text_h)/2,fade=t=in:st=0:d=0.4,fade=t=out:st=2.6:d=0.4" -c:v libx264 -pix_fmt yuv420p "title_card.mp4"

# Lower third PNG (transparent) overlaid from 2 s to 7 s
ffmpeg -i "video.mp4" -i "lower_third.png" -filter_complex "[0:v][1:v]overlay=60:H-h-60:enable='between(t,2,7)'" -c:a copy "with_lowerthird.mp4"

# Animated logo overlay fading in/out at top-right
ffmpeg -i "video.mp4" -i "logo.png" -filter_complex "[1:v]scale=220:-1,format=rgba,fade=t=in:st=0:d=0.5:alpha=1,fade=t=out:st=8:d=0.5:alpha=1[lg];[0:v][lg]overlay=W-w-40:40" -c:a copy "with_logo.mp4"

# Kinetic word pop: scale text via zoompan on a text card (simple approach)
ffmpeg -f lavfi -i "color=c=black:s=1080x1920:d=1:r=30" -vf "drawtext=fontfile='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf':text='WAIT':fontcolor=yellow:fontsize=140:x=(w-text_w)/2:y=(h-text_h)/2" -c:v libx264 -pix_fmt yuv420p "word_pop.mp4"
```

Quote paths and escape colons in drawtext. More: [ffmpeg recipes](../../../shared/references/ffmpeg-recipes.md).

## Beginner / Creator / Professional

- **Beginner:** editor title templates recolored to brand, one lower-third style, ≤3 s intro, big readable text.
- **Creator:** custom template package (titles, lists, end screen), SFX synced, kinetic captions distinct from graphics, consistent system across series.
- **Professional:** MOGRT/Fusion macro library, brand guidelines doc, alpha masters, versioned templates, accessibility contrast checks.

## Checklist

- [ ] Every graphic has a job; text ≤7 words per title
- [ ] One font family/palette across the whole package
- [ ] Reading time respected; entrances/exits eased, holds still
- [ ] Safe zones respected per platform; no caption collisions
- [ ] SFX synced within 1–2 frames, below dialogue
- [ ] Brand colors/fonts licensed and correct after export
- [ ] Templates/alpha masters archived for reuse

## Common mistakes

- 10-second animated intro before the hook; viewers leave during your logo.
- Template-default fonts/colors every other channel also uses.
- Text too small, too long, or gone before it can be read.
- Everything animating at once; nothing readable.
- Graphics covering faces, products, captions, or platform UI.
- No easing — linear motion looks robotic and cheap.

## Example prompts

- "Design a lower-third system for my interview channel: name, role, brand colors #111827/#F59E0B."
- "Make a 2-second logo sting plan with sound for my cooking videos."
- "Animate this 5-item list as kinetic text for a vertical video."
- "My titles look amateur — critique sizes, timing, and animation."
- "Build reusable chapter-title and end-screen templates in Resolve Fusion."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
