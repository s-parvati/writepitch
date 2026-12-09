---
name: writepitch-profile
description: Review and rewrite the user's public professional profile (for example LinkedIn headline, About, role entries and skills) against their WritePitch facts, keep a keyword bank for ATS and recruiter search, and draft cover notes for a job. Recommends only; the user posts. Use when the user asks about their LinkedIn or online profile, keywords, or a cover letter or note.
---

# Profile, keywords and cover notes

`WRITEPITCH_ROOT` means the WritePitch folder: two levels above this file (Claude Code: `${CLAUDE_PLUGIN_ROOT}`; Gemini CLI: the extension folder; Codex: the installed plugin folder).

Read `WRITEPITCH_ROOT/skills/writepitch/SKILL.md` first. Everything here follows the facts, the wording rules and the style rules, and goes through `scripts/style_scan.py` before the user sees it.

## Profile review (`profile`)

Ask the user to paste their current profile text (or, in browser mode, open their own profile page for you to read). Never log in or edit it for them.
1. **Compare with peers.** Look at a few public profiles of people already in the target role and level (found by web search) and note what they show: scope in the headline, metrics in the About, a scope line per role. Do not copy their text.
2. **Gaps.** List what is missing or out of date against the fact base: headline with no scope or domain, an About without numbers, roles with no description, titles or dates that differ from the facts or the resume.
3. **Rewrite** each section within the site's limits (for LinkedIn: headline 220 characters, About about 2,600): a scope-first headline with target keywords; a short first-person About with three to five confirmed numbers; a scope line and two or three bullets per role; a skills list drawn from the keyword bank.
4. **Confirm before you post.** List every title, date or number that differs between the profile, the resume and the facts. The user picks the version that matches their records (background checks use them). Record the decision as a wording rule.
Save the result to `profile/profile_recommendations.md`.

## Keyword bank (`keywords`)

Build `profile/keyword_bank.md` from the fact base and the postings the user has saved: group keywords by theme (domain, technical, leadership, tools), and mark each as **backed** (a fact supports it) or **not backed** (never used until a fact supports it). After each new JD, add the terms it uses that the user can honestly claim, and list the frequent ones they cannot as gaps in `facts/gaps.md`. The build and review skills read this file for keyword coverage.

## Cover note (`cover <job>`)

Only when the posting asks for one or the user wants it. Three short paragraphs, under 250 words: why this role (tied to something specific in the posting), two or three confirmed facts that answer its top requirements, and a plain close. No repeated resume bullets, no flattery of the company. Save as `jobs/<job>/cover_note_v<N>.md` and log it in `resumes/resume_index.md`. If the user says they intend to apply with it, the fact auditor checks it along with the resume.
