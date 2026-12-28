---
name: saas-and-app-demo
description: Edit SaaS product demos, app walkthroughs, feature launch videos, onboarding and explainer videos with screen capture. Use for "app demo video", "SaaS explainer", "feature walkthrough", "product tour", or screen-recording edits. Not for gadget reviews (tech-review-gadget), paid product ads (product-ad-commercial), or courses (tutorial-and-online-course).
---

# SaaS and App Demo Video

## Overview

A SaaS/app demo must make a viewer understand one workflow and believe it saves time — on a phone-sized screen, often muted. Screen capture clarity is everything: readable UI, deliberate zoom/pan to the action, visible cursor, and a script that shows outcomes instead of narrating menus. Forms: 60–90 s product tour, feature launch, onboarding walkthrough, and vertical app reels.

## When to use / not use

- **Use:** product tours, feature announcements, onboarding/help videos, app store preview videos, sales demos, changelog videos.
- **Use:** vertical feature reels for social.
- **Not for:** hardware reviews — use `tech-review-gadget`.
- **Not for:** paid ads where the screen is one element — use `product-ad-commercial`.
- **Not for:** long-form courses teaching a skill — use `tutorial-and-online-course`.

## Inputs to ask for

1. Product, audience, one workflow/outcome to prove; placement (landing page, YouTube, app store, social) and lengths.
2. Demo account with realistic seeded data; **no real customer/personal data** anywhere on screen.
3. Script or feature list, approved claims/metrics, pricing/plan names if shown, CTA (trial, demo, download).
4. Brand: logo, colors, fonts, UI theme (light/dark), cursor/highlight style.
5. Screen capture source: app version, device/resolution, notifications disabled, clean desktop/browser.
6. VO: human, AI voice (disclose if required), or captions-only; languages needed.

## Workflow (start to finish)

1. **Goal.** One workflow, one outcome, one CTA: "Create and send an invoice in 40 seconds — start free."
2. **Script/plan.** 75 s tour: Problem/outcome hook 0–8 s → Workflow steps 8–55 s (3–5 steps) → Result/proof 55–68 s → CTA 68–75 s. VO ≈ 160 words for 75 s; write to the clicks, not around them.
3. **Capture guide.** Record at 1920×1080 minimum (2560×1440 preferred for zoom headroom), 30/60 fps, UI scale 100–125%, cursor visible and enlarged, notifications/focus mode on, seeded demo data, rehearse the click path; capture each step as its own take with 1 s handles.
4. **Organize.** Bins by step; label takes with UI version/date so outdated screens are caught after product updates.
5. **Rough cut.** VO spine first, screen action synced so the click lands as it's named.
6. **Fine cut/pacing.** Cut loading/waiting, speed-ramp typing, zoom to each action area before the click.
7. **B-roll.** Talking-head intro/outro optional, customer quote, integration logos (permitted), result dashboard.
8. **Color.** UI colors exact; background/brand frame consistent; no grade that shifts brand or status colors.
9. **Audio.** Clear VO, subtle UI clicks, licensed music bed; −14 LUFS.
10. **Captions/text.** Burned-in captions, step supers, callout highlights; privacy check every frame.
11. **Thumbnail/title.** UI hero + outcome text; title states workflow + benefit.
12. **Export.** 16:9 landing/YouTube, 9:16 social, app-store spec versions, muted autoplay cut.
13. **Upload/delivery checklist.** UI version current, claims/metrics approved, no real data visible, CTA link works, project archived for re-capture after updates.

## Pacing and cut rules

- Outcome/result visible in first 8 s; never open with login screen or logo animation over 2 s.
- One action per shot; zoom/pan to the control **before** the click, hold 0.5 s after so viewers register the change.
- Cursor moves deliberately: ease in, pause on target, click highlight/ripple; no frantic circling or teleporting without a cut.
- Cut waits: loading spinners, page loads, typing (speed-ramp 3–6× or cut to filled form).
- Step supers numbered ("Step 2: Add items") for onboarding; feature tours use benefit supers instead.
- End card 3 s: product name, CTA, URL/app-store badge; muted version still converts.

## Color

- Capture color-accurate: brand and UI status colors (success green, error red) must read correctly.
- Frame screen capture on brand background with subtle shadow; keep contrast so UI text stays legible at phone size.
- Dark-mode UI on light feeds: add border/frame so edges don't vanish.
- No cinematic LUTs over UI; grade only talking-head/B-roll to match.

## Audio, music and SFX

- VO forward and paced to actions; record after picture lock or time script to click points.
- Music: licensed instrumental bed ducked 12 dB; drop under key result moment.
- UI SFX: soft click on important actions, subtle success chime on completion — consistent, not cartoonish.
- −14 LUFS, ≤ −1 dBTP; captions carry the full message muted.

