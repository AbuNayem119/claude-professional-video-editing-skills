---
name: agriculture-and-farming-video
description: Edit farming videos, crop and livestock content, farm tours, agri-business promos, and rural documentary-style edits. Use for "farming video", "crop harvest video", "farm tour", "livestock video", or seasonal process edits. Not for restaurant promos (restaurant-and-food-video), travel films (travel-video), or corporate profiles (corporate-and-company-profile).
---

# Agriculture and Farming Video

## Overview

Agriculture video shows a process tied to seasons: soil preparation, sowing, growth, harvest, livestock care, and the people behind food. It serves farmers learning techniques, buyers trusting a producer, and audiences who simply love rural work. Accuracy about season, stage, and method is the credibility core — footage from the wrong growth stage quietly lies.

## When to use / not use

- **Use:** crop process/season series, harvest and machinery videos, livestock care, farm tours, agri-business and cooperative promos, farmer training videos, rural lifestyle channels.
- **Use:** produce/farm-brand storytelling for buyers and exporters.
- **Not for:** restaurant/cooking content — use `restaurant-and-food-video`.
- **Not for:** destination travel films — use `travel-video`.
- **Not for:** company profile of an agri firm with no field process — use `corporate-and-company-profile`.

## Inputs to ask for

1. Goal/audience: farmer education, buyer trust, channel growth, cooperative/NGO report; placement and lengths.
2. Crop/livestock, region, season and growth stage; correct local names and units (acre/hectare, kg/quintal).
3. Process steps to show in true order; inputs used (seed variety, fertilizer, irrigation) if educational.
4. Footage across stages or single-day shoot; drone permission for fields; people/livestock consent and safety rules.
5. Claims: yield, organic/certification status, prices — who verifies them.
6. Language/dialect for VO/captions; music licensing for commercial promos.

## Workflow (start to finish)

1. **Goal.** Teach a method, prove produce quality, or document a season — structure differs for each.
2. **Script/plan.** Process video: Result/field hero 0–10 s → Land prep → Sowing/planting → Care (irrigation, weeding, feeding) → Growth stages → Harvest → Sorting/packing → Yield/market/CTA. Farm tour: aerial establishing → crops → livestock → facilities → people → contact.
3. **Shooting guide.** Golden-hour field wides, drone rows/patterns where legal, ground-level process close-ups (hands, soil, seed, water), machinery action from safe positions, farmer talking pieces in-field; shoot same angle across growth stages for match cuts; 4K 50/60p for machinery/harvest slow-motion.
4. **Organize.** Bins by stage/date; log growth stage and date per clip so stages never get mixed; mark hero harvest/landscape shots.
5. **Rough cut.** True process/season order with VO/talking spine; time-lapse bridges between stages.
6. **Fine cut/pacing.** Compress repetitive labor with speed ramps/time-lapse; hold key technique and harvest payoff.
7. **B-roll.** Soil texture, irrigation water, pollinators, livestock detail, market/packing, family/team work.
8. **Color.** Natural greens and earth tones; sky believable; consistent across days/seasons.
9. **Audio.** Farmer voice clear over machinery/wind, natural farm ambience, licensed music; −14 LUFS.
10. **Captions/text.** Stage/day supers ("Day 45 after sowing"), input quantities, yield/price supers with verification.
11. **Thumbnail/title.** Lush field or harvest action + crop name; title with crop + stage/result.
12. **Export.** 16:9 YouTube/training master, 9:16 reels per stage, muted loop for buyer presentations.
13. **Upload/delivery checklist.** Stage/season accuracy checked by farmer, claims verified, drone/music licenses filed.

## Pacing and cut rules

- Hero field/harvest shot in first 5 s (reel: 2–3 s); viewers must know crop and scale immediately.
- Process steps 5–15 s each in long form; repetitive work (weeding, feeding) speed-ramped 4–16× or time-lapsed.
- Growth match cuts: same framing across stages, 1–2 s per stage, labeled with day count.
- Machinery shots 3–6 s with sound; slow-motion 50% for harvest discharge, seed flow, water.
- Training videos: technique at real speed with cue supers; never speed-ramp a step learners must copy timing from.
- End: yield/result + next step (subscribe for harvest part, buyer contact) 10–20 s.

## Color

- Greens accurate: crop health is information — yellowed leaves must not be graded lush, lush must not go neon.
- Earth/soil tones natural; white-balance across sunny/overcast days before shared look.
- Sky gradient protected in drone shots; avoid teal-orange grades that fake season.
- Livestock/coat colors true; interior shed footage noise-reduced, not over-saturated.

## Audio, music and SFX

