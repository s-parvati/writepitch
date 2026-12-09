# Changelog

## 0.3.0
- Renamed from NextRole to ColdRead to avoid clashing with existing job-search products. Commands are now `/coldread:<step>` (Claude Code, Gemini CLI) and `$coldread-<step>` (Codex).

## 0.2.0
- Runs in Claude Code, Codex and Gemini CLI from one repo: Codex plugin manifest and marketplace, Gemini CLI extension manifest, GEMINI.md and TOML commands.
- Skills renamed `coldread-*` so they stay unique in tools without namespaces; Claude Code and Gemini CLI keep short `/coldread:<step>` commands.
- Reviewer agents shared by Claude Code and Gemini CLI; `scripts/install_codex_agents.py` installs them as Codex custom agents.
- README with diagrams; issue templates for early users.

## 0.1.0
- First release for Claude Code: onboarding, fact base, verbatim JD capture with an auto-derived review panel, outline gate, build, blind weighted review with fact audit, scout and tracker.
