---
name: writepitch-review
description: Run the blind, weighted review panel on a tailored resume (ATS, recruiter, hiring manager, panel interviewer, skip-level and level calibration, each a fresh subagent with a persona derived from the role and JD) plus a separate fact audit, reconcile the findings, and iterate until the stop rules are met. Use when the user asks for a review or says they intend to apply.
---

# Blind panel review and iterative refinement

`WRITEPITCH_ROOT` means the WritePitch folder: two levels above this file (Claude Code: `${CLAUDE_PLUGIN_ROOT}`; Gemini CLI: the extension folder; Codex and Antigravity: the installed plugin folder).

Read `WRITEPITCH_ROOT/skills/writepitch/SKILL.md`, `WRITEPITCH_ROOT/skills/writepitch/references/personas.md` and `WRITEPITCH_ROOT/skills/writepitch/references/rubrics.md` first.

Be constructive and critical. The goal is a resume that gets the user an interview through every screen, not a high score.

## 0. Inputs

- The resume version (latest `jobs/<job>/resume_v<N>.md` unless named). If a rendered PDF or DOCX exists, the ATS reviewer gets its extracted text, not the markdown.
- `jobs/<job>/JD_VERBATIM.md`, unedited.
- `jobs/<job>/panel.md`. If it is missing, build it now with the `writepitch-jd` skill's step 3 and show it to the user first.
- **Standing facts** for reviewers: a short list in `jobs/<job>/standing_facts.md` (create from `WRITEPITCH_ROOT/templates/_job/standing_facts.md`) of decided items reviewers must not spend findings on, such as "the candidate is targeting this level without holding the title" or "a known gap the user has accepted". Keep it short. Never put advocacy in it.

## 1. Run the panel in parallel, blind

Launch one fresh subagent per reviewer, all at once, using the reviewer agents in `WRITEPITCH_ROOT/agents/` (see "Reviewer agents in each tool" in the core skill for how to start them in Claude Code, Gemini CLI and Codex). The user asking for a review is the request to start subagents.

| Agent | Receives |
|---|---|
| `writepitch-ats-reviewer` | extracted resume text, verbatim JD, standing facts |
| `writepitch-recruiter-reviewer` | resume, verbatim JD, recruiter persona card, standing facts |
| `writepitch-hiring-manager-reviewer` | resume, verbatim JD, hiring manager persona card, standing facts |
| `writepitch-panel-interviewer-reviewer` | resume, verbatim JD, panel persona card, standing facts (if the panel has one) |
| `writepitch-executive-reviewer` | resume, verbatim JD, skip-level persona card, standing facts (if the panel has one) |
| `writepitch-level-calibration-reviewer` | resume, verbatim JD, the three rungs to score |
| `writepitch-fact-auditor` | resume, the full fact files and wording rules (copies, not a digest), no JD |

Rules:
- Pass file contents exactly. Add nothing about how the resume was built, earlier scores or what you hope they find.
- No reviewer sees another reviewer's output.
- If a reviewer received anything other than the verbatim JD, the round is invalid; rerun it.
- With `runs=3`, run each screening reviewer three times and use the mean (recommended only for the final check before applying).

Save each report to `jobs/<job>/reviews/v<N>/<reviewer>.md`.

## 2. Reconcile

Follow `rubrics.md`:
1. Compute the readiness score with the weights in `config.md` (or the defaults), and check both gates.
2. Cluster findings, rank by screening stage, and show where reviewers agree and disagree, with your call on each disagreement.
3. One table: finding, tag, stages affected, raised by, proposed fix.
4. Separate the fixes into: **do now** (safe tags, no new facts needed), **your call** (trade-offs), **needs a fact from you** (MISSING_EVIDENCE, as direct questions), **not fixable** and **interview only**.
5. Compare with the previous round, if any: score change per reviewer, regressions, and whether the change is inside the noise band.

Save the reconciliation to `jobs/<job>/reviews/v<N>/summary.md` and log the round in `resumes/resume_index.md`.

## 3. Report to the user

Lead with the readiness score, the gates, and the one thing most likely to get the resume rejected, then the grouped fixes and the questions. Keep it brief; the full reports are in the files.

## 4. Iterate

With the user's go-ahead (or automatically for "do now" fixes if the user has said to iterate), apply fixes that the facts support, write `resume_v<N+1>.md` through the `writepitch-build` skill, and run a fresh round. Apply the stop rules in `rubrics.md` and say which one ended the loop. Never change a claim to please a reviewer unless the facts back it.

## 5. Apply stage

When the user says they intend to apply, also:
- draft answers to the posting's application questions from the facts;
- name the remaining gaps and the likely interview objection with a suggested answer from `facts/stories.md`;
- update the tracker row to RESUME READY with the version. Mark APPLIED only when the user says they applied.
