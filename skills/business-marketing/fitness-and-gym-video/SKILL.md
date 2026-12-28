---
name: fitness-and-gym-video
description: Edit workout videos, gym promos, exercise tutorials, transformation stories, and trainer content. Use for "workout video", "gym promo", "exercise form tutorial", "follow-along workout", or fitness reels. Not for fashion/beauty transformation (fashion-and-beauty), sports match highlights (sports-highlights), or medical/health explainers.
---

# Fitness and Gym Video

## Overview

Fitness video must motivate without misleading: clear exercise form viewers can copy safely, energy that matches the training, and progress stories told honestly. Forms include follow-along workouts (real-time, timer-driven), form tutorials (one movement, deeply), gym/trainer promos, and transformation content — each with different pacing and safety duties.

## When to use / not use

- **Use:** follow-along workouts, exercise form tutorials, gym/studio promos, trainer reels, class highlights, transformation/journey stories, event/competition recaps.
- **Use:** short motivational training reels for social.
- **Not for:** beauty/skincare transformation — use `fashion-and-beauty`.
- **Not for:** competitive match highlights — use the sports-highlights skill.
- **Not for:** medical advice or rehab prescription — that needs qualified professionals and different review.

## Inputs to ask for

1. Form and placement: follow-along (YouTube 16:9), form tutorial, promo reel (9:16), lengths.
2. Workout plan: exercises, sets/reps or work/rest intervals, equipment, modifications for beginners.
3. Presenter credentials if claims are made; who checked form cues and safety notes.
4. Gym/brand: logo, colors, location, membership CTA, filming permission and member privacy (faces in background).
5. Music licensing: commercial for gym promos; follow-along needs music that can stay under instruction.
6. Transformation material: dates, starting/ending context, consent to publish progress photos/weights.

## Workflow (start to finish)

1. **Goal.** Train along, learn form, join the gym, or follow a journey — one primary per video.
2. **Script/plan.** Follow-along: intro + warm-up → blocks with on-screen timer/next-exercise preview → cool-down. Form tutorial 3–8 min: demo full reps → setup → cues → common errors → variations. Promo 30 s: energy hook → training variety → community/coaching → facility → CTA.
3. **Shooting guide.** Two angles for form (front + side) at joint height, full body in frame with headroom for overhead moves; 4K 50/60p for slow-motion form checks; bright even light, uncluttered background; presenter mic'd (lav/headset) over gym noise; film modifications in same session.
4. **Organize.** Bins by exercise/block; mark best-form takes (not just best-looking); flag background members without consent.
5. **Rough cut.** Follow-along in true workout order with real interval timing; tutorials cue-by-cue.
6. **Fine cut/pacing.** Remove setup dead time in promos; never speed up reps in follow-along so timing lies.
7. **B-roll.** Equipment close-ups, coaching cues, community moments, facility details for promos.
8. **Color.** Bright, energetic, accurate skin and clothing color; consistent across gym lighting zones.
9. **Audio.** Instruction intelligible over music; timer beeps/countdowns clear; −14 LUFS.
10. **Captions/text.** Exercise names, reps/time, form cues, modifications, safety disclaimer.
11. **Thumbnail/title.** Action pose mid-movement; title states workout type, duration, equipment, level.
12. **Export.** 16:9 follow-along master, 9:16 promo/tutorial cuts, chapters per block.
13. **Upload/delivery checklist.** Form/safety review done, claims checked, consents filed, description includes disclaimer and modifications.

## Pacing and cut rules

- Promo/reel hook in 2–3 s: heaviest lift, fastest move, or transformation frame — then context.
- Follow-along: real-time work intervals; show next exercise 5 s before it starts; rest periods show timer + modification preview, not dead air.
- Form tutorial: full-speed reps first, then slow-motion (50%) with cue supers, then errors vs correct side-by-side.
- Promo shots 0.8–2 s on beat; hold peak effort/reaction 2 s.
- Jump cuts remove rest/setup in tutorials; never cut mid-rep in a way that hides form breakdown.
- End: cool-down/CTA 3–5 s with next step (subscribe, book trial, next workout link).

## Color

- Correct mixed gym lighting (fluorescent + windows) to neutral; skin natural under exertion (flushed is real, magenta cast is not).
- Slight contrast/saturation for energy; protect clothing/brand colors.
- Transformation footage: matched lighting/angle/pose between before and after; no grade that exaggerates leanness.
- Low-light gyms: noise reduction before sharpening; avoid crushing shadows on dark equipment.

## Audio, music and SFX

- Instruction first: lav/headset mic, de-noise weights/HVAC, duck music 10–14 dB under voice.
- Follow-along music: steady BPM matched to work intervals, licensed for the platform/business use.
- Timer beeps at consistent level; countdown voice or tones before each block.
- Natural gym sound (plates, breathing) low in promos for authenticity; −14 LUFS, ≤ −1 dBTP.

