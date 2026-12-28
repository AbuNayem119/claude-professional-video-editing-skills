---
name: fashion-and-beauty
description: Edit fashion lookbooks, outfit videos, makeup tutorials, skincare and beauty content, and haul/try-on videos. Use for "fashion reel", "makeup tutorial", "outfit transition", "skincare routine video", or beauty product demo. Not for paid product commercials (product-ad-commercial), fitness content (fitness-and-gym-video), or wedding films (wedding-video).
---

# Fashion and Beauty Video

## Overview

Fashion and beauty video sells transformation and texture: fabric movement, fit on a real body, makeup steps that viewers can actually follow, and skin that still looks like skin. Two forms dominate — lookbook/outfit (mood, movement, styling) and tutorial/review (steps, shades, honest results) — both fail when color is inaccurate or filters quietly fake the result.

## When to use / not use

- **Use:** lookbooks, outfit-of-the-day and transition reels, makeup tutorials, skincare routines, hair styling, hauls/try-ons, boutique promos, runway/backstage edits.
- **Use:** beauty product demos and shade swatches for social commerce.
- **Not for:** paid commercials with claims/CTA structure — use `product-ad-commercial` (its claims rules still apply here).
- **Not for:** workout/fitness transformation content — use `fitness-and-gym-video`.
- **Not for:** bridal/wedding films — use `wedding-video`.

## Inputs to ask for

1. Form and placement: lookbook reel, tutorial (YouTube 16:9 or vertical), haul, boutique ad; lengths per platform.
2. Products/garments: names, shades/sizes, prices/links if shown, gifted/sponsored status for disclosure.
3. Model/creator: releases, comfort boundaries for try-on framing, skin tone range for shade accuracy.
4. Brand guidelines if boutique/brand work: colors, fonts, logo, prohibited edits (e.g., no body reshaping).
5. Music rights: commercial license for brand work; trending audio rules for creator accounts.
6. Reference videos for pacing/grade; before/after expectations and what is honestly achievable.

## Workflow (start to finish)

1. **Goal.** Inspire/save/share (lookbook), teach (tutorial), or sell (haul/boutique) — pick one primary.
2. **Script/plan.** Lookbook 20–30 s: strongest look first 0–3 s → 4–6 looks, 3–5 s each → detail close-ups → brand/CTA end. Tutorial 6–12 min YouTube or 45–90 s vertical: finished look 0–5 s → products list → steps in application order → final reveal + wear check.
3. **Shooting guide.** Soft diffused key (window + sheer or softbox), neutral background for tutorials, full-length mirror-distance framing for outfits plus fabric/detail close-ups; shoot transitions with matched pose/position marks on floor; makeup steps at 4K for crop-ins; color checker or gray card for shade accuracy.
4. **Organize.** Bins by look/step; mark cleanest transition takes (pose match), note any shot with filter/beauty mode accidentally on.
5. **Rough cut.** Lookbook to music beats; tutorial in true application order with product supers.
6. **Fine cut/pacing.** Beat cuts for fashion, step clarity for tutorials; remove dead blending/application time with jump cuts, keep technique visible.
7. **B-roll.** Fabric texture, jewelry/shoe details, product close-ups, street-style movement, backstage moments.
8. **Color.** Accurate garment/shade color first, flattering skin second, mood grade last — in that order.
9. **Audio.** Music-led lookbooks; clear VO/talking for tutorials; −14 LUFS.
10. **Captions/text.** Product/shade/size supers, step labels, disclosure for gifted/sponsored items.
11. **Thumbnail/title.** Finished look or strongest outfit; title names look/occasion/products.
12. **Export.** 9:16 reels, 16:9 tutorial master, 4:5 feed, cover frames per look if carousel.
13. **Upload/delivery checklist.** Disclosure present, links/prices current, shade names correct, releases filed.

## Pacing and cut rules

- Strongest look/result in first 3 s; never open a tutorial with 30 s of talking before showing the outcome.
- Lookbook: cut on beat or movement (spin, step, fabric toss); each look 3–5 s, detail insert 1–2 s.
- Transitions: match pose, position, and camera height; cut on the motion peak (jump, hand cover, spin).
- Tutorial steps: show application in real time for technique-critical parts (liner, contour placement), speed-ramp blending 2–4×.
- Try-on/haul: full outfit hold 3–4 s front + turn, then detail; state size worn and fit notes on screen.
- End: final look hold 2–3 s + CTA (shop link, follow, part 2) — not a fade to black mid-pose.

## Color

- Garment and makeup shade accuracy is a trust issue: white-balance to neutral, check against real product, avoid saturation that shifts reds/pinks.
- Skin: even and natural; retain texture — heavy smoothing/plastic skin reads as filtered and undermines tutorials.
- Lookbook mood grades allowed if product color stays recognizable; boutique work must match stock.
- Mixed boutique lighting (warm spots + daylight) corrected per shot before any look.

