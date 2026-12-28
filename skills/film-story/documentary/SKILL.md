---
name: documentary
description: Plan, shoot, and edit a documentary, mini-doc, or interview-driven film start to finish. Use for "documentary", "mini-doc", structuring interview footage, B-roll over soundbites, archival material, or oral history. Ethics, consent, and fact-checking are built in. Not for vlogs (youtube-vlog) or scripted fiction (cinematic-short-film).
---

# Documentary

## Overview

Documentary editing is writing with real people's words. The job: find the
true story inside hours of footage, structure it honestly, and never make
subjects say what they did not say. Transcripts and a paper edit come before
any timeline. A documentary earns trust through accuracy, consent, and
fairness — and loses it permanently with one manufactured quote or one
mislabeled archival clip.

## When to use / not use

- **Use:** documentaries, mini-docs (3–25 min), profile pieces, oral
  histories, journalistic explainers built on interviews and observation.
- **Not use:** personal vlogs (youtube-vlog), scripted stories
  (cinematic-short-film), ads (product-ad-commercial), news packages on a
  same-day deadline (news-and-journalism), pure voiceover essays with no
  subjects (story-narration or science-and-history-explainer).

## Inputs to ask for

1. The film's question in one sentence; target length; outlet (YouTube,
   festival, broadcast, client/internal) — specs and ethics review differ.
2. Interview files + transcripts (or permission to generate them); B-roll and
   archival inventory; what still needs shooting.
3. Consent/release status for every subject; sensitive topics; anyone who
   needs anonymity or extra protection.
4. Rights status: archival, stock, photos, music — cleared for what use,
   where, and for how long?
5. Narration or interview-only (vérité)? Language and subtitle needs.
6. Fact-check sources: documents, data, experts who can verify claims.

## Workflow (start to finish)

1. **Goal.** One question the film answers or honestly explores. "A portrait
   of X" is a topic, not a question; push until there is tension.
2. **Research and plan.** Pre-interviews (off camera) to find the story and
   the best talkers; outline acts; list must-get scenes, not just interviews.
