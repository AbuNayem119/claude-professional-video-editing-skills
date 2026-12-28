---
name: corporate-and-company-profile
description: Edit corporate videos, company profiles, brand films, CEO messages, recruitment and internal comms videos. Use for "company profile video", "about us film", "corporate presentation", or office/factory tour edits. Not for single-product ads (product-ad-commercial), SaaS demos (saas-and-app-demo), or event recaps (event-video).
---

# Corporate and Company Profile Video

## Overview

A company profile must make a specific audience trust the company in 60–180 seconds: who they are, what they do, proof it works, and what to do next. It is a credibility asset for websites, pitches, recruitment, and trade shows — polished and factual, never a logo parade with stock music.

## When to use / not use

- **Use:** company profile / about-us film, brand film, CEO/founder message, recruitment video, investor or partner presentation, internal announcement.
- **Use:** office/factory capability tour for B2B buyers.
- **Not for:** one product with one offer and CTA — use `product-ad-commercial`.
- **Not for:** screen-led software demos — use `saas-and-app-demo`.
- **Not for:** conference/event highlight reels — use the event-video skill.

## Inputs to ask for

1. Audience and placement: website hero, sales deck, LinkedIn, trade-show loop (muted!), recruitment page.
2. Key messages (max 3), proof points: numbers, clients (permission to show logos?), certifications, years, locations.
3. Brand guidelines: logo files, colors, fonts, tone; existing photos/footage and their rights.
4. Speakers: who appears, titles/spelling for lower thirds, language(s), subtitle needs.
5. Locations and access: offices, factory, safety rules, filming restrictions, people who must not appear.
6. Length target (60/90/180 s), aspect ratios, deadline, approval chain (who signs off facts?).

## Workflow (start to finish)

1. **Goal.** One sentence: audience + belief to create + next step (contact, apply, book a meeting).
2. **Script/plan.** 90 s default: Hook/what we do 0–10 s → Problem/market 10–25 s → Capability 25–55 s → Proof (numbers, clients, people) 55–75 s → Vision + CTA 75–90 s. VO ≈ 130 words for 90 s; interview soundbites carry credibility better than pure VO.
3. **Shooting guide.** Interviews at eye level, rule-of-thirds, clean background with depth; gimbal walkthroughs of real work; close-ups of hands/process/product; team collaborating (real, not staged pointing at screens); exterior establishing + signage; shoot 4K 25/30p, interviews with lav + boom backup.
4. **Organize.** Bins by location/speaker/topic; transcribe interviews first and paper-edit the best soundbites before cutting picture.
5. **Rough cut.** Radio edit first: VO/interview audio tells the story alone; then lay B-roll over it.
6. **Fine cut/pacing.** Remove pauses and filler, keep natural breaths; cutaways hide interview edits.
7. **B-roll.** Every claim gets a visual: "40 engineers" → engineering floor; never generic stock when real footage exists.
8. **Color.** Clean corporate grade, accurate brand colors, matched skin across locations.
9. **Audio.** Intelligible speech over tasteful music; trade-show version must work muted with captions.
10. **Captions/text.** Lower thirds (name, title), stat supers, burned-in captions for social/loop versions, SRT for website.
11. **Thumbnail/title.** Website poster frame: people + workplace, not the logo; LinkedIn title states capability + audience.
12. **Export.** 16:9 master + 1:1/9:16 social cutdowns + muted loop version if needed.
13. **Upload/delivery checklist.** Facts/numbers verified by client, logo permissions confirmed, releases on file, project archived with fonts/licenses.

## Pacing and cut rules

- Statement of what the company does within 10 s; no 20 s drone-and-logo intro.
- Interview soundbites 5–12 s each; cut on completed thoughts, cover edits with B-roll.
- B-roll shots 2–4 s; walkthrough moves slower (4–6 s) so spaces read clearly.
- One idea per section; if a section needs two supers to explain, split or cut it.
- End card 3–4 s: logo, tagline, website/contact — trade-show loops need it readable from 3 m.
- 60 s cutdown keeps hook + capability + one proof + CTA; 30 s social cut is one message only.

## Color

- Neutral, trustworthy: accurate whites, natural skin, brand color exact in graphics and signage.
- Match mixed office lighting (window daylight vs tungsten) with white-balance correction before any look.
- Slight contrast/saturation only; avoid teal-orange "cinematic" grades that make offices look fake.
- Check stat supers and logo against brand hex values on scopes, not by eye.

## Audio, music and SFX

- Speech first: lav + boom, de-noise office hum/HVAC, EQ for intelligibility, −14 LUFS online (−16 LUFS for presentation files is fine).
- Music: corporate-licensed instrumental, ducked 10–14 dB under speech; avoid lyrics under VO.
- Room tone under interview edits prevents audible holes.
- SFX minimal: soft whoosh on section transitions at most; no cartoon sounds in B2B.

