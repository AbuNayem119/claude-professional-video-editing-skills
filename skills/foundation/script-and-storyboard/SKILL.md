---
name: script-and-storyboard
description: Plan videos before shooting — hooks, beat sheets, two-column scripts, shot lists, and storyboards that make editing fast. Use when the user asks "write a script for my video", "plan my shoot", "make a shot list/storyboard", or "structure my tutorial/ad". Not for fixing retention in a finished edit (use hook-and-retention) or editing basics (use video-editing-basics).
---

# Script and Storyboard

## Overview

The cheapest edit is the one planned before recording. A script fixes structure, length, and wording; a storyboard/shot list fixes coverage so the editor never discovers a missing angle in post. Plan on paper for an hour, save a day in the timeline. This skill covers spoken scripts, beat sheets for unscripted video, two-column AV scripts, and shot planning for solo creators and small crews.

## When to use / not use

- **Use:** any video not yet shot; tutorials, ads, explainers, reviews, vlogs with a plan, client work needing approval before production.
- **Use:** turning a topic or rough notes into a shootable structure with timings.
- **Not:** rescuing retention of an already-edited video (hook-and-retention), or pure editing technique (video-editing-basics).
- **Not:** full screenplay formatting for narrative film — use a beat sheet here and a screenwriting tool there.

## Inputs to ask for

1. Topic, audience, platform, target length (length drives everything: ~130–150 spoken words per minute).
2. Goal: teach, sell, entertain, document? One primary goal per video.
3. On-camera presenter, voiceover, or text-on-screen? Teleprompter available?
4. Locations, props, people, and gear available; shooting time budget.
5. Must-say points, sponsor/client requirements, words or claims to avoid.
6. Reference videos whose structure they want to match.

## Workflow (start to finish)

1. **Goal + promise.** Write the title first. The script exists to deliver the title's promise; if the title is vague, the script will wander.
2. **Research/outline.** List everything the viewer must know/feel, then cut to what fits the length. Order by viewer curiosity, not by your notebook order.
3. **Beat sheet.** Hook (0–15 s) → setup/problem → beats with mini-payoffs → climax/best point → resolution → one CTA. Each beat gets a time budget.
4. **Script draft.** Write for the ear: short sentences, contractions, one idea per sentence. Read aloud and time it; cut 10–20% on the second pass.
5. **Two-column AV script.** Left: visuals/B-roll/graphics. Right: spoken words. Any line with no visual idea is a retention risk — find B-roll, a demo, a graphic, or cut the line.
6. **Storyboard / shot list.** For each beat: shot size (wide/medium/close-up), angle, movement, and audio. Solo creators: at minimum plan A-roll (talking) + B-roll inserts for every claim.
7. **Shooting guide.** Order shots by location/setup, not script order. Note lighting, wardrobe continuity, props per setup. Shoot inserts and cutaways (hands, screens, reactions) — editors starve without them.
8. **Shoot with handles.** Start recording 2 s before speaking, hold 2 s after; slate or clap for sync; record room tone.
9. **Footage organization.** Log takes against script beats (`beat03_take2`) so assembly is mechanical.
10. **Rough cut = script assembly.** Lay best takes in script order; the structure should already work.
11. **Fine cut/pacing.** Trim to time budget per beat; if a beat runs long, cut words, not breaths.
12. **B-roll, color, audio, captions/text.** Execute the AV column; captions from the script (fastest accurate SRT source).
13. **Thumbnail/title.** Confirm the delivered video still matches the title written in step 1; adjust one or the other.
14. **Export + upload/delivery checklist.** Chapters from beat sheet, description from outline, pinned comment from the CTA.

## Pacing and cut rules

- Word budget: 60 s ≈ 130–150 words; 8 min ≈ 1,050–1,200 words. Overwriting is the #1 cause of bloated edits.
- Hook in the first sentence: result, question, or tension — never "hey guys, welcome back" before the promise.
- Open a loop every 60–90 s in long-form ("but there's a catch — first…") and close loops visibly.
- One idea per beat; if a beat needs "and also", split it or cut it.
- Pattern interrupt planned, not improvised: angle change, demo, graphic, or location change every 20–40 s.
- Write transitions between beats as spoken bridges; silent topic jumps feel like missing footage.
- End on the payoff, then a ≤15 s outro. Script the outro; improvised outros ramble.

- Transitions written as spoken bridges save the editor from inventing connective tissue.
- Keep a parking-lot list: good lines that don't fit this video become the next video's outline.

- Time each beat in the margin; a script without timings is a wish, not a plan.
- Mark lines that must be verbatim (claims, sponsor copy, legal) vs lines the presenter can paraphrase.
- Rehearse the hook and payoff aloud most; the middle can be looser on camera.

## Color

