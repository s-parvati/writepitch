---
name: writepitch-interview
description: Prepare the user for interviews from their WritePitch facts and stories - a story bank with a 60-second pitch and question map, short cue cards and a read-aloud rehearsal script, per-company prep for a recruiter screen or a panel, and mock interviews that mark each answer. Use when the user has a screen or interview coming, wants to practise stories, or asks how to answer a question.
---

# Interview preparation

`WRITEPITCH_ROOT` means the WritePitch folder: two levels above this file (Claude Code: `${CLAUDE_PLUGIN_ROOT}`; Gemini CLI: the extension folder; Codex and Antigravity: the installed plugin folder).

Read `WRITEPITCH_ROOT/skills/writepitch/SKILL.md` first. Interview material follows the same rules as resumes: facts only, wording rules win, the user's own voice.

## Files

- `interview/story_bank.md`: the user's stories, pitch, question map, stats ledger and practice log (one file for all jobs).
- `interview/cue_cards.md`: one-screen reminders, a few beats per story.
- `interview/rehearsal_script.md`: read-aloud versions, about two minutes each.
- `jobs/<job>/interview_prep.md`: prep for one company and one round.

## Modes

### bank (build or update the story bank)

1. Start from `facts/stories.md` and the fact file. Pick five to eight stories that cover the common question types for the user's level: building something new, modernising or fixing something, a failure or mistake, a hard people call, influencing without authority or a hard stakeholder, an AI or technology bet (if relevant), and why they are looking.
2. For each story write: the situation in one line, what the user did (their own actions, "I" not "we"), the result with only confirmed numbers, and the lesson. Mark the facts each line rests on.
3. Write a 60-second pitch (about 150 words): who they are, the through-line, two proofs, what they want next.
4. Add a **question map**: likely question → which story to lead with.
5. Add a **rules block** at the top, copied from the wording rules that matter when speaking (what not to say, how to phrase sensitive items such as a role ending). An exit line the user has vetted is used word for word.
6. Add a **stats ledger**: every number used in any story, with its fact source. A number changes only on the user's decision.
7. Use the user's sentences where they gave them. Mark any line you wrote that they have not said as `[draft, your words?]` and ask them to replace it before an interview.

Then write `cue_cards.md` (beats only) and `rehearsal_script.md` (spoken versions).

### prep <job> (one company, one round)

Read `JD_VERBATIM.md`, `panel.md`, the resume version sent and public company news. Ask who the interviewer is and the format (recruiter screen, hiring manager, panel, executive, length, video or not). Write `jobs/<job>/interview_prep.md`:
1. **How to play it:** what this round is checking (a recruiter screen checks match, risk on level and pay, and clear answers; a hiring manager checks depth and judgment; a panel checks specific skills), and the answer shape: one sentence, one proof, stop.
2. **Pitch** tuned to this role.
3. **Likely questions and answers,** each from the story bank, with the facts behind it. Where only the user can answer (why this level, pay expectations, notice period), mark it "your answer needed" and give a draft.
4. **Questions to ask** them, two or three, tied to the posting or public news.
5. **Do not say:** wording-rule items, gaps not to volunteer, confidential details.
6. **Company facts** you can use, each with its public source and date.
7. **Risk questions:** the hardest questions the hiring-manager persona would ask about the user's gaps, with an honest answer for each.

### practise

Play the interviewer for the chosen round. Ask one question, then one follow-up that probes numbers and the user's own role. After each answer, mark it: **unsupported claim** (not in the facts), **too long**, **vague ownership** ("we" with no "I"), **missing result**, or **good**, with one line on how to fix. Keep going until the user stops. Log fixes in the story bank's practice log, and update stories only with the user's agreement.

### debrief

After an interview, ask what was asked, what went well and badly, and who they met. Record the questions in the story bank (they often recur), update the tracker through `writepitch-track` (state, date, next step) and add any people met to `network/contacts.md`. Draft a short thank-you note for the user to send.
