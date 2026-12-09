# Contributing

Thanks for helping. A few rules keep WritePitch useful and safe:

1. **No personal data.** No real names, employers, numbers, contacts, applications or job postings in any file. Use invented examples (see `examples/fictional-user`).
2. **Facts first.** Any change must keep the core rule: nothing reaches a resume unless it traces to a confirmed fact.
3. **Keep reviewers blind.** Reviewer agents receive only the page, the verbatim JD, their persona card and standing facts. The fact auditor alone sees facts.
4. **Plain writing.** Run `python3 scripts/style_scan.py` on any example resume you add.
5. **Validate** before opening a pull request: `claude plugin validate .` and `gemini extensions validate .`, and if you can, `codex plugin marketplace add .` followed by `codex plugin add writepitch@writepitch`.
6. **Keep it tool-neutral.** Skills and agents must work in Claude Code, Codex and Gemini CLI: no tool-specific variables, and agent frontmatter limited to `name` and `description`.

Open an issue first for larger changes, such as a new ladder or reviewer.

## Gemini app pack

After changing any skill, agent, reference or template, run `python3 scripts/build_gemini_app_pack.py` and commit `dist/gemini-app/`. The test suite fails if the pack is out of date.
