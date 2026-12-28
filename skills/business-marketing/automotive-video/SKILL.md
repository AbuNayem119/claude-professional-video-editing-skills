---
name: automotive-video
description: Edit car reviews, dealership promos, walkaround tours, exhaust/engine sound videos, and automotive reels. Use for "car review video", "dealership promo", "car walkaround", "exhaust sound video", or vehicle listing edits. Not for gadget reviews (tech-review-gadget), travel road-trip vlogs (travel-video), or product ads (product-ad-commercial).
---

# Automotive Video

## Overview

Automotive video sells the feeling and facts of a vehicle: design, interior space, driving character, sound, and running costs — shown safely and honestly. Forms: review (verdict-led), walkaround/listing (features and condition), dealership promo, and short sound/rolling reels. Engine/exhaust audio and rolling shots are the genre's signature; both need planning, not luck.

## When to use / not use

- **Use:** car/bike reviews, walkarounds, dealership and listing videos, EV range/charging tests, exhaust/engine sound features, detailing/restoration showcases, automotive reels.
- **Use:** comparison videos between rival models.
- **Not for:** road-trip story where the car is transport — use `travel-video`.
- **Not for:** paid manufacturer commercials — use `product-ad-commercial`.
- **Not for:** phones/gadgets in a car — use `tech-review-gadget`.

## Inputs to ask for

1. Vehicle: model/trim/year, price/region, mileage/condition if listing, key specs verified (power, range/economy, boot space).
2. Form/placement: 8–15 min review, 3–6 min walkaround, 30–60 s reel; aspect per platform.
3. Access: press car/dealer/owner permission, filming locations, track/private road availability, insurance.
4. Sponsorship: manufacturer loan, dealer partnership, affiliate/finance links — disclosure wording.
5. Footage plan: exterior, interior, driving (mounted cameras), sound recording, detail close-ups.
6. Brand/dealer guidelines, required disclaimers (finance examples, range test conditions).

## Workflow (start to finish)

1. **Goal.** Help buyers decide (review), sell this unit (listing), or build channel/dealer brand (reels/promo).
2. **Script/plan.** Review: Verdict hook 0–30 s → Exterior/design → Interior/tech → Practicality → Driving → Economy/range → Rivals/price → Verdict. Walkaround: exterior orbit → interior front/rear → boot → engine/charging → condition details → price/CTA.
3. **Shooting guide.** Golden-hour exteriors, polarizer to cut reflections, gimbal orbit + detail close-ups (lights, wheels, badges); interior wide + seat/space demos with a person of stated height; driving shots from mounted cameras (dash, suction, chase car with passenger operator); exhaust recorded stationary and drive-by with mic placed safely off-road; 4K 50/60p for rolling slow-motion.
4. **Organize.** Bins: exterior, interior, driving, sound, details, talking; sync multi-camera driving angles; flag plates/faces needing blur.
5. **Rough cut.** Script spine with talking/VO; evidence inserts (0–100, range test, boot load) under claims.
6. **Fine cut/pacing.** Rolling shots on music phrases; talking ≤ 25 s before B-roll; sound feature held long enough to hear.
7. **B-roll.** Controls in use, infotainment screen capture, charging/fueling, parking maneuver, night lights.
8. **Color.** Accurate paint color, controlled sky/road contrast, interior detail retained.
9. **Audio.** Voice clear over road noise; engine/exhaust featured clean; music licensed; −14 LUFS.
10. **Captions/text.** Spec/price supers, test-condition notes, disclosure, finance disclaimers.
11. **Thumbnail/title.** Three-quarter hero angle; title with model + verdict/price angle.
12. **Export.** 16:9 master with chapters, 9:16 reels (sound/rolling/walkaround), listing versions per portal.
13. **Upload/delivery checklist.** Specs/prices verified, disclosure present, plates privacy handled, licenses filed.

## Pacing and cut rules

- Hero angle or verdict in first 5 s (reel: first 2 s — rolling shot or exhaust start).
- Walkaround moves slow and complete: full orbit 8–12 s, interior pans 4–6 s so space reads.
- Driving segments alternate mounted interior, chase/rolling, and detail; no single angle over 10 s.
- Sound feature: cold start, rev, drive-by each held 4–8 s without music over the top.
- Review sections signposted with supers/chapters; practicality demos (boot load, rear legroom) in real time or lightly sped.
- End: verdict recap + price/CTA 10–20 s; listing end card with contact 3 s.

## Color

- Paint color must match the real car — buyers and owners notice; white-balance neutral, avoid saturation shifting reds/blues.
- Polarizer discipline in shoot beats fixing reflections in post; grade for sky gradient without banding.
- Interior: lift shadows for dark trim detail, protect infotainment screen highlights.
- Night shots: noise reduction first, headlight/taillight color believable.

## Audio, music and SFX