- Farmer VO/talking: lav with wind protection; machinery noise ducked or covered with VO, not left roaring.
- Natural ambience (birds, water, livestock, machinery) layered low sells place and season.
- Music: licensed folk/acoustic instrumental for promos; training videos keep music minimal under instruction.
- No fake nature SFX that contradict season/region. −14 LUFS, ≤ −1 dBTP.

## Captions and text

- Stage supers with day counts and dates; input supers with quantities/units exactly as practiced.
- Local crop/variety names spelled as the farmer/community uses them; add common name if audience is wider.
- **Accuracy:** season, growth stage, and process order truthful; stock/other-farm footage labeled if used; yield/price/organic claims verified with records/certification.
- Chemical/fertilizer content: show label rates and protective equipment; no off-label recommendations.
- Burned-in captions for reels and farmer speech in dialect; SRT for training/YouTube.

## Thumbnail and title

- Thumbnail: green field rows or harvest action filling frame, crop name ≤ 3 words, farmer face optional for trust.
- Title: crop + stage/result + scale — "Rice Harvest: 2 Acres in One Day" beats "Farming Video".
- Series covers consistent: same layout, stage label changes (Sowing / Day 45 / Harvest).

## Export presets

| Placement | Spec |
|---|---|
| YouTube process/training | 1920×1080 (3840×2160 if shot 4K), H.264 CRF 17–18, SRT, chapters per stage |
| Reels/TikTok/Shorts | 1080×1920, 20–60 s, burned-in captions, stage super early |
| Feed post | 1080×1350 (4:5) |
| Buyer/cooperative presentation | 1920×1080, muted-safe supers, high bitrate |
| Archive master | Source resolution, CRF 16, dated stage footage retained |

Details: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** time-lapse assembly, Essential Graphics stage supers, auto-captions for farmer speech, Lumetri green protection.
- **DaVinci Resolve:** cross-day color matching, noise reduction for shed/dawn footage, Fusion labels/maps.
- **CapCut:** fast stage reels and captions; verify commercial music rights for agri-business accounts.
- Keep a stage/date log in the project so future season edits reuse correct footage.

## FFmpeg workflow

```bash
# YouTube master
ffmpeg -i farm_edit.mov -vf scale=1920:1080 -c:v libx264 -crf 17 -preset slow \
  -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart farm_16x9.mp4
# Time-lapse from stage stills (1 frame per day)
ffmpeg -framerate 2 -i stage_%03d.jpg -vf scale=1920:1080 \
  -c:v libx264 -crf 17 -pix_fmt yuv420p growth_timelapse.mp4
# Vertical reel with captions
ffmpeg -i reel_edit.mov -vf "scale=1080:1920,subtitles=captions.ass" \
  -c:v libx264 -crf 18 -c:a aac -b:a 256k farm_9x16.mp4
```

Helpers: `../../../shared/scripts/vertical_reframe.py`, `subtitle_burn.py`, `loudness_normalize.py`, `thumbnail_extract.py`; recipes in `../../../shared/references/ffmpeg-recipes.md`.

## Beginner / Creator / Professional

- **Beginner:** phone field footage in process order, stage supers, natural sound, one 60 s reel per stage.
- **Creator:** season-long series with match-cut growth, drone rows, chapters, yield results, reel cutdowns.
- **Professional:** agri-business/buyer films, multi-location shoots, verified claims/certification workflow, training packages with assessments.

## Checklist

- [ ] Crop, season, growth stage, and process order accurate
- [ ] Day-count/input/yield supers verified by farmer
- [ ] Organic/certification/price claims documented
- [ ] Chemical use shown with label rates and protective gear
- [ ] Drone/music licenses and people/livestock consent handled
- [ ] Master + reels exported; chapters/captions done

- [ ] Growth stage and day counts verified with the farmer
- [ ] Local variety names and units proofread
- [ ] Certification/yield documents filed with project
- [ ] Protective gear visible in chemical/machinery shots
- [ ] Drone permission for fields documented
- [ ] Stage footage archived with dates for season series

## Common mistakes

- Mixing growth stages so the crop "grows" backwards between cuts.
- Grading stressed/yellow crops lush green.
- Yield or organic claims with no records behind them.
- Machinery filmed from unsafe positions; no protective gear with chemicals.
- Stock footage of another region/season passed off as this farm.
- Units/names wrong for the audience (acres vs hectares, local variety names).

## Example prompts

- "Edit this season's clips into a 10-minute rice process video: land prep to harvest, day-count supers, yield result."
- "Cut a 40 s vertical harvest reel with machinery sound, stage super, and burned-in captions."
- "Make a 3-minute farm tour for buyers: aerial fields, crops, packing, certification and contact end card."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
