---
name: real-estate-video
description: Edit real estate listing videos, property tours, agent walkthroughs, and development promos. Use for "house tour video", "listing video", "property walkthrough", drone exterior, or Reels tour of a home/apartment. Not for travel destination films (travel-video), corporate offices (corporate-and-company-profile), or DIY renovation (diy-craft-and-home-video).
---

# Real Estate Video

## Overview

A listing video sells a viewing, not just a house: in 60–120 seconds a buyer should understand layout, light, scale, and neighborhood feel — honestly. Smooth movement, bright accurate color, and correct facts (price, beds, baths, area) matter more than cinematic tricks that misrepresent the space.

## When to use / not use

- **Use:** MLS/listing tours, agent walk-and-talk tours, new-development promos, rental listings, neighborhood showcases, vertical Reels/TikTok tours.
- **Use:** before/after renovation showcases for agents/flippers (with honest labeling).
- **Not for:** destination/travel films — use `travel-video`.
- **Not for:** how-to renovation content — use `diy-craft-and-home-video`.
- **Not for:** company profile of the agency itself — use `corporate-and-company-profile`.

## Inputs to ask for

1. Listing facts verified by agent: price, beds/baths, floor area, lot, address/area, key features, open-house date.
2. Footage: drone exterior, gimbal interiors, agent pieces; or shooting access, staging state, best light time.
3. Placement: MLS/YouTube 16:9, Instagram/Reels 9:16, portal spec (some portals ban branding/contact overlays).
4. Branding: agent/brokerage logo, colors, contact details, required brokerage disclosure.
5. Music license for commercial listing use; drone pilot licensing/permission for the location.
6. Anything that must not be shown (tenant belongings, security details, neighbor properties).

## Workflow (start to finish)

1. **Goal.** Book viewings from qualified buyers; decide hero feature (view, kitchen, garden, location) that opens the video.
2. **Script/plan.** 90 s tour: Exterior/hero 0–8 s → Entry/living 8–25 s → Kitchen/dining 25–40 s → Bedrooms/baths 40–60 s → Outdoor/amenities 60–75 s → Neighborhood + CTA 75–90 s. Agent VO or on-camera intro/outro optional.
3. **Shooting guide.** Declutter, lights on, blinds open, toilet seats down, mirrors checked for camera reflection; gimbal at chest height, slow push-ins and lateral slides; 16–24 mm equivalent max width for rooms (wider distorts scale); expose for windows, bracket or HDR for interiors; drone orbit + reveal at legal altitude.
4. **Organize.** Bins by room in tour order; mark the smoothest take per move; flag shots showing clutter, reflections, or neighboring properties.
5. **Rough cut.** Walk the floor plan in logical order — viewers must never teleport between disconnected rooms.
6. **Fine cut/pacing.** Trim move starts/ends where gimbal settles; speed-ramp only long corridors, never whole rooms.
7. **B-roll.** Detail close-ups (fixtures, finishes, view from window), neighborhood: street, park, café, transit — only what is genuinely nearby.
8. **Color.** Bright, neutral, true-to-life: walls white if white, wood tones accurate, sky not neon.
9. **Audio.** Licensed instrumental bed; agent VO clear if present; natural ambience low under exterior.
10. **Captions/text.** Room labels and fact supers (beds/baths/area/price) timed to the rooms they describe; burned-in captions for social.
11. **Thumbnail/title.** Brightest hero room or exterior; title with area + beds + price hook.
12. **Export.** 16:9 listing master, 9:16 social tour (re-edited, not center-cropped blindly), portal-compliant version if needed.
13. **Upload/delivery checklist.** Facts re-verified with agent, disclosures present, drone footage legal, files named by address/listing ID.

## Pacing and cut rules

- Hero shot (best room/view/exterior) in first 3 s on social; full tour can open with exterior establishing 4–6 s.
- Room moves 3–6 s each; small rooms 2–3 s, open-plan spaces up to 8 s with a slow reveal.
- Move continuously through doorways to prove layout; hard cuts between rooms need a label or matching direction.
- Keep camera height and direction consistent; avoid whip pans and Dutch angles in listings.
- Vertical tour 30–60 s: hero room → kitchen → main bedroom → outdoor → price/CTA end card 2–3 s.
- Agent on camera: intro ≤ 10 s, outro with CTA ≤ 8 s; the property is the star.

## Color

- Accurate over pretty: paint, flooring, and cabinet colors must match reality — buyers notice on viewing.
- Balance window daylight vs warm interior bulbs; correct green/magenta casts from mixed lighting.
- Lift shadows for dark corners without flattening; protect window highlights so the view stays visible.
- No heavy teal-orange or faded "film" looks; consistency across rooms sells one coherent home.

## Audio, music and SFX

