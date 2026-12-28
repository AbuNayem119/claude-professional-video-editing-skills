---
name: client-delivery-and-freelancing
description: Run freelance video editing work professionally: briefs, quotes, contracts, revision rounds, delivery specs, file naming, payment terms, and portfolio rights. Use when the user says client video, freelance editing job, quote/price, revisions, or deliver files. Not for editing technique itself (use the video-type skill) or legal advice.
---

# Client Delivery and Freelancing

## Overview

Freelance editing succeeds on process as much as craft: a written brief, a priced scope, bounded revisions, predictable delivery, and payment terms agreed before work starts. This skill covers the business wrapper around any video type — pair it with the relevant editing skill for the craft itself. It is practical guidance, not legal advice; use proper contracts for significant work.

## When to use / not use

- **Use:** taking a client editing job, quoting, writing a brief/scope, handling revisions, delivering masters/social versions, invoicing, building a portfolio from client work.
- **Not use:** how to cut a specific video type (use that skill, e.g., wedding-video, product-ad-commercial), employment/tax/legal disputes (get professional advice).

## Inputs to ask for

1. Client, video type, purpose/platform, target length, deadline (and what happens if it slips).
2. Source material: hours of footage, formats, who provides music/fonts/logos/licenses.
3. Deliverables list: masters, social cutdowns, captions, thumbnails, project files?
4. Budget range, currency, payment method, client's approval process (who signs off).
5. References: 2–3 videos the client likes; brand guidelines if any.

## Workflow (start to finish)

1. **Goal/brief:** one-page written brief — objective, audience, platform, length, style references, must-include/exclude, deadline, approver. No brief, no start; assumptions written down beat memories.
2. **Quote:** price from scope, not vibes — estimate hours (ingest/log, rough cut, fine cut, color, audio, captions, revisions, export/admin) × rate, or fixed package with defined inclusions. State: deliverables, revision rounds included (typically 2), turnaround, rush fee (e.g., +30–50%), what costs extra (extra versions, stock/music licenses, project files). Quote validity 14–30 days.
3. **Agreement:** written confirmation (contract or signed quote) covering scope, price, payment schedule, revisions, delivery format, ownership/license, portfolio use, cancellation/kill fee. Deposit before starting: commonly 30–50% for new clients; balance on delivery, before final unwatermarked masters for new clients.
4. **Shooting guide (if advising):** give the client a shoot checklist (resolution/fps, audio, backups, naming) — cheaper than fixing footage later.
5. **Footage organization:** project folder per client/job: `01_brief_contract`, `02_footage_in`, `03_assets`, `04_project`, `05_review`, `06_delivery`, `07_invoice`; back up client footage, never edit the only copy.
6. **Rough cut:** deliver a review link (unlisted/streaming) with timecode burned in if feedback needs precision; state what to comment on (structure/content) vs later (polish).
7. **Fine cut/pacing:** apply consolidated feedback — ask for one combined list from the approver, not drip-fed messages from five people.
8. **B-roll/assets:** licensed stock/music only; keep a license log (source, license ID, scope) and pass copies to client.
9. **Color/audio/captions:** to platform spec; captions included or priced as an add-on — decide in the quote.
10. **Thumbnail/title:** include if in scope; otherwise offer as add-on.
11. **Export:** exactly to agreed specs (see Export); QC every file end-to-end before sending.
12. **Delivery:** named files (see naming below), delivery note listing files/specs/licenses, review window (e.g., 7 days for final tweaks within scope).
13. **Upload/handover checklist:** invoice issued, payment terms stated (e.g., net 7/14), archive project + masters for an agreed period (e.g., 90 days–1 year), then delete/return client footage per agreement.

## Pacing and cut rules

- Schedule pacing: rough cut at ~40% of timeline, fine cut 75%, final delivery with buffer — never promise the deadline as the first-cut date.
- Revision rounds: define a round as one consolidated feedback list; small text/typo fixes do not burn a round, restructuring after approval does.
- Feedback deadlines for the client too: "feedback within 3 business days keeps the delivery date."
- Scope creep control: new deliverable = written change + price/time impact before doing it.
- Communication rhythm: update at milestones (received footage, rough cut, fine cut, delivery), not daily noise.
- Late payment: state terms up front (due date, late fee/pause-work clause where enforceable) and invoice the day you deliver.
- Rush jobs: price the disruption, confirm in writing, and drop non-essential revision rounds explicitly.

## Color

- Deliver color to the agreed spec: Rec.709 for web/social unless HDR/broadcast specified.
- Broadcast/commercial clients may require legal levels (legalizer, −1 dBTP audio, specific loudness like −23 LUFS EBU R128 / −24 LKFS ATSC) — confirm in brief.
- Provide a graded master; project files/color stills only if in scope and priced.

## Audio, music and SFX

- Music licensing: who buys, what scope (online, paid ads, broadcast, term/territory) — wrong license = client takedown/claim. Log every track.
- Voiceover: casting, usage rights, and re-record policy priced separately.
- Loudness per platform: −14 LUFS YouTube/social, −16 LUFS podcast, broadcast as specified.
- Helper: `../../../shared/scripts/loudness_normalize.py`.

