---
name: travel-video
description: Edit travel vlogs, destination films, itinerary guides, hotel and tour promos, and travel reels. Use for "travel video", "destination film", "trip vlog", "itinerary video", or drone-and-B-roll travel edits. Not for property tours (real-estate-video), restaurant-only promos (restaurant-and-food-video), or corporate films (corporate-and-company-profile).
---

# Travel Video

## Overview

Travel video makes viewers feel they went somewhere and helps them plan going themselves: a clear route or story, honest costs/logistics when it's a guide, and footage sequenced so places connect instead of becoming a pretty slideshow. Forms: cinematic destination film, vlog/guide (talking + B-roll), itinerary breakdown, and short vertical reels cut from the same trip.

## When to use / not use

- **Use:** destination films, travel vlogs, itinerary/cost guides, hotel/resort/tour promos, road-trip and hiking films, travel reels.
- **Use:** tourism-board and travel-brand content with disclosure.
- **Not for:** selling a specific property — use `real-estate-video`.
- **Not for:** a single restaurant promo — use `restaurant-and-food-video`.
- **Not for:** unrelated daily-life vlogging at home — use `youtube-vlog`.

## Inputs to ask for

1. Form and placement: 8–15 min YouTube guide, 2–4 min destination film, 30–60 s reels; aspect per platform.
2. Route/itinerary: places in visit order, days, transport, costs if guide-style, what to recommend or warn about.
3. Footage inventory: drone, action cam, phone, talking pieces; gaps that need maps/photos/stock (licensed).
4. Sponsorship: hosted stays/tours, affiliate links, tourism-board brief and disclosure requirements.
5. Music licensing for commercial/creator use; location filming/drone permissions where relevant.
6. Audience language/captions; names spelling for places (local + English) for supers and maps.

## Workflow (start to finish)

1. **Goal.** Inspire (film), inform (guide), or sell (hotel/tour promo) — structure follows the choice.
2. **Script/plan.** Guide: Hook/best moment 0–30 s → route overview + map → each stop (arrive, experience, cost/tip) → total budget/logistics → verdict/CTA. Destination film: dawn→day→dusk arc or journey arc, minimal VO. Reel: best shot 0–3 s → 6–10 highlight shots → location end card.
3. **Shooting guide.** Establishing wide + medium + detail per place; talking pieces with landmark in frame; transitions (door, tunnel, walking into frame); sunrise/sunset hero shots; drone reveals where legal; record 10 s ambience per location; shoot vertical-safe center action for reel cutdowns.
4. **Organize.** Bins by day/place; sync drone/action/phone by time; mark hero shots and talking selects; log place-name spellings.
5. **Rough cut.** Story/route order first with talking/VO spine; map inserts where geography changes.
6. **Fine cut/pacing.** Trim travel dead time (queues, transit) to story beats; keep one honest friction moment in guides — pure perfection reads as an ad.
7. **B-roll.** Details that prove place: food, craft, transit, weather, locals (with consent), signage.
8. **Color.** Consistent grade across cameras/days; sky and sea believable, skin natural in harsh sun.
9. **Audio.** VO/talking clear, location ambience under B-roll, licensed music arc; −14 LUFS.
10. **Captions/text.** Place-name supers, cost/distance supers in guides, burned-in captions for reels, SRT for YouTube.
11. **Thumbnail/title.** Landmark + human scale or expression; title with place + promise (days, budget, itinerary).
12. **Export.** 16:9 master, 9:16 reels per stop, 4:5 feed cut; chapters per place.
13. **Upload/delivery checklist.** Disclosure in video + description, costs dated, links checked, drone/stock licenses filed.

## Pacing and cut rules

- Best visual or promise in first 5 s (guide) / 3 s (reel); no airport-montage cold open unless it is the story.
- Destination film shots 2–5 s, slower for landscapes (4–7 s) so scale registers; cut on movement or music phrase.
- Guide segments: 60–120 s per stop; talking pieces ≤ 20 s before B-roll covers the voice.
- Speed-ramp transit/walking 2–8×; hyperlapse for city movement; never ramp a moment whose sound matters.
- Map/route recap every 2–3 stops in long guides so viewers stay oriented.
- End: verdict + practical next step (best season, budget total, booking note) 15–30 s, then end screen.

## Color

- Match phone/drone/action-cam footage: white balance and saturation first, shared look second.
- Protect sky/sea gradients from banding; avoid neon teal water and orange skin from travel LUTs.
- Golden-hour warmth kept, midday harshness softened with highlight roll-off, not fake sunset grades at noon.
- Night markets/cities: noise reduction before saturation; neon colors controlled, faces readable.

## Audio, music and SFX

