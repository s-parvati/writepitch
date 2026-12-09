---
name: writepitch-plan
description: Give the user today's job-hunt plan from their WritePitch workspace - reminders and follow-ups due, recommended next steps across every role (apply, reach out, follow up, prepare, close), open fact questions that would raise scores, and a learning plan for honest gaps. Keeps a short session-state note so work resumes cleanly. Use when the user asks what to do next, what is due, for reminders, a morning plan or a weekly review.
---

# Plan the next steps

`WRITEPITCH_ROOT` means the WritePitch folder: two levels above this file (Claude Code: `${CLAUDE_PLUGIN_ROOT}`; Gemini CLI: the extension folder; Codex and Antigravity: the installed plugin folder).

Read `WRITEPITCH_ROOT/skills/writepitch/SKILL.md` first.

## Read

`state/session_state.md`, `tracker/application_tracker.md`, `network/contacts.md`, `scout/scout_seen.md` (last run), `facts/experience_facts.md` (RECONCILE items), `facts/gaps.md`, `resumes/resume_index.md`, every `jobs/*/` folder (what exists: outline, versions, reviews, interview prep) and `plan/learning_plan.md`. Use today's date from the system or ask.

## Modes

- **today (default):** the daily plan below.
- **week:** the same, plus a pipeline summary (counts by state, response rate, roles stuck more than 14 days with no next action), what worked (which paths got replies) and one change to try.
- **gaps:** build or update `plan/learning_plan.md` (see below).
- **remind:** set up a daily reminder (see below).

## The daily plan

Write it as one short list, at most twelve items, in this order, each with the reason and the skill that does it:

1. **Due or overdue today.** Follow-ups from the tracker's "Next actions" list and `network/contacts.md`; interviews in the next 72 hours (offer `writepitch-interview prep`); offers or deadlines.
2. **Ready to send.** Resumes that passed the review gates but are not marked APPLIED; drafted notes not marked SENT. Remind the user that they send; ask them to tell you when they have.
3. **Unconfirmed.** Applications with "confirmation not checked", rows with no resume version, outreach with no date. Ask one question per item.
4. **Best next moves on open roles,** ranked by fit, then by how fresh the posting is, then by whether a warm path exists:
   - TARGET with fit 7+ and no outline → `writepitch-outline`.
   - Outline approved, no resume → `writepitch-build`.
   - Resume ready, no warm path checked → `writepitch-outreach`.
   - APPLIED more than 7 days, no contact → `writepitch-outreach` (hiring manager), then a follow-up.
   - Posting older than 45 days or no longer live → suggest WATCH or close.
5. **Facts that would move scores.** MISSING_EVIDENCE findings from recent reviews and RECONCILE items, each as one direct question, with the role it would help.
6. **Reconnect this week.** Up to five people from the network map's weekly plan whose send date has come, with their drafted notes. If `network/map.md` is missing or older than the target list, suggest `writepitch-outreach map`.
7. **Pipeline health.** If fewer than three active applications or no new outreach this week, say so and suggest a scout run or a search-firm round (`writepitch-outreach firms`).
8. **One growth step** from the learning plan, if one exists.

End with one line: what you recommend doing first.

Rules:
- Recommend; never act on the user's behalf. Nothing is marked applied, sent or closed without the user's word.
- Be honest about long shots. If a role is below 6 and has no warm path, say it is not worth more resume time.
- When the user reports something (applied, sent, heard back), update the tracker through `writepitch-track` and the contacts file, then set the next follow-up date.

## Reminders

Follow-up defaults: 7 days after applying, 5 business days after a note or an interview, once only, then stop. Every follow-up gets a due date in the tracker's "Next actions" list when the triggering event is recorded.

To be reminded without asking, set up a daily run with the user's tool, the same way as the scout (scheduled tasks in Claude, or a cron job that runs `claude -p`, `gemini -p` or `codex exec`) with the prompt "Run the writepitch-plan skill for the workspace at <path>." It can be combined with the scout: "Run writepitch-scout, then writepitch-plan." Record the choice in `config.md` (`plan_frequency`).

## Learning plan (`gaps` mode)

For each gap in `facts/gaps.md` that the target roles keep asking for:
- Say whether it can be closed in weeks (a course, a small project, a certification) or only by a job.
- For closable gaps, propose a short plan: what to do, by when, and the exact wording the user may claim once done ("completed X", "built a prototype that does Y"). Never let a plan item become a claim before the user confirms it is done; then add it to the facts.
- Suggest visibility steps tied to real work (a write-up, a talk, an open-source contribution) only when the user wants them.
Keep a dated log at the bottom of `plan/learning_plan.md`.

## Session state

`state/session_state.md` holds the working notes: active threads, decisions in the user's words with dates, and open questions. Read it at the start of any session. Rewrite it (do not append forever) after an outline is approved, a resume is built, the user applies, or the user makes a decision. Keep it under about 60 lines.
