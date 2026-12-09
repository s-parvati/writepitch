---
name: writepitch-track
description: Show and update the user's job applications in the WritePitch tracker, list follow-ups due, record status changes the user reports, and close roles into the ledger. Use when the user asks what is due, reports applying or hearing back, or wants a status overview.
---

# Track applications

`WRITEPITCH_ROOT` means the WritePitch folder: two levels above this file (Claude Code: `${CLAUDE_PLUGIN_ROOT}`; Gemini CLI: the extension folder; Codex and Antigravity: the installed plugin folder).

Read `WRITEPITCH_ROOT/skills/writepitch/SKILL.md` first.

## States

TARGET → RESUME READY → APPLIED → SCREENING → INTERVIEWING → OFFER, plus OUTREACH SENT, WATCH, and CLOSED (with an outcome: not selected, withdrawn, declined, posting closed, rejected by the user).

## Rules

- `tracker/application_tracker.md` is the source of truth for status. Change a state only on the user's word, and record the date and "user said" as the source.
- A claimed application without a confirmation email stays APPLIED with a note "confirmation not checked" until the user confirms.
- Every row keeps: company, role, official link (labelled OFFICIAL or AGGREGATOR), state, date, resume version sent, fit score, next action and its due date, contacts (details live in `network/contacts.md`).
- When the user reports applying or sending a note, set the follow-up due date at once (defaults in `writepitch-plan`) and offer `writepitch-outreach` if no warm path has been checked. When they report an interview, offer `writepitch-interview prep`.
- Keep a dated "Next actions" list at the top of the tracker. Each follow-up gets a due date (default: 7 days after applying, 5 business days after an interview).

## Commands

- **status (default):** show the next actions that are due or overdue, then a compact table by state. Flag rows with no next action.
- **update:** change state, add the resume version or a contact, set the next follow-up.
- **plan:** run the `writepitch-plan` skill (today's recommended next steps across every role).
- **close:** write one row to `tracker/closed_ledger.md` first (company, role, job id, outcome, date decided, resume version), then move the tracker row to the closed section. If `config.md` says `delete_closed_jds: true`, delete `jobs/<job>/JD_VERBATIM.md` only after the ledger row exists. Keep the resume versions and reviews.

## Version link

When the user reports applying, record which resume version they sent and mark it SENT in `resumes/resume_index.md`. If they are not sure, list the versions for that job with dates and ask.
