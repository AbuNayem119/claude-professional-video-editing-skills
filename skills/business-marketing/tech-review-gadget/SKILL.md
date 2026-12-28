---
name: tech-review-gadget
description: Edit tech reviews, gadget unboxings, phone/camera/laptop reviews, comparisons, and buying guides. Use for "phone review video", "unboxing", "vs comparison", "camera test", or benchmark-led gadget edits. Not for paid product ads (product-ad-commercial), software walkthroughs (saas-and-app-demo), or automotive reviews (automotive-video).
---

# Tech Review / Gadget Video

## Overview

A tech review earns trust by showing evidence: real tests, side-by-side comparisons, screen recordings, and honest downsides — structured so a buyer can decide in 6–12 minutes (or 45–90 seconds vertical). Specs read aloud are filler; the edit must visualize performance, battery, camera, and everyday use.

## When to use / not use

- **Use:** phone/laptop/camera/audio/wearable reviews, unboxings, vs comparisons, buying guides, first-impressions and long-term reviews.
- **Use:** vertical short reviews and spec-highlight reels.
- **Not for:** brand-paid commercials — use `product-ad-commercial`; if the brand controls the message, it is an ad, label it.
- **Not for:** pure software/app walkthroughs — use `saas-and-app-demo`.
- **Not for:** cars/motorcycles — use `automotive-video`.

## Inputs to ask for

1. Product, price/region, review unit source (bought, loaned, gifted), embargo date, affiliate links.
2. Test material: benchmarks run, battery test method, camera samples, comparison devices available.
3. Audience and verdict angle: who should buy/skip; placement (YouTube 16:9, vertical short).
4. Footage: talking head, product B-roll, screen recordings, test footage; brand assets/B-roll usage rights.
5. Sponsorship: segment sponsor, disclosure wording, claims the sponsor may/may not review.
6. Specs verified from manufacturer + measured values; known issues/recalls to mention.

## Workflow (start to finish)

1. **Goal.** Help a defined buyer decide; verdict and who-it's-for stated up front in planning.
2. **Script/plan.** 8 min review: Verdict hook 0–30 s → Design/build → Display → Performance (tests) → Camera/audio → Battery → Software → Downsides → Price vs rivals → Final verdict. Unboxing 4–7 min: box contents → first boot → key features → first impressions (not a full review).
3. **Shooting guide.** Talking head eye-level with product in hand; top-down desk shots for unboxing/ports; macro details; screen capture at native resolution; camera tests in matched scenes (day, low light, portrait, video stabilization walk); comparison devices side-by-side same framing/lighting.
4. **Organize.** Bins by section/test; label camera samples by device/settings; keep raw test files for re-checks.
5. **Rough cut.** Script spine first; insert evidence (charts, samples, screen recs) under each claim.
6. **Fine cut/pacing.** Remove spec-list dead air; every claim gets a visual or a number within 5 s.
7. **B-roll.** In-hand use, ports/buttons, accessories, real-world scenarios (commute, desk, pocket).
8. **Color.** Accurate product color; camera-sample footage presented ungraded or labeled if graded.
9. **Audio.** Clear voice, product sound demos recorded clean (speakers, shutter, keyboard); −14 LUFS.
10. **Captions/text.** Spec supers, benchmark charts, price/region supers, disclosure.
11. **Thumbnail/title.** Product large + verdict tension; title names product + decision angle.
12. **Export.** 16:9 master with chapters, 9:16 short review, community-post frames if needed.
13. **Upload/delivery checklist.** Disclosure in video + description, affiliate notice, specs/prices re-verified, embargo respected.

## Pacing and cut rules

- Verdict or key finding in first 30 s; viewers who only watch the intro should still learn who it's for.
- Talking segments ≤ 25 s before B-roll/screen/chart covers the voice.
- Benchmark charts on screen 4–6 s with the takeaway spoken; highlight the reviewed device, mute rivals' bars.
- Camera samples: full-frame hold 3–5 s each, labeled device + mode; side-by-side wipes for comparisons.
- Unboxing: contents laid out in one overhead shot by minute 2; no 5-minute box-opening struggle.
- Short review 45–90 s: verdict → 3 strengths with evidence → 1–2 downsides → price/CTA.

## Color

- Product color accurate under neutral light; correct mixed desk lighting before grading.
- Camera test footage: no creative grade; if exposure/WB adjusted for fairness, label it.
- Screen recordings: avoid moiré by capturing digitally, not filming the screen, wherever possible.
- Consistent talking-head grade across review series builds channel identity.

## Audio, music and SFX