## Audio, music and SFX

- Lookbook: licensed track cut to beats; align look changes to downbeats, drop on reveal.
- Tutorial: voice forward, lav or close mic, music ducked 12 dB; remove room echo from tiled bathrooms.
- Subtle SFX only: fabric whoosh on transitions, soft pop on product supers — tasteful, brand-dependent.
- −14 LUFS integrated, ≤ −1 dBTP; muted version must still read via captions/supers.

## Captions and text

- Product supers: brand + product + shade/size exactly as sold; price/link only if kept current.
- Step captions for tutorials so muted viewers can follow; ingredient/skin-type notes for skincare.
- **Disclosure:** gifted, sponsored, or affiliate content labeled early in-video and per platform rules.
- **Honesty:** no beauty filters, skin smoothing, or body reshaping presented as product results; before/after same lighting/angle/no filter, timeframe stated for skincare claims.
- Health-adjacent claims (acne cure, anti-aging reversal) need substantiation — cosmetic language only unless evidence exists.

## Thumbnail and title

- Thumbnail: finished look close-up or full outfit, face visible, ≤ 4 words ("5 Work Outfits", "Glass Skin Routine").
- Title: occasion + items + constraint — "3 Wedding Guest Outfits Under $100" outperforms "Haul!!".
- Cover frame for reels: best look, text in safe zone, consistent series branding.

## Export presets

| Placement | Spec |
|---|---|
| Reels/TikTok/Shorts | 1080×1920, 15–45 s lookbook / 45–90 s tutorial, burned-in captions |
| YouTube tutorial/haul | 1920×1080, H.264 CRF 17–18, SRT, chapters per step/look |
| Feed post | 1080×1350 (4:5) |
| Boutique website/lookbook | 1920×1080 or 1080×1350, muted-safe loop, brand end card |
| Archive master | Source resolution, CRF 16 |

Details: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** beat markers for look cuts, Essential Graphics product supers, Lumetri HSL for shade protection.
- **DaVinci Resolve:** skin-tone qualifier work, noise reduction for low-light runway, Fusion titles.
- **CapCut:** transition templates and auto-captions; disable default beauty filters before export and verify music rights for brand work.
- Keep a shade/product super template; wrong shade name is the most common correction request.

## FFmpeg workflow

```bash
# Vertical reel with captions
ffmpeg -i lookbook_edit.mov -vf "scale=1080:1920,subtitles=captions.ass" \
  -c:v libx264 -crf 18 -preset slow -c:a aac -b:a 256k lookbook_9x16.mp4
# Extract cover frames at set times for look selection
ffmpeg -i lookbook_9x16.mp4 -vf "fps=1/5,scale=540:960" cover_%02d.jpg
# Loudness normalize
ffmpeg -i lookbook_9x16.mp4 -af loudnorm=I=-14:TP=-1:LRA=11 -c:v copy \
  -c:a aac -b:a 256k lookbook_final.mp4
```

Helpers: `../../../shared/scripts/vertical_reframe.py`, `subtitle_burn.py`, `thumbnail_extract.py`; recipes in `../../../shared/references/ffmpeg-recipes.md`.

## Beginner / Creator / Professional

- **Beginner:** phone + window light, one look/tutorial, vertical, captions, no beauty filter, honest shade names.
- **Creator:** multi-look beat-cut reel, transition matching, product supers, disclosure routine, series branding.
- **Professional:** styled shoot, color-checked shade accuracy, brand motion package, multi-placement deliverables, model releases managed.

## Checklist

- [ ] Strongest look/result in first 3 s
- [ ] Garment/shade colors accurate; skin texture retained, no hidden filter
- [ ] Product/shade/size supers correct; prices/links current
- [ ] Gifted/sponsored/affiliate disclosed early
- [ ] Before/after same conditions; claims cosmetic unless substantiated
- [ ] Music licensed for the account type; muted version reads clearly

- [ ] Shade/size supers proofread against product listings
- [ ] Beauty filters confirmed off in camera and editor
- [ ] Model/creator releases and usage rights on file
- [ ] Affiliate/gift disclosure present in video and caption
- [ ] Cover frames exported per look for carousel use
- [ ] Links/prices checked live before publishing

## Common mistakes

- Beauty filter left on, then claiming the product created the skin.
- Saturation shifting lipstick/dress color away from the real shade.
- Tutorial that hides technique with jump cuts at the critical step.
- Transition cuts with mismatched pose/position that jar instead of wow.
- Wrong shade names, expired prices, undisclosed gifted products.
- Plastic skin smoothing and body reshaping that erode trust (and may breach brand/ad rules).

## Example prompts

- "Cut these outfit clips into a 25 s beat-synced lookbook reel, strongest look first, product supers on each look."
- "Edit this makeup footage into a 60 s vertical tutorial: finished look first, step captions, shade names correct."
- "Check this skincare video for filter use, claim language, and disclosure before I post it."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