- Licensed music with an arc (build for journey, calm for landscape); commercial terms for brand/tourism work.
- Location ambience (waves, market, bells) layered low under B-roll sells place better than music alone.
- Talking pieces: wind protection noted in edit — de-wind/de-noise, or cover with B-roll + VO re-record.
- Whooshes only on map/transition moments; natural sound for reveals. −14 LUFS, ≤ −1 dBTP.

## Captions and text

- Place supers: local name + English if different, first appearance each stop; distances/times/costs with currency and date ("~$12, Jan 2026 prices").
- Burned-in captions for reels and muted feed; SRT + chapters for YouTube guides.
- **Disclosure:** hosted trips, free stays/tours, and affiliate links disclosed early in-video and in description.
- Safety/legality notes where relevant: drone restrictions, restricted areas, scams, seasonal closures — verified, not rumored.
- Respect local rules and people: sacred sites, no-filming areas, and identifiable locals need consent.

## Thumbnail and title

- Thumbnail: landmark large, person small for scale or face with genuine reaction, ≤ 4 words ("3 Days in Kyoto").
- Title: place + timeframe/budget/promise — "48 Hours in Lisbon: Full Itinerary & Costs".
- Reel cover: single strongest frame, place name in safe zone, series-consistent style.

## Export presets

| Placement | Spec |
|---|---|
| YouTube guide/film | 1920×1080 (3840×2160 if shot 4K), H.264 CRF 17–18, SRT, chapters |
| Reels/TikTok/Shorts | 1080×1920, 20–60 s, burned-in captions, place super early |
| Feed post | 1080×1350 (4:5) |
| Hotel/tour website | 1920×1080, muted-safe loop version plus voiced master |
| Archive master | Source resolution, CRF 16 |

Details: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** multicam/timecode sync across cameras, Essential Graphics maps and place supers, auto-captions.
- **DaVinci Resolve:** cross-camera color matching, noise reduction for night footage, Fusion map animation.
- **CapCut:** fast vertical reels from trip highlights, captions, beat cuts; verify music rights for brand work.
- Keep a place-name/cost spreadsheet synced to supers — spelling corrections are the top revision.

## FFmpeg workflow

```bash
# YouTube master
ffmpeg -i travel_edit.mov -vf scale=1920:1080 -c:v libx264 -crf 17 -preset slow \
  -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart travel_16x9.mp4
# Vertical reel with captions
ffmpeg -i reel_edit.mov -vf "scale=1080:1920,subtitles=captions.ass" \
  -c:v libx264 -crf 18 -c:a aac -b:a 256k travel_9x16.mp4
# Contact sheet to pick hero/thumbnail frames
ffmpeg -i travel_16x9.mp4 -vf "fps=1/20,scale=480:-1,tile=4x4" contact_sheet.jpg
```

Helpers: `../../../shared/scripts/vertical_reframe.py`, `subtitle_burn.py`, `thumbnail_extract.py`, `loudness_normalize.py`; recipes in `../../../shared/references/ffmpeg-recipes.md`.

## Beginner / Creator / Professional

- **Beginner:** phone footage in route order, place supers, licensed music, one 60 s reel + one 5 min guide.
- **Creator:** drone + action-cam coverage, map graphics, cost breakdowns, chapters, reel series per stop.
- **Professional:** tourism/brand brief, multi-day shoot plan, color-managed multi-camera grade, disclosure and permits managed, multi-placement package.

## Checklist

- [ ] Route/story clear; viewer always knows where they are
- [ ] Place names, costs (dated), distances verified
- [ ] Hosted/sponsored elements disclosed early
- [ ] Drone/stock/music licenses and location permissions filed
- [ ] Colors matched across cameras; sky/sea believable
- [ ] Master + reels exported; chapters and captions done

- [ ] Place-name spellings checked against local usage
- [ ] Costs dated with currency; links rechecked
- [ ] Hosted stays/tours disclosed in video and description
- [ ] Drone and location permissions documented
- [ ] Chapters set per stop; map inserts oriented correctly
- [ ] Reel cutdowns exported per stop with place supers

## Common mistakes

- Pretty slideshow with no route, story, or practical information.
- Opening with airports/packing while the destination waits minutes.
- Neon travel-LUT grade: teal sea, orange skin, banding skies.
- Undisclosed free hotel/tour presented as independent discovery.
- Outdated prices and misspelled place names in supers.
- Drone footage from restricted areas; filming people/sacred sites without consent.

## Example prompts

- "Edit this trip footage into a 10-minute itinerary guide with map inserts, cost supers, and chapters per stop."
- "Cut a 40 s vertical destination reel: best shot first, place supers, licensed music, location end card."
- "Structure this hotel footage into a 90 s promo with room, pool, dining, and area highlights plus booking CTA."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
