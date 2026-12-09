---
name: writepitch-facts
description: Add, correct, challenge and reconcile the user's career facts, stories and wording rules in their WritePitch workspace. Use when the user shares new experience, a number, a correction, a story, or asks to strengthen their fact base or close gaps.
---

# Build and challenge the fact base

`WRITEPITCH_ROOT` means the WritePitch folder: two levels above this file (Claude Code: `${CLAUDE_PLUGIN_ROOT}`; Gemini CLI: the extension folder; Codex and Antigravity: the installed plugin folder).

Read `WRITEPITCH_ROOT/skills/writepitch/SKILL.md` first.

## Fact format (`facts/experience_facts.md`)

One section per role, most recent first:

```
## <Employer>, <Title> (<Mon YYYY> – <Mon YYYY>)
Scope: <team size, reports, budget, regions, users>
- [CONFIRMED] <claim> (source: <resume v1 | user, YYYY-MM-DD | review doc>)
- [RECONCILE] <claim> — question: <what is unclear>
Tools: ...
Domain and compliance: ...
```

Rules:
- A fact is one claim. Split compound claims.
- Keep the source and the date the user confirmed it.
- Never delete a fact silently. If the user corrects one, replace it and note the change in `facts/changelog.md` (create if missing).
- RECONCILE items are never used in any output until the user answers.

## Working session

1. Read the fact file, wording rules and gaps. If `$ARGUMENTS` names a role or topic, start there.
2. List the weakest claims: no number, no scope, no outcome, no date, or RECONCILE.
3. Ask three to five questions at a time from `WRITEPITCH_ROOT/skills/writepitch/references/challenge_questions.md`. Push back where a claim would not survive an interview, and say why.
4. Write answers back immediately. Add new distinctions to `rules/wording_rules.md` with the reason. Add stories to `facts/stories.md` in the user's words (situation, what they did, result, what they learned).
5. Update `facts/gaps.md`: close gaps the new facts cover, add new ones.
6. End with: facts added or changed, RECONCILE items still open, and which tracked jobs or resume versions the change affects (check `tracker/application_tracker.md`).

## Stories (`facts/stories.md`)

Keep five core stories that cover most interviews: a build from scratch, a turnaround or modernization, a hard people decision, a conflict with a senior stakeholder, and a failure with what changed after. Each story: a two-minute version and a one-line cue. Mark which facts each story rests on. Never add a detail the user did not give.
