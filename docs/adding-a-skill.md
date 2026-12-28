# Adding a new skill

This repo is built to grow: all 62 v1 skills ship first, then skills are
enriched one by one, and new skills/categories can be added at any time
without restructuring.

## Folder layout

```
skills/
  foundation/               # A
  social-media/             # B
  youtube-longform/         # C
  film-story/               # D
  business-marketing/       # E
  event-personal/           # F
  education-professional/   # G
  specialist-advanced/      # H
    <skill-name>/
      SKILL.md              # required playbook
      references/           # deep guides (loaded on demand)
      scripts/              # skill-specific helpers
      assets/               # templates, presets, examples
shared/
  references/               # cross-skill guides
  scripts/                  # cross-skill ffmpeg helpers
docs/                       # catalog, template, this guide
```

Adding a skill = one new folder inside a category. Adding a category = one
new folder under `skills/`. Enriching a skill later = drop files into its
`references/`, `scripts/`, or `assets/` and link them from its SKILL.md —
no moves, no renames.

## Steps

1. **Pick category + name.** Kebab-case, descriptive, e.g.
   `skills/business-marketing/podcast-ad-editing/`. Check
   [skill-catalog.md](skill-catalog.md) that it doesn't duplicate an
   existing skill; if it overlaps, sharpen the "Not for" routing in both.
2. **Write SKILL.md** from [skill-template.md](skill-template.md). Keep the
   exact H2 headings. Frontmatter `name` must equal the folder name;
   `description` 250–450 chars with trigger phrases and "Not for ..."
   routing to siblings.
3. **Add depth where it earns its place.** Long checklists, platform spec
   tables, or shot lists go in `references/` and are linked from SKILL.md
   (progressive disclosure: Claude loads them only when relevant).
   Repeatable edits become a script in `scripts/` (wrap ffmpeg, `--help`,
   never modify the input file). Templates/presets go in `assets/`.
   Cross-skill material goes in `shared/` instead of being copied.
4. **Register it in three places:**
   - `docs/skill-catalog.md` — add to its group list.
   - `README.md` — add a row to the catalog table for its group.
   - `.claude-plugin/marketplace.json` — add a plugin entry
     (`name`, `source: ./skills/<category>/<skill-name>`, `description`,
     `version`, `license: MIT`).
5. **Validate** before committing:
   - frontmatter parses; `name` = folder name;
   - all template H2 sections present;
   - every relative link in the new/changed files resolves;
   - `marketplace.json` is valid JSON and every `source` path exists;
   - any new script runs on a small synthetic test file.
6. **Safety check:** no secrets, tokens, account numbers, or personal data;
   no copyrighted text/lyrics; music/footage licensing guidance included
   where relevant; no promises of views or income.

## Enriching an existing skill (the one-by-one roadmap)

v1 ships complete coverage first. After that, skills are deepened one at a
time: real-video testing, `references/` deep guides, skill-specific
`scripts/`, `assets/` presets, and sharper examples. When you enrich a
skill, bump its `version` in `marketplace.json` and note the change in the
commit message. Feedback and requests are welcome via GitHub Issues.