- Exhaust/engine: dedicated mic near exhaust (stationary) and roadside drive-by; avoid clipping on revs — record −12 dB headroom.
- In-car talking: lav + de-noise road/wind; note if cabin is genuinely loud — don't hide it, report it.
- Music licensed for commercial/dealer use; duck under voice and drop out for sound features.
- No fake exhaust SFX dubbed over a quiet car. −14 LUFS, ≤ −1 dBTP.

## Captions and text

- Spec supers verified: power, torque, 0–100, economy/range with test standard (WLTP/EPA) and conditions for measured tests.
- Price with region/currency/date; finance examples with full required disclaimer, legible and held.
- **Disclosure:** press loan, dealer partnership, sponsorship, affiliate links — early in-video and in description.
- **Driving safety:** never film handheld while driving; mounted cameras and passenger operators only; no speeding/stunts on public roads presented as normal; track/private-road footage labeled; seatbelts and legal driving on camera.
- Listing honesty: show defects, mileage, service history claims verified; plates blurred if owner/dealer requests.

## Thumbnail and title

- Thumbnail: front three-quarter hero, model name + ≤ 3-word tension ("Better Than Golf?", "300-Mile EV?").
- Title: model + verdict/decision — "[Model] Review: The Family EV to Beat?" beats "[Model] Full Review 2026".
- Reel cover: rolling shot or exhaust moment, model super in safe zone.

## Export presets

| Placement | Spec |
|---|---|
| YouTube review/walkaround | 1920×1080 (3840×2160 if shot 4K), H.264 CRF 17–18, SRT, chapters |
| Reels/TikTok/Shorts | 1080×1920, 20–60 s, burned-in captions/supers |
| Dealer website/listing portal | 1920×1080 or per portal spec, contact end card if allowed |
| Feed promo | 1080×1350 (4:5) |
| Archive master | Source resolution, CRF 16 |

Details: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** multicam driving sync, Essential Graphics spec supers, Lumetri paint-color protection, plate blur tracking.
- **DaVinci Resolve:** Fairlight exhaust/voice balance, noise reduction for night/interior, Fusion labels.
- **CapCut:** fast sound/rolling reels and captions; verify commercial music rights for dealer accounts.
- Template spec/price supers per model series; stale price is the top correction.

## FFmpeg workflow

```bash
# Review master
ffmpeg -i auto_edit.mov -vf scale=1920:1080 -c:v libx264 -crf 17 -preset slow \
  -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart review_16x9.mp4
# Vertical exhaust/rolling reel with captions
ffmpeg -i reel_edit.mov -vf "scale=1080:1920,subtitles=captions.ass" \
  -c:v libx264 -crf 18 -c:a aac -b:a 256k reel_9x16.mp4
# Loudness normalize (keep exhaust peaks controlled)
ffmpeg -i reel_9x16.mp4 -af loudnorm=I=-14:TP=-1:LRA=11 -c:v copy \
  -c:a aac -b:a 256k reel_final.mp4
```

Helpers: `../../../shared/scripts/vertical_reframe.py`, `subtitle_burn.py`, `loudness_normalize.py`, `thumbnail_extract.py`; recipes in `../../../shared/references/ffmpeg-recipes.md`.

## Beginner / Creator / Professional

- **Beginner:** phone walkaround in daylight, orbit + interior + boot, spec supers, parked-car talking only.
- **Creator:** structured review with driving/sound segments, chapters, vertical reels, disclosure routine.
- **Professional:** multi-camera rolling/chase coverage, measured tests, dealer/manufacturer workflow, finance-disclaimer compliance.

## Checklist

- [ ] Verdict/hero shot early; sections signposted
- [ ] Specs/prices/range verified with standard and date
- [ ] Press-loan/sponsor/affiliate disclosure present
- [ ] No handheld filming while driving; track footage labeled
- [ ] Paint color accurate; exhaust audio real and unclipped
- [ ] Plates/privacy handled; master + reels exported

- [ ] Finance example disclaimer legible and complete
- [ ] Range/economy figures labeled with test standard
- [ ] Number plates and bystander privacy handled
- [ ] Track/private-road footage labeled as such
- [ ] Press-loan/dealer disclosure in video and description
- [ ] Listing defects and mileage shown honestly

## Common mistakes

- Handheld phone filming from the driver's seat.
- Spec-sheet reading with no driving, space, or sound evidence.
- Fake exhaust audio or music burying the sound feature.
- Range/economy claims with no test standard or conditions.
- Undisclosed manufacturer loan or dealer-paid "review".
- Paint color shifted by heavy grade; listing defects hidden.

## Example prompts

- "Edit this footage into a 10-minute car review: verdict first, interior space demo, driving, economy, rivals."
- "Cut a 40 s vertical exhaust-sound reel: cold start, rev, drive-by, model super, no music over the sound."
- "Make a 4-minute dealership walkaround with condition details, price super, and contact end card."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
