# Contributing

Thanks for helping improve these video-editing skills.

## Ground rules

- **Original content only.** Do not copy text, presets, LUTs, music, fonts, or templates from other creators or commercial packs. Write guidance in your own words.
- **No personal data or secrets.** Never commit footage, client media, API keys, tokens, `.env` files, or account details.
- **No outcome promises.** Do not claim a technique guarantees views, virality, sales, or income.
- **Accessibility and rights.** Keep caption guidance in every skill, and remind users to license music/fonts/stock.

## Adding or improving a skill

v1 ships all 62 skills for complete coverage; after that, skills are enriched **one by one** (deep `references/` guides, skill-specific `scripts/`, `assets/` presets, real-video testing). Each skill folder has room to grow — `SKILL.md` plus `references/`, `scripts/`, and `assets/` subfolders created as content is added — so enrichment never needs restructuring.

1. Create `skills/<category>/<skill-name>/SKILL.md` (categories: foundation, social-media, youtube-longform, film-story, business-marketing, event-personal, education-professional, specialist-advanced; a new category is just a new folder). `<skill-name>` is kebab-case and matches the `name:` in the YAML frontmatter. Full guide: [docs/adding-a-skill.md](docs/adding-a-skill.md), skeleton: [docs/skill-template.md](docs/skill-template.md).
2. Frontmatter needs `name` and a `description` that clearly states when Claude should use the skill (trigger conditions), e.g. "Use when the user asks to edit a wedding highlight film…".
3. Follow the structure of existing skills: overview, when to use / not use, inputs to collect, workflow, pacing/cut rules, color, audio, captions/text, export presets, quality checklist, common mistakes, example prompts.
4. Each skill must stand alone if copied by itself. Link to `../../../shared/references/` for depth, but repeat critical settings inline.
5. ffmpeg commands must use placeholders (`input.mp4`, `output.mp4`), never overwrite inputs, and be syntax-checked (`ffmpeg -hide_banner -h` / a dry parse) before submitting.
6. Add the skill to the README catalog table and to `.claude-plugin/marketplace.json`.

## Style

- Plain, direct language. Short rules beat long essays.
- Give numbers where they help (loudness targets, bitrates, cut lengths) and say when they are starting points, not laws.
- Editor-agnostic first (ffmpeg), then brief Premiere / DaVinci / CapCut notes.

## Pull requests

Keep each PR focused on one skill or one reference. Describe what changed and how you tested any commands.
