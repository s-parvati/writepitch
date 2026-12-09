---
name: writepitch-onboard
description: First-run setup for a WritePitch job hunt. Creates the private workspace, asks for target titles, target profile, industries, location and preferences, ingests a base resume and builds a fact base the user has challenged. Use when the user is new to WritePitch, says "get started", or no workspace exists.
---

# Onboard a new user

`WRITEPITCH_ROOT` means the WritePitch folder: two levels above this file (Claude Code: `${CLAUDE_PLUGIN_ROOT}`; Gemini CLI: the extension folder; Codex and Antigravity: the installed plugin folder).

Read `WRITEPITCH_ROOT/skills/writepitch/SKILL.md` first.

Ask in small groups of two to five questions, never one long form. Use a multiple-choice question tool when one is available. After each group, write the answers to the right file and read back a one-line summary. The user can stop at any step and resume later; the files hold the state.

## 1. Workspace

- Use the path in `$ARGUMENTS` if given, else propose `./job-hunt-workspace/`.
- Copy every file from `WRITEPITCH_ROOT/templates/` into it, keeping the folder structure in the map in the core skill, except the `_job/` folder (per-job templates used later by the `jd`, `outline` and `review` skills). Create an empty `jobs/` folder. Do not overwrite existing files.
- If the folder is inside a git repository, check `.gitignore`. If the workspace is not ignored, warn the user and offer to add it. Their facts should never be committed to a public repo.

## 2. What they are looking for → `profile/search_profile.md`

- Target titles, and acceptable adjacent titles.
- Function and level. If they are unsure, read their resume first (step 4), then propose two or three target profiles with a one-line reason each and let them pick. Example: "Staff backend engineer at a fintech", "Engineering manager, platform", "Senior engineer moving into ML infrastructure".
- Seniority floor and what would be a step down.

## 3. Where and how → `profile/search_profile.md`

- Industries and domains: rate up, rate down, avoid.
- Company stage and size (startup, growth, enterprise, public sector), and companies to include or avoid.
- Location, onsite, hybrid or remote, relocation (default no), travel tolerance.
- Work authorization and any sponsorship need. Treat it as a hard filter for scouting.
- Compensation floor and target, and what is negotiable.
- Timeline, current employment status, deal-breakers (pace, culture, on-call).
- Known gaps they already worry about.

## 4. Raw material

Ask for a base resume (PDF, DOCX or pasted text) and anything else: LinkedIn text, performance reviews, project notes, portfolio links. Messy is fine. To read a PDF use `pdftotext -layout`; for DOCX use `pandoc -t plain`.

Optional, and helpful for outreach: ask for an export of their professional connections (for example, LinkedIn: Settings, Data privacy, Get a copy of your data, Connections). Save it as `network/connections.csv`. Explain that it stays in their workspace and is used only to find warm paths into companies they target. Also ask for former managers and colleagues they would happily contact. Once the target companies exist (scout setup), build the network map (`writepitch-outreach map`).

## 5. Extract facts → `facts/experience_facts.md`

Follow the `writepitch-facts` skill: pull every claim into the fact file by role, mark each CONFIRMED (clearly stated in a source the user gave or by the user) or RECONCILE (ambiguous, inconsistent between sources, or a number with no baseline). List every claim with no number, scope or outcome. Flag date or title mismatches between sources.

## 6. Challenge round

Use `WRITEPITCH_ROOT/skills/writepitch/references/challenge_questions.md`. Go role by role, most recent first. Record answers as facts and the distinctions as wording rules in `rules/wording_rules.md`. Collect stories the user tells in `facts/stories.md`, in their words. Repeat until the user says stop. Tell them they can continue any time with `writepitch-facts`.

## 7. Honest gaps → `facts/gaps.md`

List what their target roles usually ask for that the facts do not show. Every fit score uses this list.

## 8. Master resume → `resumes/master.md`

Build a neutral master from the fact base, following `WRITEPITCH_ROOT/skills/writepitch/references/resume_standard.md` and `rules/style_rules.md`. Show it in chat. Every tailored resume starts from this file. Record it as `master-v1` in `resumes/resume_index.md`.

## 9. The tour

Run the `writepitch-explain` skill in short form, then offer the next steps:
1. Paste a job link or text to see who will judge you and how you would pitch (`writepitch-jd`).
2. Set up scouting, on demand or daily, with web search or through their own browser on the job sites they use (`writepitch-scout setup`).
3. Get a daily plan with reminders and follow-ups, on demand or scheduled each morning, optionally after the scout (`writepitch-plan remind`).
4. Find the people around a role and the warmest way in, or start a search-firm round (`writepitch-outreach`).
5. Review their LinkedIn or other public profile against the facts (`writepitch-profile`).
6. Build their interview story bank (`writepitch-interview bank`).
7. Keep building facts (`writepitch-facts`).

Write `state/session_state.md` with what was set up and what is open.