## Captions and text

- Lower thirds: name + title, consistent style, held ≥ 3 s, spelled exactly as the client supplied.
- Stat supers: one number per super, source/year if the claim is comparative ("Top 10 in X, 2025").
- Burned-in captions for LinkedIn/social and muted loops; SRT sidecar for website/YouTube.
- Client logos only with written permission; certification badges must be current.
- Multi-language versions: translate supers and captions, re-time holds for longer text.

## Thumbnail and title

- Poster/thumbnail: real people in the real workplace, company name or capability in ≤ 5 words.
- Title formula: "[Company] — [capability] for [audience]" beats "Corporate Video 2026".
- For recruitment cuts, thumbnail shows the team/role, not the building.

## Export presets

| Placement | Spec |
|---|---|
| Website / YouTube master | 1920×1080 (or 3840×2160 if shot 4K), H.264 CRF 17–18, AAC 320k, SRT sidecar |
| LinkedIn feed | 1080×1350 (4:5) or 1080×1080, burned-in captions, 60–90 s |
| Trade-show loop | 1920×1080, muted-safe captions, seamless loop point, high bitrate file on USB + backup |
| Presentation embed | 1920×1080, ≤ 200 MB if emailed/shared, captions burned |
| Social teaser | 1080×1920, 15–30 s, hook in first 3 s |

Details: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** transcription-based text editing for interviews, Essential Graphics lower-third templates, Productions for multi-version projects.
- **DaVinci Resolve:** Fairlight dialogue cleanup, color matching across locations, Fusion stat supers.
- **CapCut:** acceptable for social cutdowns and captions; keep the master in Premiere/Resolve for brand-template control.
- Keep a locked "approved facts" text layer; number changes require client re-approval.

## FFmpeg workflow

```bash
# Website master with faststart
ffmpeg -i profile_master.mov -vf scale=1920:1080 -c:v libx264 -crf 17 -preset slow \
  -pix_fmt yuv420p -c:a aac -b:a 320k -movflags +faststart company-profile_16x9.mp4
# Muted trade-show loop version with burned captions
ffmpeg -i company-profile_16x9.mp4 -vf "subtitles=captions.ass" -an \
  -c:v libx264 -crf 18 company-profile_loop_muted.mp4
# Loudness normalize the voiced version
ffmpeg -i company-profile_16x9.mp4 -af loudnorm=I=-14:TP=-1:LRA=11 \
  -c:v copy -c:a aac -b:a 320k company-profile_final.mp4
```

Helpers: `../../../shared/scripts/subtitle_burn.py`, `loudness_normalize.py`, `thumbnail_extract.py`; see `../../../shared/references/ffmpeg-recipes.md`.

## Beginner / Creator / Professional

- **Beginner:** one interview + phone B-roll of the workplace, 60–90 s, captions on, logo end card. Facts checked by the owner.
- **Creator:** multi-speaker structure, stat supers, LinkedIn 4:5 cutdown, licensed music, lower-third template.
- **Professional:** scripted multi-location shoot, paper edit from transcripts, brand-motion package, multi-language versions, approval workflow, archived project.

## Checklist

- [ ] What the company does is clear in 10 s; one audience, one CTA
- [ ] Every number/client/certification verified and permitted
- [ ] Names/titles spelled correctly; releases on file
- [ ] Speech intelligible; muted version works with captions
- [ ] Brand colors/fonts/logo exact; end card readable
- [ ] Master + social + loop versions exported and named clearly

- [ ] Approval chain signed off on facts, logos, and speaker titles
- [ ] Trade-show/loop version tested muted at viewing distance
- [ ] Subtitle files delivered alongside every voiced version
- [ ] Fonts, music license, and stock receipts archived with project
- [ ] Social cutdowns re-edited per aspect, not center-cropped
- [ ] File names include company, length, aspect, and version

## Common mistakes

- Long logo/drone intro before any information.
- Stock footage of strangers instead of the real team and workplace.
- Unverified superlatives ("industry-leading") with no proof shown.
- Client logos used without permission; expired certification badges.
- Music louder than the CEO; no captions on the muted trade-show loop.
- One 3-minute cut used for every placement, including 15 s social slots.

## Example prompts

- "Edit this footage into a 90 s company profile: what we do in 10 s, capability, proof stats, contact end card."
- "Paper-edit these three interview transcripts into a 60 s recruitment video structure with B-roll notes."
- "Make a muted, captioned 16:9 loop version and a 4:5 LinkedIn cutdown from this profile master."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
