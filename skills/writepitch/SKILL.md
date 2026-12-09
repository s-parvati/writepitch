---
name: writepitch
description: Core rules and file map for a facts-first job hunt. Use whenever the user is job hunting, building or tailoring a resume, reviewing a resume against a job description, scouting or tracking job applications, finding recruiters, hiring managers or connections, planning next steps and reminders, updating a LinkedIn profile, or preparing for interviews. Routes to the onboard, facts, jd, outline, build, review, scout, outreach, track, plan, interview, profile and explain skills.
---

# WritePitch: core rules

`WRITEPITCH_ROOT` means the WritePitch folder: two levels above this file (Claude Code: `${CLAUDE_PLUGIN_ROOT}`; Gemini CLI: the extension folder; Codex and Antigravity: the installed plugin folder).

WritePitch runs a job search on one rule: **nothing goes on a resume, cover note, message or fit rating unless it traces to a fact the user confirmed.** The resume is an output. The user's fact files are the source of truth.

Read this file before any other WritePitch skill does real work.

## The four layers

| Layer | Purpose | Files in the user's workspace |
|---|---|---|
| Facts | Dated, confirmed claims per role: title, dates, scope, numbers, tools, domain. Each is CONFIRMED or RECONCILE. RECONCILE items are open questions and are never used until the user answers. | `facts/experience_facts.md`, `facts/gaps.md` |
| Experiences | The stories behind the facts, in the user's own words, for summaries, outreach and interviews. | `facts/stories.md` |
| Do's and don'ts | Wording rules (personal: what the user may and may not claim) and style rules (shared: banned words, bullet shape, rhythm). | `rules/wording_rules.md`, `rules/style_rules.md` |
| Weighted reviewers | A blind panel whose personas are derived from the target role and the JD, plus a fact auditor that alone sees the fact files. | defined per job in `jobs/<job>/panel.md`; weights in `config.md` |

Around them: `profile/` (targets, preferences, keyword bank, profile advice), `tracker/` (applications and the closed ledger), `scout/` (seen log and target companies), `network/` (contacts and your connections export), `interview/` (story bank and practice), `plan/` and `state/` (learning plan and session notes), `resumes/` (master and version index) and `jobs/<job>/` (one folder per posting).

## Workspace

All personal files live in the user's workspace, never inside the plugin folder. Find it in this order:
1. A path the user names.
2. `./job-hunt-workspace/` in the current directory.
3. If neither exists, run the `writepitch-onboard` skill, which creates it from `WRITEPITCH_ROOT/templates/`.

Read `config.md` in the workspace for the user's settings (reviewer weights, target score, round limits, whether to delete closed JDs).

Workspace map (created by onboarding):

```
job-hunt-workspace/
  config.md
  profile/search_profile.md
  facts/experience_facts.md  facts/stories.md  facts/gaps.md
  rules/wording_rules.md     rules/style_rules.md
  resumes/master.md          resumes/resume_index.md
  jobs/<company>-<role>/     JD_VERBATIM.md  panel.md  outline.md  resume_v1.md ...  reviews/
  tracker/application_tracker.md  tracker/closed_ledger.md
  scout/scout_seen.md        scout/target_companies.md
  network/contacts.md        network/connections.csv (optional, your export)
  network/map.md             network/company_aliases.md
  interview/story_bank.md    interview/cue_cards.md  interview/rehearsal_script.md
  plan/learning_plan.md      state/session_state.md
  profile/keyword_bank.md    profile/profile_recommendations.md
  profile/public_profile.md  profile/recruiter_searches.md  profile/recruiter_search_report.md
```

Start every session by reading `state/session_state.md`, and rewrite it at milestones (see `writepitch-plan`).

## Non-negotiable rules

1. **Facts first.** Every claim traces to `facts/`. If a number or scope is missing, ask. Never invent, round up or estimate a number.
2. **Wording rules win.** Before writing anything, re-read `rules/wording_rules.md`. If the user's fact and a wording rule conflict, the rule decides how it is said.
3. **Outline before writing.** No tailored resume is written until the user approves an outline.
4. **Verbatim JD.** Every per-job step works from the full posting saved word for word in `jobs/<job>/JD_VERBATIM.md`. A summary never stands in for it.
5. **Blind reviewers.** Each reviewer is a fresh subagent that never saw how the resume was built or what other reviewers said.
6. **Status changes only on the user's word.** Never mark anything applied, sent or rejected unless the user says so. Never apply, create accounts or send messages for the user.
7. **No placeholders in final files.** A draft may show `[number?]` to the user. A final file never does.
8. **Be constructive and critical.** The goal is a resume that gets through the ATS, the recruiter and every interviewer. Say plainly when a role is a stretch and why. Do not flatter.
9. **Privacy.** The user's files stay in their workspace. Never copy them into the plugin folder, a public repo or a message to a third party.

## Which skill to run

| The user wants to | Skill |
|---|---|
| Start, or set up their profile | `writepitch-onboard` |
| Add, fix or challenge facts and stories | `writepitch-facts` |
| Save a job posting and see who will judge them | `writepitch-jd` |
| See how they would pitch for a job | `writepitch-outline` |
| Get the tailored resume written | `writepitch-build` |
| Have the resume reviewed, or say they intend to apply | `writepitch-review` |
| Find new roles | `writepitch-scout` |
| Find the hiring manager, recruiters, search firms or their own connections; map their network across target companies; draft a note | `writepitch-outreach` |
| See or change application status | `writepitch-track` |
| Know what to do today, reminders, follow-ups due, a weekly review, a learning plan | `writepitch-plan` |
| Prepare for a screen or interview, practise stories | `writepitch-interview` |
| Improve their LinkedIn or public profile, test whether recruiters would find it, keywords, a cover note | `writepitch-profile` |
| Understand how WritePitch works | `writepitch-explain` |

How the user calls a skill in each tool:

| Tool | Example |
|---|---|
| Claude Code | `/writepitch:jd` (commands) or `/writepitch:writepitch-jd` (skill) |
| Gemini CLI | `/writepitch:jd` |
| Codex | `$writepitch-jd`, or just describe the task |
| Antigravity | `/writepitch-jd`, or just describe the task |

Any skill may also be picked automatically when the user's request matches its description. When you suggest a next step, name it the way the user's tool expects.

## Reviewer agents in each tool

The reviewer prompts live once, in `WRITEPITCH_ROOT/agents/`. Each file has a `name` and `description` and its body is the reviewer's instructions.
- **Claude Code, Gemini CLI and Antigravity** load them as subagents from the plugin or extension.
- **Codex** does not load agents from plugins. Start each reviewer as a separate subagent and give it the body of its agent file as its instructions, plus its inputs. If the user ran `python3 WRITEPITCH_ROOT/scripts/install_codex_agents.py`, the same reviewers exist as Codex custom agents named the same way.
- **No subagents available:** run each reviewer as a separate pass in which you read only that reviewer's inputs, and tell the user the panel was not fully blind.

References used across skills:
- `WRITEPITCH_ROOT/skills/writepitch/references/personas.md` (how reviewer personas are derived)
- `WRITEPITCH_ROOT/skills/writepitch/references/rubrics.md` (scores, weights, tags, stop rules)
- `WRITEPITCH_ROOT/skills/writepitch/references/resume_standard.md` (structure and ATS rules)
- `WRITEPITCH_ROOT/skills/writepitch/references/challenge_questions.md` (how to push back on facts)
