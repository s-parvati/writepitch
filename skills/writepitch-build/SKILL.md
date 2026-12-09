---
name: writepitch-build
description: Write the tailored resume from an approved outline as a versioned markdown file, self-verify it (fact trace, parse, keywords, style scan) and optionally render DOCX or PDF. Use after the user approves an outline, or to produce a new version after a review round.
---

# Write, verify, version

`WRITEPITCH_ROOT` means the WritePitch folder: two levels above this file (Claude Code: `${CLAUDE_PLUGIN_ROOT}`; Gemini CLI: the extension folder; Codex and Antigravity: the installed plugin folder).

Read `WRITEPITCH_ROOT/skills/writepitch/SKILL.md`, `WRITEPITCH_ROOT/skills/writepitch/references/resume_standard.md`, `rules/wording_rules.md` and `rules/style_rules.md` first.

Only build from an outline the user approved (`jobs/<job>/outline.md`). If none exists, run the `writepitch-outline` skill.

## 1. Write

- Start from `resumes/master.md`, not from another tailored resume. Stay close to master wording; every change is listed in the outline.
- Write markdown that renders cleanly: `#` name, a contact line, `##` section headings, `###` role lines (`Title | Employer | Location`, then dates on the next line), `-` bullets. No tables, no images, no HTML.
- Save as the next version: `jobs/<job>/resume_v<N>.md`. Never overwrite an earlier version.
- Tag every change from the previous version FACT (with its fact source) or SAID (the user's statement, with the date). A change you cannot trace is reverted and raised with the user.
- Keywords come from `profile/keyword_bank.md` and the JD; use only terms marked backed.
- A cover note, if wanted, is written with `writepitch-profile cover <job>`.

## 2. Self-verify (always, before showing)

Run the checklist in `resume_standard.md`:
1. Fact trace: list every number and claim with the fact it rests on. Anything without one is removed or raised with the user.
2. Wording rules.
3. Parse check on the text.
4. Keyword coverage against `JD_VERBATIM.md`, with what is missing and why.
5. Style: `python3 WRITEPITCH_ROOT/scripts/style_scan.py jobs/<job>/resume_v<N>.md --rules rules/style_rules.md`. Fix every hit. Then reread for "what still sounds like AI?" and read it aloud in your head. Report what the scan found and what you changed.
6. No placeholders in a final file.

## 3. Version log

Append a row to `resumes/resume_index.md`: job, version, date, based on (master version), changes from the master, status (DRAFT, REVIEWED, SENT). Update the tracker row's resume column.

## 4. Show and offer

Show the resume in chat with the self-verify summary. Then offer:
- Rendering to DOCX or PDF (`python3 WRITEPITCH_ROOT/scripts/render_resume.py jobs/<job>/resume_v<N>.md --format docx|pdf|both --out jobs/<job>/`). The file name follows `resume_standard.md`. After rendering a PDF, extract its text and confirm the page count and reading order.
- The blind review panel (`writepitch-review`), which runs automatically when the user says they intend to apply.

If `$ARGUMENTS` already asks for a format, render without asking.
