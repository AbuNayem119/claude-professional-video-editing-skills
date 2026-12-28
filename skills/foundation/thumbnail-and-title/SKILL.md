---
name: thumbnail-and-title
description: Package videos for clicks — titles, thumbnails, CTR testing, and honest curiosity gaps. Use when the user asks "write a title for my video", "design/review my thumbnail", "why is my CTR low", "title ideas", or "thumbnail text". Not for keeping viewers after the click (use hook-and-retention) or in-video titles (use motion-graphics-and-titles).
---

# Thumbnail and Title

## Overview

Packaging is the promise; the video is the delivery. Title + thumbnail together earn the click, and they must promise the same thing the hook confirms in the first seconds. Great packaging is specific, visual, and honest: a clear subject, an emotion or result, and a curiosity gap the video actually closes. This skill covers ideation, design rules, testing, and diagnosing low CTR without clickbait.

## When to use / not use

- **Use:** title brainstorming, thumbnail design/review, low CTR diagnosis, A/B test planning, packaging a series consistently.
- **Use:** deciding the concept before shooting (packaging-first workflow).
- **Not:** retention after the click (hook-and-retention), animated in-video titles (motion-graphics-and-titles).
- **Not:** misleading packaging — fake results, stolen faces, or claims the video can't support. Short-term clicks, long-term trust and policy damage.

## Inputs to ask for

1. Video topic, payoff/result, target audience, platform (YouTube browse/search, Shorts feed, client).
2. Current title/thumbnail and CTR/impressions if published (CTR without impressions context misleads).
3. Channel niche and competitor packaging that works there.
4. Assets: face photos/expressions, product shots, brand colors/fonts.
5. Constraints: no face, client brand rules, claims that must/mustn't appear.

## Workflow (start to finish)

1. **Goal + audience.** Browse traffic needs curiosity/emotion; search traffic needs keywords + clarity. Know which you're packaging for.
2. **Concept/title first.** Write 10–20 titles before shooting when possible. Formulas: "I Tried X for 30 Days", "Why X Fails (And the Fix)", "X vs Y: Honest Results", "7 Mistakes Killing Your X", "How I Did X (Without Y)". Specific numbers and stakes beat adjectives.
3. **Shooting guide.** Shoot thumbnail stills deliberately: exaggerated-but-honest expression, subject large, clean background, good light. Capture 5–10 options; frame grabs are backup, posed stills win.
4. **Footage organization.** Keep a packaging folder: raw stills, cutouts (transparent PNG), fonts, templates, past winners.
5. **Rough/fine cut alignment.** The edit must deliver the title's promise early; if the cut changed the story, repackage — don't ship a mismatched promise.
6. **Thumbnail design.** One subject, one idea. Subject fills 40–70% of frame; 3–5 words max; complementary colors; bright exposure; readable at 120 px wide (phone feed size).
7. **Title refinement.** ≤60 characters ideally (mobile truncates ~50); front-load keywords/curiosity; title and thumbnail complement — thumbnail shows, title explains; never repeat identical words in both.
8. **B-roll/color/audio.** No direct role, except: thumbnail still graded brighter/more saturated than video; hook audio confirms promise (hook-and-retention).
9. **Captions/text.** Thumbnail text is not captions: huge, bold, high contrast, stroke/shadow; test grayscale readability.
10. **Variants for testing.** Make 2–3 genuinely different concepts (different emotion/angle, not just color swaps) for A/B tools.
11. **Export.** 1280×720 (YouTube), JPG/PNG under 2 MB; Shorts: choose/design vertical frame where supported, first frame matters.
12. **Upload checklist.** Title, thumbnail, description first lines, chapters, pinned comment all tell the same story.
13. **Measure + iterate.** Judge CTR with impressions and traffic source; browse CTR 4–10% is a common healthy range (niche-dependent); change one variable, give tests enough impressions/time.

## Pacing and cut rules

- Packaging is read in ~1 s in feed: if the idea needs explanation, simplify the image, not the viewer's job.
- One focal point; secondary elements support or get deleted.
- Faces: eyes toward camera or toward the subject/text; expression must match title emotion.
- Before/after and vs layouts: clear split, labels minimal, difference obvious at small size.
- Arrows/circles only when they point at something genuinely hard to see; overuse reads as spam.

## Color

- Complementary contrast pops: orange subject/teal background, yellow text/dark background.
- Brighten +0.2–0.4 stops and saturate slightly vs the video grade; feeds are bright and competitive.
- Avoid dark, muddy, low-contrast thumbnails; they disappear next to competitors.
- Consistent brand color/font builds recognition, but don't let branding shrink the subject.
- Skin warm and healthy; over-graded orange skin looks fake at thumbnail size.

## Audio, music and SFX

- No audio in a thumbnail — but the title's tone must match the video's sound/energy, or viewers feel tricked and leave.
- If a spoken hook line is the strongest promise, test it as title/thumbnail text.
- Shorts/Reels: first frame + first sound together are the packaging; design both.

## Captions and text