3. **Shooting guide.** Interviews: eye-line near lens, quiet room, lav +
   boom if possible, ask subjects to answer in full sentences ("I left in
   2019 because…"). Shoot observational scenes before/after interviews, plus
   details, geography, and 30 s room tone. Get signed releases on the day.
4. **Footage organization.** Back up twice before formatting cards. Folders
   by subject/date; log archival with source, date, and license in a sheet.
5. **Transcribe everything.** Searchable, timecoded transcripts are the real
   editing tool. Correct names/terms in transcripts before selecting bites.
6. **Selects / stringout.** Pull usable soundbites and scenes; tag by theme
   (problem, stakes, turn, resolution), not by interview order.
7. **Paper edit.** Arrange bites into acts: hook (a person + a problem) →
   context → escalation/complication → turning point → resolution/reflection.
   Read it aloud; if it fails on paper it fails on screen.
8. **Radio cut.** Assemble audio only; fix story and pacing before picture.
9. **Rough cut (picture).** Lay interviews, cover edits with B-roll that
   *shows* what is described, use reactions honestly (from that moment, or
   clearly generic listening — never faked emotion).
10. **Fine cut / pacing.** Compress pauses, tighten scenes, chapter turns
    every 8–12 minutes in long films. Screen for someone outside the project.
11. **B-roll, archival, graphics.** Date/label archival; maps, documents, and
    photos carry source credits on screen or in credits.
12. **Color.** Match mixed sources into one believable world (see Color).
13. **Audio.** Dialogue consistency, ambience, restrained score.
14. **Captions/text.** Subtitles, lower thirds, source citations.
15. **Thumbnail/title, export, delivery.** Per outlet spec; archive project +
    transcripts + releases + licenses together — future you will need them.

## Pacing and cut rules

- Open on a person and a problem, not a history lecture; context after caring.
- One idea per scene; end scenes on a question or turn, not a summary.
- Let answers finish. Cutting mid-thought to manufacture a claim is unethical
  and usually audible (breath, room tone, and pitch give it away).
- Compressing pauses and removing repetition is normal; reordering words to
  change meaning is never acceptable (see ethics in Checklist).
- Average shots 5–15 s in scenes/interviews; montages compress time, then
  slow down and hold for the key moment.
- B-roll must add information or emotion. Generic stock over specific words
  ("the factory closed" over any factory) weakens trust.
- Structure long films in acts/chapters with a clear turn every 8–12 min;
  the ending answers the opening question or shows why it cannot be answered.

## Color

- Correct and match first; a restrained, natural grade suits most documentary.
- Mixed sources (cinema camera, phone, archival, screen recordings): normalize
  exposure/white balance so cuts do not jar; embrace texture differences
  rather than forcing archival to look new.
- Avoid heavy stylization that editorializes real events unless the film's
  declared style demands it; never grade to make a subject look sinister.
- Skin tones believable on every source; check on a phone at 50% brightness.
  Basics: `../../../shared/references/audio-and-color-basics.md`.

## Audio, music and SFX

- Dialogue: consistent level across interviews from different rooms/mics;
  gentle noise reduction; room-tone fills under every edit.
- Natural sound (location ambience, archival audio) often beats music for
  credibility. Score licensed/composed, sparse, typically 18–28 dB under
  dialogue; avoid swelling strings manufacturing emotion over weak material.
- Never add sound effects that imply events did not happen as shown
  (added sirens, crowd noise, impacts) without disclosure.
- Loudness per outlet: −14 LUFS online, −23 LUFS broadcast (EBU R128),
  festival/cinema per spec; true peak ≤ −1 dBTP online.

## Captions and text

- Full subtitles (SRT) for accessibility and international audiences; speaker
  labels when voices overlap or speakers are off-screen.
- Lower thirds: name + role on first appearance, spelled as the subject
  spells it; location/date stamps at scene changes and on archival footage.
- Statistics and document excerpts on screen must cite their source; a number
  without a source is an opinion wearing a costume.

## Thumbnail and title

- One real face mid-emotion or one telling scene; max 3–4 words; no fake
  shock expression the film does not contain — documentary thumbnails that
  lie destroy the trust the film needs.
- Title states subject + tension ("The Last Lighthouse Keeper"), not vague
  clickbait. For festivals, a clean poster still without text.

## Export presets

| Deliverable | Spec |
|---|---|
| YouTube/Vimeo | 1920×1080 or 4K, H.264 CRF 16–18, AAC 320k, −14 LUFS, SRT sidecar |
| Festival | ProRes 422 HQ master; DCP if required; per festival spec |
| Broadcast | Per channel spec (often ProRes/XDCAM, −23 LUFS, specified caption format) |
| Social cutdown | 1080×1920, burned-in captions, one self-contained story beat |

Details: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** text-based editing from transcripts is ideal for interview
  assembly; use markers/sequences per theme for stringouts.
- **DaVinci Resolve:** built-in transcription, Fairlight dialogue tools,
  strong color matching across mixed sources; bins by subject and theme.
- **CapCut:** social cutdowns only, not the main film; keep the master
  project in Premiere/Resolve with transcripts attached.
- Keep a fact-check log and rights sheet beside the project, updated at
  every cut — not reconstructed at delivery.

## FFmpeg workflow

Proxies, contact sheets, loudness, subtitle handling, cutdowns.

```bash
ffprobe -hide_banner -i interview01.mp4
# Editing proxies for heavy footage (keep originals untouched)
ffmpeg -i interview01.mp4 -vf scale=1280:720 -c:v libx264 -crf 23 -preset fast \
  -c:a aac -b:a 128k proxy/interview01.mp4
# Contact sheet to survey a day of B-roll at a glance
ffmpeg -i broll.mp4 -vf "fps=1/15,scale=320:-1,tile=5x4" -frames:v 1 contact.jpg
# Normalize a finished cut to online loudness
python ../../../shared/scripts/loudness_normalize.py film.mp4 film-14lufs.mp4 --target -14
# Burn subtitles into a vertical social cutdown; keep SRT sidecar for the master
python ../../../shared/scripts/vertical_reframe.py film.mp4 cutdown-9x16.mp4
python ../../../shared/scripts/subtitle_burn.py cutdown-9x16.mp4 cutdown-subs.srt cutdown-final.mp4
ffmpeg -i film-14lufs.mp4 -i film.srt -c copy -c:s mov_text \
  -metadata:s:s:0 language=eng film-with-subs.mp4
```

More recipes: `../../../shared/references/ffmpeg-recipes.md`.

## Beginner / Creator / Professional

- **Beginner:** one subject, one location, 5–10 min; phone + cheap lav;
  written consent even from friends; library music with a real license.
- **Creator:** pre-interviews, multi-day observational shooting, transcript-
  driven paper edit, archival licensing budget, test screenings, cutdowns.
- **Professional:** legal review (defamation, privacy), errors-and-omissions
  insurance where required, broadcast/festival deliverables, archive research
  with chain-of-title, accessibility deliverables (captions, audio description).

## Checklist

- [ ] Story works as a radio cut; paper edit matches final structure
- [ ] No soundbite changes meaning; no staged scene presented as real
- [ ] Consent/releases signed for every identifiable subject; vulnerable
      subjects protected (anonymity honored if promised)
- [ ] Fact-check log complete: names, dates, claims, statistics verified
- [ ] Opposing views represented fairly where the film claims balance;
      opinion labeled vs fact
- [ ] Archival/stock/music licenses documented for this exact use and term
- [ ] Dialogue consistent and clear; score restrained and licensed
- [ ] Lower thirds, archival labels, subtitles proofread
- [ ] Master + project + transcripts + releases + licenses archived together

## Common mistakes

- Starting with background/history instead of a person and a problem.
- Talking heads wall-to-wall with decorative, generic B-roll.
- Franken-bites that distort what someone said; reactions borrowed from
  other moments to fake emotion.
- Staging or reenacting a scene and cutting it as if it were observed reality
  without disclosure.
- Unlicensed archival/music discovered at delivery; releases chased after
  the subject has moved or changed their mind.
- No transcripts — editing blind through hours of footage.

## Example prompts

- "Use documentary: here are three interview transcripts — build a paper edit for a 12-minute mini-doc."
- "Assemble a radio cut from these selects, then list B-roll coverage needed per section."
- "Fact-check pass: list every name, date, and claim in this cut with timecodes and what source would verify each."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
