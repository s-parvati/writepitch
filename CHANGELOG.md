# Changelog

## 0.4.0
- Renamed to WritePitch to avoid clashing with existing job-search products and trademarks. Commands are now `/writepitch:<step>` (Claude Code, Gemini CLI) and `$writepitch-<step>` (Codex).

## 0.2.0
- Runs in Claude Code, Codex and Gemini CLI from one repo: Codex plugin manifest and marketplace, Gemini CLI extension manifest, GEMINI.md and TOML commands.
- Skills renamed `writepitch-*` so they stay unique in tools without namespaces; Claude Code and Gemini CLI keep short `/writepitch:<step>` commands.
- Reviewer agents shared by Claude Code and Gemini CLI; `scripts/install_codex_agents.py` installs them as Codex custom agents.
- README with diagrams; issue templates for early users.

## 0.1.0
- First release for Claude Code: onboarding, fact base, verbatim JD capture with an auto-derived review panel, outline gate, build, blind weighted review with fact audit, scout and tracker.