## Captions and text

- Captions/subtitles: state language(s), burned-in vs SRT, and who proofreads names/terms.
- Legal text/disclaimers supplied and approved by client in writing.
- Fonts: licensed for commercial use; package font names (not font files unless license allows) in handover note.

## Thumbnail and title

- If included: 2–3 thumbnail options, title suggestions tied to the brief's promise.
- Client-supplied brand assets used exactly; no unlicensed images in thumbnails.

## Export presets

Agree specs in the brief; typical delivery set:

| Deliverable | Spec |
|---|---|
| Master | 3840×2160 or 1920×1080, ProRes 422 (or H.264 CRF 14–16), WAV/AAC audio |
| Web/social main | 1920×1080 H.264 CRF 16–18, AAC 320k, −14 LUFS |
| Vertical/square cutdowns | 1080×1920 / 1080×1080, burned captions, CRF 18 |
| Review copy | 1080p CRF 20–22, timecode/watermark for new clients until balance paid |
| Captions | SRT/WebVTT per language |

File naming: `Client_Project_Deliverable_16x9_v03_20261228.mp4` — client, project, version, date; no spaces, no "final_FINAL2". Details: `../../../shared/references/export-presets.md`.

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)

- **Premiere Pro:** Productions/project templates per client, media manager for archiving, frame.io-style review comments where available.
- **DaVinci Resolve:** project libraries per client, render queue presets per deliverable, archive (.dra) with media.
- **CapCut:** fine for social-only client work; confirm commercial licensing of effects/music in-app before client delivery.
- Whatever the editor: template the folder structure, export presets, and delivery note — consistency reads as professionalism.

## FFmpeg workflow

```bash
# QC probe of a delivery file (spec check before sending)
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate -show_entries format=duration -of default=noprint_wrappers=1 delivery.mp4

# Review copy with burned timecode + watermark text
ffmpeg -i master.mp4 -vf "drawtext=text='REVIEW':x=24:y=24:fontsize=36:fontcolor=white:box=1:boxcolor=black@0.5,drawtext=timecode='00\:00\:00\:00':rate=25:x=w-tw-24:y=24:fontsize=32:fontcolor=white:box=1:boxcolor=black@0.5" -c:v libx264 -crf 20 -c:a aac -b:a 192k review_v01.mp4

# Social cutdowns from master
python ../../../shared/scripts/vertical_reframe.py master.mp4 Client_Project_9x16_v01.mp4
ffmpeg -i master.mp4 -vf "crop=1080:1080,scale=1080:1080" -c:v libx264 -crf 18 -c:a aac -b:a 320k Client_Project_1x1_v01.mp4

# Loudness-check delivery to platform target
python ../../../shared/scripts/loudness_normalize.py master.mp4 master_norm.mp4 --lufs -14

# Thumbnail options from approved frames
python ../../../shared/scripts/thumbnail_extract.py master.mp4 thumb_option --count 6
```

Recipes: `../../../shared/references/ffmpeg-recipes.md`.

## Beginner / Creator / Professional

- **Beginner:** written brief + fixed price + 50% deposit, 2 revision rounds, review link, named delivery files.
- **Creator:** packages (main + cutdowns + captions), license log, milestone updates, archive policy, portfolio clause.
- **Professional:** contracts with kill fee/IP terms, broadcast QC, retainer options, assistant/overflow network, rate reviews per quarter.

## Checklist

- [ ] Written brief: objective, length, platform, references, approver, deadline
- [ ] Quote states deliverables, revisions, rush fee, extras, validity
- [ ] Deposit received; payment schedule + terms agreed in writing
- [ ] Footage backed up; project folders templated
- [ ] Rough/fine cuts reviewed via consolidated feedback
- [ ] Music/stock/font licenses logged and passed to client
- [ ] Exports QC'd to spec; files named with version/date
- [ ] Delivery note + invoice sent; archive period stated
- [ ] Portfolio use agreed (permission, embargo, credit)

## Common mistakes

- Starting without deposit/brief; scope defined by chat messages.
- Unlimited revisions promised; feedback from five people, none final.
- Delivering unwatermarked masters before balance from a new client.
- Unlicensed music/stock/fonts in paid client work.
- "final_v2_REAL.mp4" naming; client cannot tell versions apart.
- Project files handed over free by default (price them; they contain your templates/licenses).
- No archive policy: client returns in 2 years expecting free re-exports.
- Posting client work to portfolio before launch/without permission.

## Example prompts

- "Use client-delivery-and-freelancing: draft a brief + quote structure for a 3-minute product video with 2 cutdowns."
- "Client keeps adding revisions beyond scope. Give me polite boundary wording and a change-order process."
- "Create my delivery checklist and file-naming scheme for wedding + social versions."

> **Growing this skill:** deep guides go in `references/`, skill-specific helpers in `scripts/`, templates/presets in `assets/` (see [docs/adding-a-skill.md](../../../docs/adding-a-skill.md)). Cross-skill helpers live in [shared/scripts/](../../../shared/scripts/README.md).
