# Skill template

Copy this skeleton to `skills/<category>/<skill-name>/SKILL.md` when adding
a skill. Keep the headings exactly — validation checks them, and a uniform
structure lets users (and Claude) find things fast in every skill.

Folder convention (room to grow without restructuring):

```
skills/<category>/<skill-name>/
  SKILL.md          # the playbook (required)
  references/       # deep guides loaded on demand (progressive disclosure)
  scripts/          # skill-specific helper scripts
  assets/           # templates, presets, example files
```

- `<category>` is one of: `foundation`, `social-media`, `youtube-longform`,
  `film-story`, `business-marketing`, `event-personal`,
  `education-professional`, `specialist-advanced`. A new category is just a
  new folder.
- Create `references/`, `scripts/`, `assets/` when you add content to them;
  reference `references/` files from SKILL.md so Claude loads the depth only
  when needed.
- Cross-skill material goes in `shared/references/` and `shared/scripts/`,
  not copied into every skill.

---

```markdown
---
name: <skill-name>
description: <What it does + trigger phrases a user might say. 250–450 chars. Not for <nearby thing> (use <sibling-skill>).>
---

# <Skill Title>

## Overview
<What this video type is, what "good" looks like, the core craft idea.>

## When to use / not use
- **Use:** ...
- **Not:** ... (name the sibling skill instead)

## Inputs to ask for
<Footage, goal, platform, length, brand, music rights, deadline...>

## Workflow (start to finish)
1. **Goal** — ...
2. **Script / plan** — ...
3. **Shooting guide** — ...
4. **Footage organization** — ...
5. **Rough cut** — ...
6. **Fine cut / pacing** — ...
7. **B-roll** — ...
8. **Color** — ...
9. **Audio / music / SFX** — ...
10. **Captions / text** — ...
11. **Thumbnail / title** — ...
12. **Export** — ...
13. **Upload / delivery checklist** — ...

## Pacing and cut rules
<Type-specific timing, cut points, retention rules with numbers.>

## Color
<Look, correction order, skin tones, HDR/log notes.>

## Audio, music and SFX
<Loudness target, music choice/licensing, SFX restraint.>

## Captions and text
<Style, size, safe zones, language notes.>

## Thumbnail and title
<Or cover/first-frame guidance where thumbnails don't apply.>

## Export presets
<Resolution, fps, codec, bitrate per platform.>

## Editor notes (Premiere Pro / DaVinci Resolve / CapCut)
<The 2–4 features that matter most in each editor for this type.>

## FFmpeg workflow
<Real commands. Reference shared helpers in ../../../shared/scripts/ and
deep guides in references/ where they exist.>

## Beginner / Creator / Professional
- **Beginner:** ...
- **Creator:** ...
- **Professional:** ...

## Checklist
- [ ] ...

## Common mistakes
- ...

## Example prompts
- "..."
```

Quality bar: specific numbers over vague advice, safety/ethics where the
type needs it (consent, copyright, claims, child safety, drone rules...),
and no promises of views, virality, or income.
