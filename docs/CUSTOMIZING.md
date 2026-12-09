# Customizing

## In your workspace (`config.md`)
- `target_readiness`: the score at which iteration stops (default 8.0).
- `max_rounds_before_asking` (default 3) and `runs_per_reviewer_final` (default 3).
- Reviewer weights. Blank means the defaults for the role's level (see `skills/nextrole/references/rubrics.md`).
- `scout_mode` (web or browser) and `scout_frequency`.
- `render_default`.

Edit `rules/style_rules.md` freely; the style scan reads its banned lists.

## In the plugin (for contributors)
- **A new ladder or function:** add it to `skills/nextrole/references/personas.md` with a row per level in the panel table and an example.
- **A new reviewer:** add `agents/<name>-reviewer.md` with the shared ground rules and a report format, add it to the table in `skills/review/SKILL.md`, and give it a default weight in `rubrics.md`.
- **A new resume shape:** extend `skills/nextrole/references/resume_standard.md`.

Keep everything generic. Do not add real people, companies or job postings; use the fictional example's style.