- Instrumental, licensed for commercial use; calm tempo (70–100 BPM) for luxury, brighter for first-home listings.
- VO/agent audio: lav mic, de-reverb empty rooms, duck music 12 dB under speech, −14 LUFS.
- Subtle natural sound (birds, street) under exteriors at low level adds place; remove traffic roar and neighbor noise.
- No whoosh/riser SFX on every transition; dissolves or clean cuts suit property.

## Captions and text

- Fact supers exactly as verified: price, beds, baths, area with units (sq ft / m²), tenure if relevant.
- Room labels small and consistent; feature callouts only for real features visible in shot.
- **No misleading presentation:** ultra-wide distortion that inflates rooms, stretched aspect ratios, or removing defects digitally must not misrepresent size/condition; virtually staged or CGI renders must be labeled "virtually staged" / "artist impression" on screen.
- Brokerage/agent disclosure and license number where local rules require; portal versions may forbid contact overlays — check spec.
- Burned-in captions for agent speech on social; SRT for YouTube/MLS where supported.

## Thumbnail and title

- Thumbnail: brightest, widest-feeling true shot (living room or exterior), price or bed count in ≤ 4 words, no fake sky replacement that changes the property's outlook.
- Title: "[Beds]-bed [type] in [area] — [price]" or hero feature first for social.
- Vertical cover frame: hero room with agent optional; keep text out of platform UI zones.

## Export presets

| Placement | Spec |
|---|---|
| YouTube / MLS / portal | 1920×1080, 60–120 s, H.264 CRF 17–18, AAC 256k |
| Reels/TikTok/Shorts tour | 1080×1920, 30–60 s, burned-in captions, price/CTA end card |
| Feed post | 1080×1350 (4:5), 45–90 s |
| Agent website hero loop | 1920×1080, muted, captions optional, seamless loop |
| Archive master | Source resolution (4K if shot), CRF 16 |

Details: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** Warp Stabilizer sparingly (it crops and warps edges), Lumetri white-balance matching across rooms, Essential Graphics fact supers.
- **DaVinci Resolve:** window highlight recovery, noise reduction for dim interiors, Fusion labels; stabilize in Color page.
- **CapCut:** fast vertical tours and captions for agents; check music commercial rights and export without watermark.
- All editors: correct lens distortion before judging room proportions.

## FFmpeg workflow

```bash
# Listing master
ffmpeg -i tour_edit.mov -vf scale=1920:1080 -c:v libx264 -crf 17 -preset slow \
  -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart listing_16x9.mp4
# Vertical version from a vertical-safe edit (blurred-pad if only 16:9 exists)
ffmpeg -i listing_16x9.mp4 -filter_complex \
  "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20[bg];\
   [0:v]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2" \
  -c:v libx264 -crf 18 -c:a copy listing_9x16.mp4
# Poster frame at 5 s
ffmpeg -ss 5 -i listing_16x9.mp4 -frames:v 1 -q:v 2 thumbnail.jpg
```

Helpers: `../../../shared/scripts/vertical_reframe.py`, `thumbnail_extract.py`, `loudness_normalize.py`; recipes in `../../../shared/references/ffmpeg-recipes.md`. Drone footage: confirm local aviation rules, altitude/no-fly zones, and pilot licensing before flying or publishing — the edit cannot legalize illegal footage.

## Beginner / Creator / Professional

- **Beginner:** phone gimbal walkthrough in floor-plan order, daylight, fact supers, licensed music, 60–90 s.
- **Creator:** drone exterior, agent intro/outro, room labels, 16:9 + 9:16 versions, neighborhood B-roll.
- **Professional:** staged shoot, HDR interiors, motion graphics floor plan, multi-portal deliverables, virtual-staging disclosure workflow.

## Checklist

- [ ] Price/beds/baths/area verified with agent on delivery day
- [ ] Layout reads clearly; no teleporting between rooms
- [ ] Colors and room proportions true to life; staging/CGI labeled
- [ ] Brokerage disclosure present; portal rules obeyed
- [ ] Drone footage legal and licensed; music commercially licensed
- [ ] 16:9 master + vertical tour exported, named by listing

- [ ] Portal version checked against current branding/overlay rules
- [ ] Floor-plan order verified against the actual property layout
- [ ] Virtual staging/CGI labels present on every affected shot
- [ ] Agent contact details and license number current
- [ ] Thumbnail frame is a true shot, not a sky-replaced composite
- [ ] Files named by address/listing ID with aspect and version

## Common mistakes

- Ultra-wide distortion making a box room look like a ballroom.
- Dark, yellow interiors with blown-out windows.
- Random room order; viewers can't build a mental floor plan.
- Wrong price/area supers copied from an old listing.
- Unlabeled virtual staging or CGI presented as photography.
- Trending unlicensed music on a commercial listing; contact overlays banned by the portal.

## Example prompts

- "Edit this gimbal footage into a 90 s listing tour in floor-plan order with room labels and a price end card."
- "Make a 45 s vertical Reels tour from this 16:9 master: hero room first, captions, CTA to book a viewing."
- "Check this property video for misleading shots, wrong facts, and missing disclosures before I upload it."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