- Voice forward, de-essed, consistent across sessions; room echo controlled.
- Speaker/mic/headphone tests: same source clip, same distance/level, labeled; state recording chain limits.
- Music bed low (−24 LUFS-ish under voice) or none during tests; licensed for creator/commercial use.
- Subtle UI clicks only where they aid comprehension; −14 LUFS, ≤ −1 dBTP.

## Captions and text

- Spec supers verified; measured values labeled "measured" vs manufacturer claims.
- Prices with region/currency and date; note if price changed since filming.
- **Disclosure:** review unit (loaned/gifted/bought), sponsorship, and affiliate links disclosed early in-video and in description, per platform/law.
- **Honest testing:** same conditions for comparisons; no cherry-picked benchmarks without noting variance; downsides and bugs shown, not buried; sponsor does not approve the verdict — if they do, label as sponsored content.
- Burned-in captions for shorts; SRT + chapters for long reviews.

## Thumbnail and title

- Thumbnail: product hero angle, face/reaction optional, ≤ 4 words ("Worth $999?", "Camera King?") — question must be answered in video.
- Title: product + decision — "[Product] Review: The Battery Changes Everything" beats "[Product] Unboxing and Review!!!".
- Comparison thumbnails: both products, clear vs framing, no fake winner crown unless verdict supports it.

## Export presets

| Placement | Spec |
|---|---|
| YouTube review | 1920×1080 (3840×2160 if camera samples benefit), H.264 CRF 17–18, SRT, chapters |
| Shorts/Reels/TikTok review | 1080×1920, 45–90 s, burned-in captions, verdict early |
| Feed post | 1080×1350 (4:5) |
| Sponsor segment reuse | Per sponsor spec, disclosure retained |
| Archive master | Source resolution, CRF 16, plus raw test files |

Details: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** Essential Graphics benchmark charts, multicam comparison angles, auto-captions, screen-recording scale/crop.
- **DaVinci Resolve:** Fusion charts/labels, Fairlight voice chain, color-managed sample presentation.
- **CapCut:** vertical short reviews and captions; keep long-form evidence edits in Premiere/Resolve.
- Template charts/supers per series so numbers are the only thing that changes.

## FFmpeg workflow

```bash
# Review master
ffmpeg -i review_edit.mov -vf scale=1920:1080 -c:v libx264 -crf 17 -preset slow \
  -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart review_16x9.mp4
# Side-by-side camera comparison (two labeled samples)
ffmpeg -i sample_a.mp4 -i sample_b.mp4 -filter_complex \
  "[0:v]scale=960:1080[a];[1:v]scale=960:1080[b];[a][b]hstack" \
  -c:v libx264 -crf 17 -an comparison.mp4
# Vertical short with captions
ffmpeg -i short_edit.mov -vf "scale=1080:1920,subtitles=captions.ass" \
  -c:v libx264 -crf 18 -c:a aac -b:a 256k review_9x16.mp4
```

Helpers: `../../../shared/scripts/subtitle_burn.py`, `loudness_normalize.py`, `thumbnail_extract.py`; recipes in `../../../shared/references/ffmpeg-recipes.md`.

## Beginner / Creator / Professional

- **Beginner:** phone-shot talking + product B-roll, honest pros/cons, disclosure stated, 5–8 min or 60 s vertical.
- **Creator:** structured tests, benchmark charts, camera comparisons, chapters, short-form cutdown.
- **Professional:** lab-style repeatable tests, multi-device comparisons, sponsor workflow with editorial independence, embargo management.

## Checklist

- [ ] Verdict and who-it's-for clear in first 30 s
- [ ] Every major claim backed by test/sample/number on screen
- [ ] Review-unit/sponsor/affiliate disclosure early and in description
- [ ] Comparisons same conditions; samples ungraded or labeled
- [ ] Specs/prices verified with region and date; downsides included
- [ ] Chapters, captions, thumbnail/title match the actual verdict

- [ ] Benchmark method and conditions stated on screen
- [ ] Camera samples labeled by device and mode
- [ ] Embargo date/time confirmed before scheduling
- [ ] Affiliate and review-unit disclosure in description
- [ ] Price/region supers dated; specs proofread
- [ ] Raw test files archived for follow-up videos

## Common mistakes

- Reading the spec sheet for 10 minutes with no tests.
- Undisclosed gifted unit or sponsor-approved "review".
- Cherry-picked benchmarks and camera samples in unmatched scenes.
- Filming screens instead of screen-recording (moiré, flicker).
- Thumbnail/title promising a verdict the video doesn't deliver.
- Price supers with no region/date, stale within weeks.

## Example prompts

- "Edit this footage into an 8-minute phone review: verdict first, benchmark charts, camera comparisons, downsides section."
- "Cut a 60 s vertical review from this long video keeping verdict, three strengths, one downside, and price."
- "Build side-by-side camera comparison segments with labels from these sample clips."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