- Thumbnail text: 3–5 words, bold sans (Montserrat ExtraBold, Inter Bold, Arial Black class), size filling available space, stroke 6–10 px at 1280×720 or drop shadow.
- ALL CAPS works for 2–4 words; sentence case for longer phrases; never thin fonts.
- Keep text away from bottom-right (duration badge) and edges (crop variance).
- Numbers in text outperform spelled-out numbers ("7" > "seven").

## Thumbnail and title

- **Curiosity gap:** show the result, hide the method; ask the question, withhold the answer — but the video must answer it.
- **Specificity:** "$100 vs $10,000 Hotel" beats "Cheap vs Expensive Hotel"; "30 Days" beats "a while".
- **Stakes:** what is gained/lost, by when, for whom. Vague = skippable.
- **Search titles:** keyword first, benefit second ("Sourdough Starter: Beginner Guide That Actually Works").
- **Series packaging:** consistent layout/color with one changing element; viewers recognize the series, notice the new episode.
- **CTR diagnosis:** low CTR + high impressions = packaging problem; high CTR + low retention = promise/delivery mismatch; low impressions = topic/audience problem, not thumbnail.

## Export presets

| Platform | Size | Notes |
|---|---|---|
| YouTube | 1280×720, JPG/PNG <2 MB | 16:9, avoid bottom-right badge zone |
| Shorts | 1080×1920 frame | First frame / chosen frame; text in safe zones |
| TikTok/Reels cover | 1080×1920 | Keep subject/text center-safe for profile grid crop (1:1 center) |
| Podcast/video platforms | 3000×3000 or per spec | Square-safe design |

Export a small preview (320×180) and judge readability there, not full-screen. See [export presets](../../../shared/references/export-presets.md).

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro / Resolve:** export frame stills from graded timeline (PNG), then design in Photoshop/Figma/Canva/Photopea; keep layered source files.
- **CapCut:** cover editor for TikTok/Reels; use bold text templates sparingly, customize colors/fonts.
- **Design tools:** background removal for subject cutouts, stroke/shadow text styles saved as presets, template per series.
- Keep a swipe file of competitor thumbnails that earned your click — analyze, don't copy.

## FFmpeg workflow

Extract candidate frames and build contact sheets to choose/design thumbnails:

```bash
# Extract frames at specific timestamps as thumbnail candidates
ffmpeg -ss 00:02:15 -i "video.mp4" -frames:v 1 -q:v 2 "thumb_candidate1.jpg"

# Extract one frame every 20 s for a contact sheet
ffmpeg -i "video.mp4" -vf "fps=1/20,scale=426:240,tile=4x4:margin=6:padding=6" -frames:v 1 "contact_sheet.jpg"

# Brighten/saturate a still for feed pop and resize to 1280x720
ffmpeg -i "still.png" -vf "scale=1280:720,eq=brightness=0.04:saturation=1.2:contrast=1.05" -q:v 3 "thumbnail.jpg"

# Add bold thumbnail text with stroke effect (shadow layer + text layer)
ffmpeg -i "thumbnail.jpg" -vf "drawtext=fontfile='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf':text='30 DAYS':fontcolor=white:fontsize=150:borderw=8:bordercolor=black:x=60:y=60" -q:v 3 "thumbnail_text.jpg"

# Small-size readability check
ffmpeg -i "thumbnail_text.jpg" -vf "scale=320:180" "thumbnail_small.jpg"
```

Helper: [thumbnail_extract.py](../../../shared/scripts/thumbnail_extract.py) pulls sharp candidate frames automatically. Recipes: [ffmpeg recipes](../../../shared/references/ffmpeg-recipes.md).

## Beginner / Creator / Professional

- **Beginner:** posed still or best frame, 3 big words, brighten, title with number/stakes, check at phone size.
- **Creator:** packaging-first concepts, 2–3 variants per video, A/B testing, swipe file, series templates.
- **Professional:** CTR analysis by traffic source, packaging briefs for designers, thumbnail QA checklist, honest-claims review.

## Checklist

- [ ] Title ≤~60 chars, specific, honest, front-loaded
- [ ] Thumbnail: one subject, 3–5 words, readable at 320×180
- [ ] Title and thumbnail complement, don't duplicate
- [ ] Promise matches hook + actual payoff
- [ ] Bottom-right badge zone clear; subject large and bright
- [ ] 2–3 variants ready for A/B test where available
- [ ] CTR judged with impressions + traffic source, not alone

## Common mistakes

- Repeating the full title as thumbnail text in tiny font.
- Dark, busy, multi-subject images that vanish in feed.
- Clickbait the video doesn't deliver; retention and trust crash.
- Judging CTR after 200 impressions or across mixed traffic sources.
- Changing title + thumbnail + topic simultaneously, learning nothing.
- Using a random frame grab with eyes closed/mouth mid-word.

## Example prompts

- "Write 15 title options for a video about learning piano as an adult in 90 days."
- "Review my thumbnail: is it readable at phone size? What would you change first?"
- "CTR is 2.1% with 50k browse impressions — diagnose title vs thumbnail."
- "Design a thumbnail concept: subject, expression, text, colors for my budget travel video."
- "Make 3 A/B thumbnail variants with genuinely different angles."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
