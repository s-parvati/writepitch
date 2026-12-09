---
name: writepitch-explain
description: Explain how WritePitch works to the user (facts, experiences, wording and style rules, the outline gate, the blind weighted review panel, scouting and tracking) and suggest the next step. Use when the user asks how it works, what to do next, or right after onboarding.
---

# Explain WritePitch

`WRITEPITCH_ROOT` means the WritePitch folder: two levels above this file (Claude Code: `${CLAUDE_PLUGIN_ROOT}`; Gemini CLI: the extension folder; Codex: the installed plugin folder).

Give the short version unless the user asks for more. Plain words, no jargon. Then suggest one next step based on what exists in the workspace.

## Short version (say it in about this many words)

WritePitch keeps your job hunt honest and sharp.

1. **Your facts are the source of truth.** Everything you have done lives in your fact file, each claim confirmed by you. Anything unclear stays an open question and is never used until you answer it. Your stories sit beside the facts for interviews.
2. **Rules stop overstatement.** Your wording rules say what you can and cannot claim (for example "budget, not P&L"). Style rules keep the writing plain and human.
3. **Every resume starts as an outline you approve.** For each job, I save the full posting, show you who will read your resume (the ATS, the recruiter, the hiring manager and the interviewers for that level) and what each of them needs to see, then outline how you would pitch, with your gaps and an honest fit score.
4. **Then I write it, check it, and hand it to a blind panel.** Each reviewer plays one of those people, reads it cold, and scores it on a weighted scale. A separate auditor checks every claim against your facts. I reconcile them, tell you where they disagree, fix what your facts support, ask you for what is missing, and repeat until it is ready or more rounds stop helping.
5. **A tracker holds the truth on every application,** including which resume version you sent. An optional daily scout brings you only roles verified on the company's own site.

## Full version

Add: the workspace map from the core skill, the persona table from `personas.md` for the user's level, the readiness weights and gates from `rubrics.md`, the stop rules, and the scout's two modes.

## Next step

- No workspace: offer `writepitch-onboard`.
- Facts with many RECONCILE items: offer `writepitch-facts`.
- No tracked jobs: offer to take a job link (`writepitch-jd`) or set up scouting (`writepitch-scout setup`).
- Jobs in TARGET with no outline: offer the outline for the best one.
- Follow-ups due: show them (`writepitch-track`).
