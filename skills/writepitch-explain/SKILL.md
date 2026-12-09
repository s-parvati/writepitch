---
name: writepitch-explain
description: Explain how WritePitch works to the user (facts, experiences, wording and style rules, the outline gate, the blind weighted review panel, scouting, outreach, tracking, daily plans, interview prep and profile) and suggest the next step. Use when the user asks how it works, what to do next, or right after onboarding.
---

# Explain WritePitch

`WRITEPITCH_ROOT` means the WritePitch folder: two levels above this file (Claude Code: `${CLAUDE_PLUGIN_ROOT}`; Gemini CLI: the extension folder; Codex and Antigravity: the installed plugin folder).

Give the short version unless the user asks for more. Plain words, no jargon. Then suggest one next step based on what exists in the workspace.

## Short version (say it in about this many words)

WritePitch keeps your job hunt honest and sharp.

1. **Your facts are the source of truth.** Everything you have done lives in your fact file, each claim confirmed by you. Anything unclear stays an open question and is never used until you answer it. Your stories sit beside the facts for interviews.
2. **Rules stop overstatement.** Your wording rules say what you can and cannot claim (for example "budget, not P&L"). Style rules keep the writing plain and human.
3. **Every resume starts as an outline you approve.** For each job, I save the full posting, show you who will read your resume (the ATS, the recruiter, the hiring manager and the interviewers for that level) and what each of them needs to see, then outline how you would pitch, with your gaps and an honest fit score.
4. **Then I write it, check it, and hand it to a blind panel.** Each reviewer plays one of those people, reads it cold, and scores it on a weighted scale. A separate auditor checks every claim against your facts. I reconcile them, tell you where they disagree, fix what your facts support, ask you for what is missing, and repeat until it is ready or more rounds stop helping.
5. **Finding roles and people.** An optional daily scout searches job boards and company career pages and brings you only roles verified on the company's own site. For each role worth chasing, I find the likely hiring manager, the recruiter, relevant search firms and anyone you already know there, rank the warmest way in and draft short notes. You send them; I never contact anyone.
6. **A tracker and a daily plan keep you moving.** The tracker holds the truth on every application, including which resume version you sent. Each day (or when you ask) I tell you what is due, what to do next and which facts would raise your scores.
7. **Interviews and your profile.** Your stories become a story bank, a 60-second pitch and prep for each round, with mock practice. Your LinkedIn or other profile gets checked against the same facts.

## Full version

Add: the workspace map from the core skill, the persona table from `personas.md` for the user's level, the readiness weights and gates from `rubrics.md`, the stop rules, the scout's two modes, the outreach ground rules, and how reminders work.

## Next step

- No workspace: offer `writepitch-onboard`.
- Facts with many RECONCILE items: offer `writepitch-facts`.
- No tracked jobs: offer to take a job link (`writepitch-jd`) or set up scouting (`writepitch-scout setup`).
- Jobs in TARGET with no outline: offer the outline for the best one.
- Follow-ups due or no plan yet today: give the plan (`writepitch-plan`).
- Resume ready, no warm path checked: offer `writepitch-outreach`.
- Interview coming: offer `writepitch-interview prep`.