## Captions and text

- Exercise name + sets/reps or timer on every block; form cues ≤ 6 words, timed to the movement.
- Modifications labeled ("Beginner: knees down") and shown, not just mentioned.
- **Health-claims caution:** no guaranteed weight loss, spot-reduction, detox, or cure claims; results language must reflect typical, substantiated outcomes with timeframe; supplements/products disclosed if sponsored.
- **Form safety:** cues reviewed by a qualified trainer where possible; disclaimer that viewers should consult a professional, stop if in pain, and scale loads — on screen and in description.
- Transformation supers: real dates/timeframe, no filtered/posed-vs-relaxed trickery; consent for weights/photos.

## Thumbnail and title

- Thumbnail: mid-movement action, face effort visible, ≤ 4 words ("20 Min Full Body", "Fix Your Squat").
- Title formula: duration + type + equipment + level — "30-Minute Dumbbell Workout (Beginner Friendly)".
- Promo cover: community/energy shot, gym name + area for local discovery.

## Export presets

| Placement | Spec |
|---|---|
| YouTube follow-along/tutorial | 1920×1080, H.264 CRF 17–18, SRT, chapters per block |
| Reels/TikTok/Shorts | 1080×1920, 15–60 s, burned-in cues/captions |
| Feed promo | 1080×1350 (4:5), 30–45 s |
| Gym screen loop | 1920×1080, muted-safe supers, seamless loop |
| Archive master | Source resolution, CRF 16 |

Details: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** timer/countdown Essential Graphics templates, multicam front/side form angles, auto-captions for instruction.
- **DaVinci Resolve:** Fairlight dialogue cleanup over gym noise, Fusion timers, color matching across lighting zones.
- **CapCut:** fast promo reels and captions; verify commercial music rights for gym accounts; disable body/beauty filters.
- Build a reusable block template (exercise name, timer, next-up) so follow-along series stay consistent.

## FFmpeg workflow

```bash
# Follow-along master with chapters-ready encode
ffmpeg -i workout_edit.mov -vf scale=1920:1080 -c:v libx264 -crf 17 -preset slow \
  -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart workout_16x9.mp4
# Vertical promo cut with burned captions
ffmpeg -i promo_edit.mov -vf "scale=1080:1920,subtitles=captions.ass" \
  -c:v libx264 -crf 18 -c:a aac -b:a 256k promo_9x16.mp4
# Silence trim for tutorial talking segments (rough pass)
ffmpeg -i tutorial.mp4 -af silenceremove=start_periods=1:start_threshold=-45dB \
  -c:v copy tutorial_trim.mp4
```

Helpers: `../../../shared/scripts/silence_cut.py`, `subtitle_burn.py`, `loudness_normalize.py`, `vertical_reframe.py`; recipes in `../../../shared/references/ffmpeg-recipes.md`.

## Beginner / Creator / Professional

- **Beginner:** phone on tripod, one form tutorial or 20 s training reel, captions with cues, safety disclaimer included.
- **Creator:** follow-along series with timer templates, modifications shown, chapters, promo cutdowns per workout.
- **Professional:** multi-angle form coverage, qualified cue review, brand package, member-consent workflow, multi-placement deliverables.

## Checklist

- [ ] Form shown full-body, front + side where technique matters
- [ ] Timer/next-exercise/modifications clear in follow-along
- [ ] No guaranteed-results or spot-reduction claims; sponsorships disclosed
- [ ] Safety disclaimer on screen and in description
- [ ] Background members consented or blurred/avoided
- [ ] Instruction intelligible muted (captions) and unmuted; −14 LUFS

- [ ] Form cues reviewed by a qualified trainer where possible
- [ ] Modifications shown on screen, not only mentioned
- [ ] Timer and next-exercise preview present in every block
- [ ] Transformation timeframe and consent documented
- [ ] Supplement/product sponsorship disclosed if present
- [ ] Description includes disclaimer, equipment, and level

## Common mistakes

- Speeding up reps or cutting rests so the workout looks easier/faster than reality.
- Camera too close to see foot/knee/back position in a form tutorial.
- Before/after with different lighting, pose, pump, and filters presented as pure progress.
- Music drowning instruction; no timer in a follow-along.
- Cure/detox/spot-reduction claims and undisclosed supplement sponsorship.
- Filming gym members without consent in the background.

## Example prompts

- "Edit this footage into a 20-minute follow-along workout with timers, next-exercise previews, and beginner modifications."
- "Make a 45 s vertical form tutorial for the deadlift: full reps, slow-motion cues, common errors."
- "Cut a 30 s gym promo reel from this training footage with a trial-session CTA and burned-in captions."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
