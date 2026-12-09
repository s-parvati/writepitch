# Architecture

WritePitch separates what is true about you from how it is said, and separates writing from judging.

## Layers

| Layer | Holds | Why it is separate |
|---|---|---|
| Facts (`facts/experience_facts.md`) | Atomic, dated claims per role, each CONFIRMED or RECONCILE | One place to correct a number; every output inherits the fix |
| Experiences (`facts/stories.md`) | Stories in your words | Interviews and summaries need narrative, which facts alone do not give |
| Wording rules (`rules/wording_rules.md`) | Personal lines you must not cross, with reasons | Stops the drift from "supported" to "led" across many drafts |
| Style rules (`rules/style_rules.md`) | Banned words, rhythm, grounding | Keeps writing plain and human; checked by a script |
| Review panel (`jobs/<job>/panel.md` + agents) | Personas derived from the role and JD, with weights | The resume is judged by the people who will actually read it |

## Per-job pipeline

1. **Capture** the full JD verbatim. Summaries never stand in for it, and reviewers get it unedited.
2. **Panel.** Place the role on a ladder (engineering IC, engineering management, product, data, design, or a generic fallback), derive the recruiter, hiring manager, panel interviewer and skip-level personas, adjust for the JD's "reports to" line, company stage and industry, and show the user. See `skills/writepitch/references/personas.md`.
3. **Outline** with requirements, facts, gaps, cuts, positioning and an honest fit score. The user approves.
4. **Write** from the master resume, as a new version. **Self-verify**: fact trace, wording rules, parse, keywords, style scan.
5. **Review** with blind subagents in parallel. Only the fact auditor sees the facts, and it does not see the JD.
6. **Reconcile** into one tagged table, compute the weighted readiness score, check the gates, compare with the last round, and iterate until a stop rule fires. See `skills/writepitch/references/rubrics.md`.
7. **Deliver** Markdown, plus DOCX or PDF if asked; log the version; update the tracker.

## Why blind reviewers

A reviewer that watched the resume being built grades the intent, not the page. Each reviewer here is a fresh subagent with only the page, the JD, its persona card and a short list of standing facts. Reviewers do not see each other's reports, which avoids anchoring. Run-to-run noise is real (up to about one point per reviewer), so differences under 0.3 in the readiness score are treated as ties, and a three-run mean is available for the final check.

## Operations

- **Tracker** (`tracker/application_tracker.md`) is the only source of status. States change only on the user's word.
- **Closed ledger** keeps one line per closed role; the saved JD is deleted after.
- **Scout** reads the profile, tracker and seen log, searches company careers pages and ATS boards (or the user's own job sites in browser mode), reports only roles verified on the company's own site, and adds strong ones to the tracker as TARGET.
- **Resume index** logs every version, what changed from the master (each change tagged FACT or SAID), its scores and whether it was sent. Reviewer prompts are frozen within a job so scores compare across rounds.
- **Scout** also searches job boards (LinkedIn, Indeed, Wellfound, Built In, niche and executive boards) and, for roles rated 7 or more, notes the warmest visible path.
- **Outreach** (`network/contacts.md`) finds the likely hiring manager (title from the panel), named recruiters, search firms and peers through public business sources, matches the company against the user's own connections export (`network/connections.csv`) and past employers, ranks warm paths, and drafts notes the user sends. Contact details are labelled PUBLISHED, PATTERN GUESS, USER LIST or NONE FOUND. A `firms` mode runs a search-firm round; a `network` mode lists people to reconnect with. A `map` mode runs `scripts/network_map.py` locally to match the connections export against every target company, past employer and other frequent employer, writing a heat score per company, best contacts and a weekly reconnect plan to `network/map.md`. `network/company_aliases.md` handles renames and wrong matches.
- **Plan** reads every file and gives one short list: due today, ready to send, unconfirmed, the best next move per role, facts that would raise scores, pipeline health, and a step from the learning plan. It sets follow-up dates and can run every morning, alone or after the scout. `state/session_state.md` holds working notes so any session resumes cleanly.
- **Interview** turns facts and stories into a story bank (pitch, question map, stats ledger), cue cards, a rehearsal script, per-round prep for a company, mock practice that marks each answer, and a debrief that feeds the tracker and contacts.
- **Profile** checks a LinkedIn or other public profile against the facts, keeps a keyword bank of backed and unbacked terms, and drafts cover notes. Its `search` mode writes likely recruiter searches to `profile/recruiter_searches.md` and runs `scripts/recruiter_search.py`, which scores the pasted profile field by field (headline, current title, open-to-work and skills count most) and suggests only backed fixes.

## The daily loop

Scout (new verified roles) → Plan (what to do today) → the user acts (applies, sends, interviews) and says so → Track and Outreach record it and set follow-ups → next morning's plan picks them up. WritePitch never takes the acting step itself.

## Repo layout

One repo serves four tools and the Gemini app. The skills and reviewer agents are shared; each tool reads its own manifest.

```
.claude-plugin/          Claude Code: plugin.json, marketplace.json
plugin.json              Codex: plugin manifest
.agents/plugins/         Codex: marketplace.json
gemini-extension.json    Gemini CLI: extension manifest
GEMINI.md                Gemini CLI: always-loaded context
.antigravity-plugin/     Antigravity: plugin.json (takes precedence over the Codex root plugin.json)
rules/AGENTS.md          Antigravity: always-on rules
gemini-app/SKILL.md      Gemini web and Mac app: the lite skill's main file
dist/gemini-app/         Gemini app: the built skill pack and zip (scripts/build_gemini_app_pack.py)
skills/                  writepitch (core rules + references) and writepitch-onboard, -facts, -jd, -outline, -build, -review, -scout, -outreach, -track, -plan, -interview, -profile, -explain
agents/                  reviewer subagents (Claude Code and Gemini CLI load these directly; Codex gets them via the review skill or scripts/install_codex_agents.py)
commands/                Claude Code slash commands (*.md); commands/writepitch/*.toml for Gemini CLI
templates/               workspace files copied on onboarding; _job/ holds per-job templates
scripts/                 style_scan.py, render_resume.py, install_codex_agents.py, network_map.py, recruiter_search.py
tests/                   unit tests for the scripts, run against the fictional example
examples/                a fictional workspace
docs/                    this file, PRIVACY.md, CUSTOMIZING.md, images/
```

Skills refer to bundled files as `WRITEPITCH_ROOT/...`, defined at the top of each skill as the folder two levels above it, so the same text works in every tool.
