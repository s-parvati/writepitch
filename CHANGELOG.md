# Changelog

## 0.7.0
- Google Antigravity plugin (beta): `.antigravity-plugin/plugin.json` and `rules/AGENTS.md`; skills and reviewer agents load from the shared folders. Install with `agy plugin install https://github.com/s-parvati/writepitch`.
- Gemini web and Mac app, lite edition: one skill built from the same sources by `scripts/build_gemini_app_pack.py` into `dist/gemini-app/` (folder and zip). Reviews run as sequential passes or as paste-into-new-chat blind prompts; the workspace lives in Google Drive or files the user keeps; scripts become manual checks. Guide in `docs/GEMINI_APP.md`.
- Tests check the Antigravity layout against Google's published plugin rules and that the committed Gemini app pack is current.

## 0.6.0
- Network map (`/writepitch:outreach map`): `scripts/network_map.py` matches your connections export against every target company, past employer and frequent employer, locally. Heat score per company, best contacts and why, partial-match review with `network/company_aliases.md`, and a weekly reconnect plan that feeds the daily plan. The scout reruns it when it adds companies.
- Recruiter search test (`/writepitch:profile search`): writes the searches a recruiter would likely run and `scripts/recruiter_search.py` scores your pasted profile field by field (FOUND, WEAK, MISSED), suggesting only keywords your facts back and putting unheld target titles in open-to-work settings.
- Unit tests for both scripts against the fictional example. `.gitignore` blocks real `connections.csv` files.

## 0.5.0
- Outreach skill: finds the likely hiring manager, named recruiters, search firms, peers and your own connections (from your connections export) for a role; ranks warm paths; drafts notes and referral blurbs you send; records contacts with labelled sources. `firms` and `network` modes for search-firm rounds and reconnects.
- Plan skill: a daily plan with reminders and follow-ups due, the best next move per role, facts that would raise scores, pipeline health and a learning plan for closable gaps. Can run every morning, alone or after the scout. Session-state notes so work resumes cleanly.
- Interview skill: story bank with pitch, question map and stats ledger; cue cards and rehearsal script; prep per company and round; mock practice that marks answers; debrief.
- Profile skill: LinkedIn or public profile review against your facts, a keyword bank of backed terms, cover notes.
- Scout searches named job boards as well as career pages and flags warm paths for strong matches. Build tags every change FACT or SAID. Reviewer prompts are frozen within a job.
- README and architecture updated, new warm-paths diagram, fictional contacts and plan examples.

## 0.4.0
- Renamed to WritePitch to avoid clashing with existing job-search products and trademarks. Commands are now `/writepitch:<step>` (Claude Code, Gemini CLI) and `$writepitch-<step>` (Codex).

## 0.2.0
- Runs in Claude Code, Codex and Gemini CLI from one repo: Codex plugin manifest and marketplace, Gemini CLI extension manifest, GEMINI.md and TOML commands.
- Skills renamed `writepitch-*` so they stay unique in tools without namespaces; Claude Code and Gemini CLI keep short `/writepitch:<step>` commands.
- Reviewer agents shared by Claude Code and Gemini CLI; `scripts/install_codex_agents.py` installs them as Codex custom agents.
- README with diagrams; issue templates for early users.

## 0.1.0
- First release for Claude Code: onboarding, fact base, verbatim JD capture with an auto-derived review panel, outline gate, build, blind weighted review with fact audit, scout and tracker.
