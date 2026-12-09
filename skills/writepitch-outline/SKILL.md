---
name: writepitch-outline
description: Produce the one-page outline for a tailored resume (JD requirements quoted, the facts that answer each, gaps, cuts, positioning, honest fit score and likely objection) and wait for the user's approval. Use before any tailored resume is written.
---

# Outline first, then wait

`WRITEPITCH_ROOT` means the WritePitch folder: two levels above this file (Claude Code: `${CLAUDE_PLUGIN_ROOT}`; Gemini CLI: the extension folder; Codex and Antigravity: the installed plugin folder).

Read `WRITEPITCH_ROOT/skills/writepitch/SKILL.md` first. Then read, fresh: `jobs/<job>/JD_VERBATIM.md`, `jobs/<job>/panel.md`, all of `facts/`, `rules/wording_rules.md`, `rules/style_rules.md`, `profile/search_profile.md` and `resumes/master.md`.

If there is no verbatim JD, stop and run the `writepitch-jd` skill.

## Pre-write audit

List every master claim with no number, scope or outcome that matters for this JD, and any date or title inconsistency. Ask for what is missing.

## The outline (show in chat and save to `jobs/<job>/outline.md` using `WRITEPITCH_ROOT/templates/_job/outline.md`)

1. **Requirements.** Each JD requirement in the JD's own words, the fact or facts that answer it, and a strength: STRONG, PARTIAL, WEAK, MISSING.
2. **Gaps.** What the JD asks for that the facts do not show. For each, the specific fact that would close it, as a question to the user.
3. **Positioning.** The headline and summary angle, the three to five achievements to lead with, section order, and which panel persona each lead achievement is aimed at.
4. **Changes from the master.** Additions, rewordings, cuts (name the bullets), and why.
5. **Keywords.** Required and preferred JD terms that are true and will appear; terms that are not true and will not.
6. **Fit.** Honest score 1 to 10, the hardest panel persona's most likely objection, and how the resume answers it (or that it cannot).
7. **Length budget** per `resume_standard.md`.

## Check the outline before showing it

- Every claim traces to a CONFIRMED fact. No RECONCILE items.
- No wording-rule violation.
- Titles, dates and employers match the fact file.

## Wait

Ask the user to approve or correct. Do not write the resume until they approve. If they supply new facts, add them through the `writepitch-facts` skill first, then update the outline.