## Captions and text

- Burned-in captions for social/landing autoplay; SRT for YouTube/help center.
- Callouts: highlight box/arrow on the exact control, held until the click; ≤ 6 words per super.
- **Privacy:** demo/seeded data only — hide real names, emails, revenue, tokens, API keys, browser tabs, notifications, and file paths; blur is a last resort, re-capture clean is the fix.
- Metrics/claims ("saves 5 hours/week") need substantiation and approval; pricing/plan names current at publish.
- AI voice/avatar disclosed where platform or client policy requires.

## Thumbnail and title

- Thumbnail: clean UI hero screen + outcome in ≤ 4 words ("Invoices in 40 Seconds"); face optional for creator-led demos.
- Title: workflow + benefit + product — "How to Automate Reports in [Product] (2-Minute Tour)".
- App-store preview: first frame must sell without sound; feature text large, UI uncluttered.

## Export presets

| Placement | Spec |
|---|---|
| Landing page / YouTube | 1920×1080, H.264 CRF 17–18, AAC 256k, SRT, chapters for long tours |
| Reels/TikTok/Shorts | 1080×1920, 30–60 s, burned-in captions, UI zoomed for phone legibility |
| App Store preview | Per current Apple/Google spec (device frame, length, no pricing claims if banned) |
| Help center | 1920×1080, chapters per step, captions, version noted in description |
| Archive master | Source resolution, CRF 16, plus project for re-capture |

Details: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** scale/position keyframes for zoom-pan, Essential Graphics callouts, auto-captions, cursor highlight via tracked circle graphic.
- **DaVinci Resolve:** Fusion callouts/highlights, Fairlight VO, smooth zoom with easing in Edit page.
- **CapCut:** quick vertical feature reels and captions; keep master tour in Premiere/Resolve for precise zoom control.
- Dedicated capture tools (Screen Studio, Camtasia, OBS) for cursor smoothing/zoom — edit still follows the rules above.

## FFmpeg workflow

```bash
# Landing-page master
ffmpeg -i demo_edit.mov -vf scale=1920:1080 -c:v libx264 -crf 17 -preset slow \
  -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart demo_16x9.mp4
# Zoom into a UI region (crop 1280x720 at x=320,y=180, scale up)
ffmpeg -i capture.mp4 -vf "crop=1280:720:320:180,scale=1920:1080" \
  -c:v libx264 -crf 17 -c:a copy demo_zoom.mp4
# Vertical version with captions (from vertical-safe edit)
ffmpeg -i demo_vertical.mov -vf "scale=1080:1920,subtitles=captions.ass" \
  -c:v libx264 -crf 18 -c:a aac -b:a 256k demo_9x16.mp4
```

Helpers: `../../../shared/scripts/subtitle_burn.py`, `loudness_normalize.py`, `silence_cut.py`, `thumbnail_extract.py`; recipes in `../../../shared/references/ffmpeg-recipes.md`.

## Beginner / Creator / Professional

- **Beginner:** clean screen recording, seeded data, captions-only 60 s tour, zoom on each click, CTA end card.
- **Creator:** scripted VO, cursor emphasis, callouts, vertical feature reels, chapters for help videos.
- **Professional:** motion-brand package, multi-language VO/captions, app-store variants, version-controlled re-capture workflow after UI updates.

## Checklist

- [ ] Outcome in first 8 s; one workflow, one CTA
- [ ] UI readable at phone size; zoom before every key click
- [ ] Cursor visible, deliberate, click highlighted
- [ ] No real customer/personal data, tokens, or notifications visible
- [ ] Claims/metrics/pricing approved and current; UI version current
- [ ] Works muted; exports per placement named and QC'd

- [ ] Demo account data is seeded, never real customer data
- [ ] Notifications, tabs, and tokens hidden in every frame
- [ ] UI version matches the live product at publish
- [ ] Cursor visible and click highlights consistent
- [ ] CTA link and app-store badges tested
- [ ] Project archived for re-capture after UI updates

## Common mistakes

- Full-desktop capture shrunk until UI text is unreadable on phones.
- Cursor teleporting, circling, or invisible; clicks with no zoom or highlight.
- Real customer data, emails, or API keys visible in the demo account.
- Narrating every menu instead of showing the outcome workflow.
- Loading spinners and typing left in real time.
- Outdated UI/pricing left published after a product redesign.

## Example prompts

- "Edit this screen recording into a 75 s product tour: outcome first, zoom on each click, captions, trial CTA."
- "Cut a 40 s vertical feature reel from this demo with step supers and burned-in captions."
- "Check every frame of this app video for real data, notifications, or outdated UI before delivery."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