- Plan color at script stage: wardrobe vs background contrast, location palette, day vs night continuity.
- Note white-balance-critical scenes (product colors, makeup, food) so they are shot with a gray card or fixed WB.
- If a LUT/look is planned, test it on a still before the shoot day, not after.
- Storyboard frames in the intended palette catch clashing locations early.

## Audio, music and SFX

- Script music cues in the AV column: where energy rises, where it drops for the key line.
- Mark lines needing clean audio (no music bed) — the hook and the CTA.
- Plan SFX moments (whoosh on graphic, ding on result) sparingly; write them in, don't sprinkle later.
- Note noisy locations in the shot list and plan voiceover coverage for them.
- Final mix target −14 LUFS online; dialogue recorded close beats any plugin.

## Captions and text

- The approved script is your caption source: export SRT timed to the edit, proofread names/numbers.
- Plan on-screen text in the AV column: keywords, lists, prices, chapter titles — max ~7 words per graphic.
- Decide caption style now (burned-in word-by-word for short-form, sidecar SRT for long-form) so framing leaves safe-zone space.

## Thumbnail and title

- Write 5–10 title options during scripting; the script must deliver the strongest honest one.
- Note the thumbnail moment in the storyboard (expression + object + 3–5 words) and shoot that still deliberately.
- If no honest thumbnail/title pair emerges, the concept is weak — fix the concept, not the packaging.

## Export presets

- Script deliverables: PDF/Doc of final script + shot list for client approval before shooting.
- Video exports follow platform: 1920×1080 H.264 12–16 Mbps for YouTube; 1080×1920 for vertical; captions as SRT sidecar.
- Archive script + project together; future reshoots and sequels start from the script. See [export presets](../../../shared/references/export-presets.md).

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** import script as markers or use Text-Based Editing (transcript → delete words to cut) — script-first workflow's best friend.
- **DaVinci Resolve:** markers with beat names on the timeline; Fairlight ADR tools if lines need re-recording to script.
- **CapCut:** paste script into teleprompter feature (mobile) and auto-captions; storyboard as a notes doc beside the timeline.
- Any editor: color-code timeline clips by beat to see structure at a glance.

## FFmpeg workflow

Generate a timed caption file from a script, and check spoken length before shooting:

```bash
# Estimate duration from word count (150 wpm): words/2.5 = seconds
wc -w "script.txt"

# Burn script-based subtitles into a review copy
ffmpeg -i "rough.mp4" -vf "subtitles='captions.srt':force_style='FontSize=22,PrimaryColour=&HFFFFFF,Outline=2'" -c:a copy "review_subtitled.mp4"

# Extract audio to check pacing against the script read
ffmpeg -i "take1.mp4" -vn -c:a libmp3lame -b:a 192k "take1_audio.mp3"

# Make a contact sheet from storyboard stills for approval
ffmpeg -i "frame_%02d.png" -filter_complex "tile=4x3:margin=8:padding=8" -frames:v 1 "storyboard_sheet.png"
```

Or use the helper: [subtitle_burn.py](../../../shared/scripts/subtitle_burn.py). More in [ffmpeg recipes](../../../shared/references/ffmpeg-recipes.md).

## Beginner / Creator / Professional

- **Beginner:** beat sheet on one page, bullet script, phone teleprompter, shoot A-roll + simple B-roll list.
- **Creator:** full two-column AV script, title-first workflow, reusable beat templates per series, shot list grouped by setup.
- **Professional:** client-approved script + storyboard, call sheet, continuity notes, legal/claims review, version-controlled drafts (v1, v2, shooting script).

## Checklist

- [ ] Title/promise written before the script
- [ ] Word count fits target length at ~140 wpm
- [ ] Every spoken line has a visual in the AV column
- [ ] Hook in first sentence; loops opened and closed
- [ ] Shot list covers wide/medium/close-up + inserts per beat
- [ ] Music/SFX/caption cues noted; noisy locations planned around
- [ ] Thumbnail moment planned and shot deliberately
- [ ] Script read aloud and timed before shoot day

## Common mistakes

- Writing an essay, not speech: long sentences nobody can say or follow.
- No visual plan — 8 minutes of talking head with "add B-roll later" hope.
- Script 2× too long, then butchering pace in the edit to fit.
- Storyboarding every second for a vlog (over-planning kills spontaneity) or nothing for an ad (chaos).
- Forgetting inserts/cutaways; the editor has no way to hide cuts.

## Example prompts

- "Write a 6-minute script for a beginner tutorial on sourdough, with B-roll notes."
- "Turn these bullet points into a two-column AV script for a 60-second ad."
- "Make a shot list for a solo product review I shoot in my room."
- "My script is 2,000 words but the video must be 8 minutes — cut it with me."
- "Storyboard a 30-second vertical video for a coffee shop promo."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
