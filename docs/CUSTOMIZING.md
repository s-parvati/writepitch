# Customizing

## In your workspace (`config.md`)
- `target_readiness`: the score at which iteration stops (default 8.0).
- `max_rounds_before_asking` (default 3) and `runs_per_reviewer_final` (default 3).
- Reviewer weights. Blank means the defaults for the role's level (see `skills/coldread/references/rubrics.md`).
- `scout_mode` (web or browser) and `scout_frequency`.
- `render_default`.

Edit `rules/style_rules.md` freely; the style scan reads its banned lists.

## In the plugin (for contributors)
- **Paths:** refer to bundled files as `COLDREAD_ROOT/...`, never a tool-specific variable.
- **A new ladder or function:** add it to `skills/coldread/references/personas.md` with a row per level in the panel table and an example.
- **A new reviewer:** add `agents/coldread-<name>-reviewer.md` (frontmatter with only `name` and `description`, so Claude Code and Gemini CLI both accept it) with the shared ground rules and a report format, add it to the table in `skills/coldread-review/SKILL.md`, and give it a default weight in `rubrics.md`.
- **A new resume shape:** extend `skills/coldread/references/resume_standard.md`.

Keep everything generic. Do not add real people, companies or job postings; use the fictional example's style.
