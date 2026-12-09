# WritePitch workflows

One section per task. Run the section the user asks for. The first section is the shared core: the layers, the workspace map and the rules every workflow follows.


## core

WritePitch runs a job search on one rule: **nothing goes on a resume, cover note, message or fit rating unless it traces to a fact the user confirmed.** The resume is an output. The user's fact files are the source of truth.

Read this file before any other WritePitch skill does real work.

### The four layers

| Layer | Purpose | Files in the user's workspace |
|---|---|---|
| Facts | Dated, confirmed claims per role: title, dates, scope, numbers, tools, domain. Each is CONFIRMED or RECONCILE. RECONCILE items are open questions and are never used until the user answers. | `facts/experience_facts.md`, `facts/gaps.md` |
| Experiences | The stories behind the facts, in the user's own words, for summaries, outreach and interviews. | `facts/stories.md` |
| Do's and don'ts | Wording rules (personal: what the user may and may not claim) and style rules (shared: banned words, bullet shape, rhythm). | `rules/wording_rules.md`, `rules/style_rules.md` |
| Weighted reviewers | A blind panel whose personas are derived from the target role and the JD, plus a fact auditor that alone sees the fact files. | defined per job in `jobs/<job>/panel.md`; weights in `config.md` |

Around them: `profile/` (targets, preferences, keyword bank, profile advice), `tracker/` (applications and the closed ledger), `scout/` (seen log and target companies), `network/` (contacts and your connections export), `interview/` (story bank and practice), `plan/` and `state/` (learning plan and session notes), `resumes/` (master and version index) and `jobs/<job>/` (one folder per posting).

### Workspace

All personal files live in the user's workspace, never inside the plugin folder. Find it in this order:
1. A path the user names.
2. `./job-hunt-workspace/` in the current directory.
3. If neither exists, run the `writepitch-onboard` skill, which creates it from `templates.md`.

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

### Non-negotiable rules

1. **Facts first.** Every claim traces to `facts/`. If a number or scope is missing, ask. Never invent, round up or estimate a number.
2. **Wording rules win.** Before writing anything, re-read `rules/wording_rules.md`. If the user's fact and a wording rule conflict, the rule decides how it is said.
3. **Outline before writing.** No tailored resume is written until the user approves an outline.
4. **Verbatim JD.** Every per-job step works from the full posting saved word for word in `jobs/<job>/JD_VERBATIM.md`. A summary never stands in for it.
5. **Blind reviewers.** Each reviewer is a fresh subagent that never saw how the resume was built or what other reviewers said.
6. **Status changes only on the user's word.** Never mark anything applied, sent or rejected unless the user says so. Never apply, create accounts or send messages for the user.
7. **No placeholders in final files.** A draft may show `[number?]` to the user. A final file never does.
8. **Be constructive and critical.** The goal is a resume that gets through the ATS, the recruiter and every interviewer. Say plainly when a role is a stretch and why. Do not flatter.
9. **Privacy.** The user's files stay in their workspace. Never copy them into the plugin folder, a public repo or a message to a third party.


## onboard

_When to use: First-run setup for a WritePitch job hunt. Creates the private workspace, asks for target titles, target profile, industries, location and preferences, ingests a base resume and builds a fact base the user has challenged. Use when the user is new to WritePitch, says "get started", or no workspace exists._

## Onboard a new user

Ask in small groups of two to five questions, never one long form. Use a multiple-choice question tool when one is available. After each group, write the answers to the right file and read back a one-line summary. The user can stop at any step and resume later; the files hold the state.

### 1. Workspace

- Use the path in `$ARGUMENTS` if given, else propose `./job-hunt-workspace/`.
- Copy every file from `templates.md` into it, keeping the folder structure in the map in the core skill, except the `_job/` folder (per-job templates used later by the `jd`, `outline` and `review` skills). Create an empty `jobs/` folder. Do not overwrite existing files.
- If the folder is inside a git repository, check `.gitignore`. If the workspace is not ignored, warn the user and offer to add it. Their facts should never be committed to a public repo.

### 2. What they are looking for → `profile/search_profile.md`

- Target titles, and acceptable adjacent titles.
- Function and level. If they are unsure, read their resume first (step 4), then propose two or three target profiles with a one-line reason each and let them pick. Example: "Staff backend engineer at a fintech", "Engineering manager, platform", "Senior engineer moving into ML infrastructure".
- Seniority floor and what would be a step down.

### 3. Where and how → `profile/search_profile.md`

- Industries and domains: rate up, rate down, avoid.
- Company stage and size (startup, growth, enterprise, public sector), and companies to include or avoid.
- Location, onsite, hybrid or remote, relocation (default no), travel tolerance.
- Work authorization and any sponsorship need. Treat it as a hard filter for scouting.
- Compensation floor and target, and what is negotiable.
- Timeline, current employment status, deal-breakers (pace, culture, on-call).
- Known gaps they already worry about.

### 4. Raw material

Ask for a base resume (PDF, DOCX or pasted text) and anything else: LinkedIn text, performance reviews, project notes, portfolio links. Messy is fine. To read a PDF use `pdftotext -layout`; for DOCX use `pandoc -t plain`.

Optional, and helpful for outreach: ask for an export of their professional connections (for example, LinkedIn: Settings, Data privacy, Get a copy of your data, Connections). Save it as `network/connections.csv`. Explain that it stays in their workspace and is used only to find warm paths into companies they target. Also ask for former managers and colleagues they would happily contact. Once the target companies exist (scout setup), build the network map (`writepitch-outreach map`).

### 5. Extract facts → `facts/experience_facts.md`

Follow the `writepitch-facts` skill: pull every claim into the fact file by role, mark each CONFIRMED (clearly stated in a source the user gave or by the user) or RECONCILE (ambiguous, inconsistent between sources, or a number with no baseline). List every claim with no number, scope or outcome. Flag date or title mismatches between sources.

### 6. Challenge round

Use `references-challenge_questions.md`. Go role by role, most recent first. Record answers as facts and the distinctions as wording rules in `rules/wording_rules.md`. Collect stories the user tells in `facts/stories.md`, in their words. Repeat until the user says stop. Tell them they can continue any time with `writepitch-facts`.

### 7. Honest gaps → `facts/gaps.md`

List what their target roles usually ask for that the facts do not show. Every fit score uses this list.

### 8. Master resume → `resumes/master.md`

Build a neutral master from the fact base, following `references-resume_standard.md` and `rules/style_rules.md`. Show it in chat. Every tailored resume starts from this file. Record it as `master-v1` in `resumes/resume_index.md`.

### 9. The tour

Run the `writepitch-explain` skill in short form, then offer the next steps:
1. Paste a job link or text to see who will judge you and how you would pitch (`writepitch-jd`).
2. Set up scouting, on demand or daily, with web search or through their own browser on the job sites they use (`writepitch-scout setup`).
3. Get a daily plan with reminders and follow-ups, on demand or scheduled each morning, optionally after the scout (`writepitch-plan remind`).
4. Find the people around a role and the warmest way in, or start a search-firm round (`writepitch-outreach`).
5. Review their LinkedIn or other public profile against the facts (`writepitch-profile`).
6. Build their interview story bank (`writepitch-interview bank`).
7. Keep building facts (`writepitch-facts`).

Write `state/session_state.md` with what was set up and what is open.


## facts

_When to use: Add, correct, challenge and reconcile the user's career facts, stories and wording rules in their WritePitch workspace. Use when the user shares new experience, a number, a correction, a story, or asks to strengthen their fact base or close gaps._

## Build and challenge the fact base

### Fact format (`facts/experience_facts.md`)

One section per role, most recent first:

```
### <Employer>, <Title> (<Mon YYYY> – <Mon YYYY>)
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

### Working session

1. Read the fact file, wording rules and gaps. If `$ARGUMENTS` names a role or topic, start there.
2. List the weakest claims: no number, no scope, no outcome, no date, or RECONCILE.
3. Ask three to five questions at a time from `references-challenge_questions.md`. Push back where a claim would not survive an interview, and say why.
4. Write answers back immediately. Add new distinctions to `rules/wording_rules.md` with the reason. Add stories to `facts/stories.md` in the user's words (situation, what they did, result, what they learned).
5. Update `facts/gaps.md`: close gaps the new facts cover, add new ones.
6. End with: facts added or changed, RECONCILE items still open, and which tracked jobs or resume versions the change affects (check `tracker/application_tracker.md`).

### Stories (`facts/stories.md`)

Keep five core stories that cover most interviews: a build from scratch, a turnaround or modernization, a hard people decision, a conflict with a senior stakeholder, and a failure with what changed after. Each story: a two-minute version and a one-line cue. Mark which facts each story rests on. Never add a detail the user did not give.


## jd

_When to use: Save a job posting verbatim into the WritePitch workspace, check it is live on the company's own site, add it to the tracker, and derive the review panel (hiring manager, recruiter, interviewers) for that role, shown to the user as persona cards. Use when the user pastes a job link or job description text._

## Capture a job and define who will judge it

Read the WritePitch skill's rules and `references-personas.md` first.

### 1. Capture the full posting

- Fetch the URL in `$ARGUMENTS`, or take the pasted text.
- Prefer the company's own careers page or its ATS (Greenhouse, Lever, Ashby, Workday, SmartRecruiters). If the link is an aggregator, look for the official posting and say which one you used.
- If the page cannot be read (JavaScript-only, blocked), try a browser tool if one is available. Otherwise ask the user to paste the full text. **Never proceed on a summary.**
- Save the whole posting word for word to `jobs/<company>-<role-slug>/JD_VERBATIM.md` using the `_job/JD_VERBATIM.md` section of `templates.md`: overview, responsibilities, requirements, preferred, pay, location, benefits, EEO text and any application questions. Header: URL, date captured, how captured, whether verified on the official site.
- Postings get taken down. Save it today even if the user has not decided.

### 2. Quick fit read

From the facts and `facts/gaps.md`, give a one-paragraph honest fit: score 1 to 10, the two strongest matches, the main gap, and any hard filter (location, authorization, level) that fails.

### 3. Build the panel → `jobs/<job>/panel.md`

Follow `personas.md`: place the role on a ladder, fill the panel, adjust for the JD's "reports to" line, company stage and industry, and write a persona card for each reviewer with its weight, using the `_job/panel.md` section of `templates.md`. End with the hardest audience for this candidate and why.

Show the panel to the user in a compact form:

```
Who you are pitching to (Director of Engineering, Series C fintech)
1. ATS (Greenhouse) — needs: "distributed systems", "PCI", "people management". Weight 15%.
2. Recruiter, senior in-house — first look: title level and team size. Instant no: no managers of managers. Weight 25%.
3. Hiring manager: VP Engineering (JD: "reports to VP Eng") — must see: 3+ teams delivered, hiring at pace, incident ownership. Weight 35%.
4. Panel: Director of Product — checks roadmap trade-offs and partnership. Weight 10%.
5. Skip-level: CTO — checks judgement and budget. Weight 15%.
+ Level calibration (Sr Manager / Director / Sr Director) and the fact auditor.
Hardest audience: the VP, because ...
```

Ask: "Does this match who you think will read it? Correct anything you know." If the user does not reply, proceed with it.

### 4. Track it

Add a row to `tracker/application_tracker.md` in state TARGET (or the state the user names) with the official link, fit score and the JD file name. Never mark it applied.

### 5. Next step

Offer `writepitch-outline` for this job.


## outline

_When to use: Produce the one-page outline for a tailored resume (JD requirements quoted, the facts that answer each, gaps, cuts, positioning, honest fit score and likely objection) and wait for the user's approval. Use before any tailored resume is written._

## Outline first, then wait

If there is no verbatim JD, stop and run the `writepitch-jd` skill.

### Pre-write audit

List every master claim with no number, scope or outcome that matters for this JD, and any date or title inconsistency. Ask for what is missing.

### The outline (show in chat and save to `jobs/<job>/outline.md` using the `_job/outline.md` section of `templates.md`)

1. **Requirements.** Each JD requirement in the JD's own words, the fact or facts that answer it, and a strength: STRONG, PARTIAL, WEAK, MISSING.
2. **Gaps.** What the JD asks for that the facts do not show. For each, the specific fact that would close it, as a question to the user.
3. **Positioning.** The headline and summary angle, the three to five achievements to lead with, section order, and which panel persona each lead achievement is aimed at.
4. **Changes from the master.** Additions, rewordings, cuts (name the bullets), and why.
5. **Keywords.** Required and preferred JD terms that are true and will appear; terms that are not true and will not.
6. **Fit.** Honest score 1 to 10, the hardest panel persona's most likely objection, and how the resume answers it (or that it cannot).
7. **Length budget** per `resume_standard.md`.

### Check the outline before showing it

- Every claim traces to a CONFIRMED fact. No RECONCILE items.
- No wording-rule violation.
- Titles, dates and employers match the fact file.

### Wait

Ask the user to approve or correct. Do not write the resume until they approve. If they supply new facts, add them through the `writepitch-facts` skill first, then update the outline.


## build

_When to use: Write the tailored resume from an approved outline as a versioned markdown file, self-verify it (fact trace, parse, keywords, style scan) and optionally render DOCX or PDF. Use after the user approves an outline, or to produce a new version after a review round._

## Write, verify, version

Read the WritePitch skill's rules, `references-resume_standard.md`, `rules/wording_rules.md` and `rules/style_rules.md` first.

Only build from an outline the user approved (`jobs/<job>/outline.md`). If none exists, run the `writepitch-outline` skill.

### 1. Write

- Start from `resumes/master.md`, not from another tailored resume. Stay close to master wording; every change is listed in the outline.
- Write markdown that renders cleanly: `#` name, a contact line, `##` section headings, `###` role lines (`Title | Employer | Location`, then dates on the next line), `-` bullets. No tables, no images, no HTML.
- Save as the next version: `jobs/<job>/resume_v<N>.md`. Never overwrite an earlier version.
- Tag every change from the previous version FACT (with its fact source) or SAID (the user's statement, with the date). A change you cannot trace is reverted and raised with the user.
- Keywords come from `profile/keyword_bank.md` and the JD; use only terms marked backed.
- A cover note, if wanted, is written with `writepitch-profile cover <job>`.

### 2. Self-verify (always, before showing)

Run the checklist in `resume_standard.md`:
1. Fact trace: list every number and claim with the fact it rests on. Anything without one is removed or raised with the user.
2. Wording rules.
3. Parse check on the text.
4. Keyword coverage against `JD_VERBATIM.md`, with what is missing and why.
5. Style: the style_scan script (in this app, do the manual equivalent described in the skill). Fix every hit. Then reread for "what still sounds like AI?" and read it aloud in your head. Report what the scan found and what you changed.
6. No placeholders in a final file.

### 3. Version log

Append a row to `resumes/resume_index.md`: job, version, date, based on (master version), changes from the master, status (DRAFT, REVIEWED, SENT). Update the tracker row's resume column.

### 4. Show and offer

Show the resume in chat with the self-verify summary. Then offer:
- Rendering to DOCX or PDF (the render_resume script (in this app, do the manual equivalent described in the skill)). The file name follows `resume_standard.md`. After rendering a PDF, extract its text and confirm the page count and reading order.
- The blind review panel (`writepitch-review`), which runs automatically when the user says they intend to apply.

If `$ARGUMENTS` already asks for a format, render without asking.


## review

_When to use: Run the blind, weighted review panel on a tailored resume (ATS, recruiter, hiring manager, panel interviewer, skip-level and level calibration, each a fresh subagent with a persona derived from the role and JD) plus a separate fact audit, reconcile the findings, and iterate until the stop rules are met. Use when the user asks for a review or says they intend to apply._

## Blind panel review and iterative refinement

Read the WritePitch skill's rules, `references-personas.md` and `references-rubrics.md` first.

Be constructive and critical. The goal is a resume that gets the user an interview through every screen, not a high score.

### 0. Inputs

- The resume version (latest `jobs/<job>/resume_v<N>.md` unless named). If a rendered PDF or DOCX exists, the ATS reviewer gets its extracted text, not the markdown.
- `jobs/<job>/JD_VERBATIM.md`, unedited.
- `jobs/<job>/panel.md`. If it is missing, build it now with the `writepitch-jd` skill's step 3 and show it to the user first.
- **Standing facts** for reviewers: a short list in `jobs/<job>/standing_facts.md` (create from the `_job/standing_facts.md` section of `templates.md`) of decided items reviewers must not spend findings on, such as "the candidate is targeting this level without holding the title" or "a known gap the user has accepted". Keep it short. Never put advocacy in it.

### 1. Run the panel in parallel, blind

Launch one fresh subagent per reviewer, all at once, using the reviewer agents in `reviewers.md` (see "Reviewer agents in each tool" in the core skill for how to start them in Claude Code, Gemini CLI and Codex). The user asking for a review is the request to start subagents.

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

### 2. Reconcile

Follow `rubrics.md`:
1. Compute the readiness score with the weights in `config.md` (or the defaults), and check both gates.
2. Cluster findings, rank by screening stage, and show where reviewers agree and disagree, with your call on each disagreement.
3. One table: finding, tag, stages affected, raised by, proposed fix.
4. Separate the fixes into: **do now** (safe tags, no new facts needed), **your call** (trade-offs), **needs a fact from you** (MISSING_EVIDENCE, as direct questions), **not fixable** and **interview only**.
5. Compare with the previous round, if any: score change per reviewer, regressions, and whether the change is inside the noise band.

Save the reconciliation to `jobs/<job>/reviews/v<N>/summary.md` and log the round in `resumes/resume_index.md`.

### 3. Report to the user

Lead with the readiness score, the gates, and the one thing most likely to get the resume rejected, then the grouped fixes and the questions. Keep it brief; the full reports are in the files.

### 4. Iterate

With the user's go-ahead (or automatically for "do now" fixes if the user has said to iterate), apply fixes that the facts support, write `resume_v<N+1>.md` through the `writepitch-build` skill, and run a fresh round. Apply the stop rules in `rubrics.md` and say which one ended the loop. Never change a claim to please a reviewer unless the facts back it.

### 5. Apply stage

When the user says they intend to apply, also:
- draft answers to the posting's application questions from the facts;
- name the remaining gaps and the likely interview objection with a suggested answer from `facts/stories.md`;
- update the tracker row to RESUME READY with the version. Mark APPLIED only when the user says they applied.


## scout

_When to use: Find new job postings that match the user's WritePitch search profile, verify each on the company's own careers page or ATS, rate fit against the fact base, log what was seen and add strong matches to the tracker. Runs on demand, can be set up to run daily, and can use a browser tool on job sites the user is signed into. Use when the user asks for new roles or a job digest._

## Scout verified roles

### Setup (`writepitch-scout setup`)

Ask, in one short group:
1. **How to search.**
   - *Web mode:* web search and fetch only. Works anywhere.
   - *Browser mode:* uses a browser tool connected to the user's own browser (for example the Claude in Chrome extension, or a browser MCP server in Codex or Gemini CLI), so the scout can open job sites the user is signed into (LinkedIn, niche boards, alumni boards) and their saved searches. On the first run, the user shows it which saved searches or alerts matter; record those URLs in `scout/target_companies.md` under "Saved searches".
2. **How often.** On demand, or daily. For daily, use the scheduled-task feature of the user's tool if it has one (for example scheduled tasks in Claude, or a cron job that runs the CLI non-interactively, such as `claude -p`, `gemini -p` or `codex exec`), with the prompt "Run the writepitch-scout skill for the workspace at <path> and give me the digest." If none is available, the user runs the scout each morning.
3. **Seed companies.** Ask for 10 to 30 companies they would like to work for, and add similar ones from their industries and stage preferences. Write them to `scout/target_companies.md` with the careers page or ATS board URL for each.

### Each run

1. **Load state.** Read `profile/search_profile.md`, `tracker/application_tracker.md`, `tracker/closed_ledger.md`, `scout/scout_seen.md`, `scout/target_companies.md` and `facts/gaps.md`. Never report as new anything already tracked, seen, closed or excluded.
2. **Search two ways.**
   - *Company first:* check a rotating slice of the target companies' careers pages or ATS boards (Greenhouse, Lever, Ashby, Workday, SmartRecruiters) for matching titles.
   - *Board queries:* searches such as `site:boards.greenhouse.io "<title>" <location or remote>`, the same for Lever, Ashby and Workday, then general boards (for example LinkedIn Jobs, Indeed, Wellfound, Built In, Dice, Welcome to the Jungle, the monthly Hacker News "Who is hiring" thread, and niche boards for the user's field; for director level and above, executive boards and search-firm listings). Read only what each site shows to the public or to the user's own signed-in browser, and respect each site's terms. In browser mode, open the user's saved searches in a new tab.
3. **Verify before rating.** A role is VERIFIED only if it is on the company's own careers page or ATS, shows a live apply button or a posted date within about 60 days, and passes the user's location, authorization and level filters. Aggregator-only or unreadable postings are UNVERIFIED: list them on one line, never rate them.
4. **Rate fit** 1 to 10 against the facts and gaps: 8 to 10 strong on level, domain and requirements; 6 to 7 good with named gaps; 4 to 5 stretch; below 4 omit. Give one line on why and the main gap. Note company health signals you can find (stage, size, recent layoffs or leadership churn) and label them as public news.
5. **Update files.** Append every role reviewed to `scout/scout_seen.md` (date, company, title, link, VERIFIED or not, fit). Add verified roles rated 6 or more to the tracker as TARGET with the official link. Add newly found companies to `scout/target_companies.md`, and if any were added and `network/connections.csv` exists, rerun the network_map script (in this app, do the manual equivalent described in the skill) so the map stays current.
6. **Digest.** Start with one line ("3 new verified roles; 1 strong match"). Then follow-ups and reminders due (the `writepitch-plan` list, short form). Then each new role, best first: title, company, location, link, fit, why and main gap. For each role rated 7 or more, add one line on the warmest path you can see (the company's row in `network/map.md`, a recruiter named on the posting) and suggest `writepitch-outreach`. Then the unverified line. End with what was searched and any site that blocked access.

### Limits

- Never apply, create accounts, message anyone or mark anything applied.
- If a site blocks automated access, do not work around it; use another source and say so.
- In browser mode, work in a new tab, read pages as text, and stop and ask if a login or captcha appears.


## outreach

_When to use: Find the people around a job the user is pursuing (likely hiring manager, named recruiters, search firms, peers and the user's own connections), rank the warmest paths in, and draft short notes the user sends themselves. Uses public business sources and the user's own connections export only. Use when the user asks who to contact about a role, wants a referral, or wants an outreach note._

## Find people and warm paths for a job

### Inputs

- `jobs/<job>/JD_VERBATIM.md` and `jobs/<job>/panel.md` (the hiring manager persona tells you which title to look for).
- `network/connections.csv` if the user supplied one (see "Your connections").
- `network/contacts.md` (people already found, so you never repeat a search or a note).
- `facts/experience_facts.md`, `facts/stories.md`, `rules/wording_rules.md`, `rules/style_rules.md` for any draft.
- `tracker/application_tracker.md` for the role's state.

If the job has no folder yet, ask for the posting and run `writepitch-jd` first.

### Ground rules

1. **Public business sources only.** Company team and leadership pages, engineering blogs and talks, press releases, conference speaker lists, the posting itself (some name the recruiter or hiring manager), public professional profiles found by web search, and public search-firm pages.
2. **Never use** data brokers, people-search sites, contact-enrichment tools or anything that sells personal data. Never look up personal emails, home addresses, phone numbers or family details. Never test an address by sending mail to it.
3. **Never log in, create accounts, send, connect, follow or message anyone.** The user sends every note. In browser mode, read only pages the user has open or asks you to open, one at a time, in a new tab. No bulk scraping. Stop if a site's terms, a login wall or a captcha get in the way.
4. **Label every contact detail:**
   - `PUBLISHED`: the person or company published it. Give the source URL.
   - `PATTERN GUESS`: a work email guessed from a published company pattern. Say what the pattern is based on, mark it unverified, and suggest a profile message first.
   - `NONE FOUND`: say so. Do not guess a name.
   - `USER LIST`: from a list the user supplied (see `firms`).
5. **Every claim about a person is a guess until confirmed.** Write "likely hiring manager" unless the posting or the company names them. Never assert someone's role from a stale page; give the page date when you can.
6. **Drafts follow the facts and the style rules.** One or two confirmed facts that match the role, one clear ask, under 100 words for a note and under 300 characters for a connection request. Run the style_scan script (in this app, do the manual equivalent described in the skill) on each draft and fix what it flags.

### Steps

1. **Who decides.** From `panel.md`, name the hiring manager's likely title and team. Search for people who hold it now (team pages, blog bylines, talks, public profiles). List up to three candidates with the evidence for each and how sure you are.
2. **Who screens.** Look for a recruiter named on the posting, the company's recruiting team for that function, and any retained search firm (common for director and above). Note the firm's practice area and the public contact route.
3. **Who knows you.** Match the company, and the hiring manager candidates, against the user's connections and against `facts/experience_facts.md` (former employers, schools). Mark each match as a 1st-degree connection, a former colleague (overlapping employer and years), a shared school, or a shared community. If the user has browser mode, they can open the company's people page filtered to their network and you read it; otherwise ask them to check "mutual connections" and tell you.
4. **Rank the paths.** Best first:
   1. A 1st-degree connection or former colleague who works there now, ideally on or near the team (ask for a referral or an intro).
   2. A 1st-degree connection who knows the hiring manager (ask for an intro).
   3. The hiring manager directly, with a short note tied to the role.
   4. The named recruiter or the search firm.
   5. Peers on the team (ask about the work, not for a job).
   Applying with no contact is still a path; say when it is the only one.
5. **Draft.** For the top two or three paths, draft the note in the user's voice: why them, one or two facts that match the posting, one ask. Offer a referral version (what the friend can forward: three lines about the user and the job link). Warn that a paid InMail or a cold email is usually one shot, so it goes to the best target, not to everyone.
6. **Time it.** Default: reach the warm path before applying when a referral is likely; otherwise apply and reach the hiring manager within two days. Follow up once after 5 to 7 business days, then stop.
7. **Record.** Add each person to `network/contacts.md` (date, company, job, name, title, path type, source URL, contact label, status `FOUND`). Add a line to the job's row in the tracker under contacts. Set status `DRAFTED` when a draft exists.

### Modes

- **job <job> (default):** the steps above, for one posting.
- **firms:** a search-firm and recruiter round not tied to a posting, useful for senior roles where many searches are retained. Find firms with a practice that matches the user's function, level, industry and location from the firms' own public pages (practice area, partner bios, location). Pick one named person per firm. Draft one short email per person (who the user is in two lines, two or three confirmed facts, the roles and locations they want, an attached resume version), each sent separately, never as a group. Record them in `network/contacts.md` with path type SEARCH FIRM and a follow-up date 10 days out. If the user supplies a contact list they licensed or exported themselves, label those details `USER LIST` and do not re-verify them through other tools.
- **map:** the network map across every target company, built before any role opens (see "Network map" below).
- **network:** people to reconnect with who are not tied to a posting: former managers, former colleagues now at target companies, and people at companies on `scout/target_companies.md`. Suggest a short catch-up note with no ask in the first line.

### Network map (`map`)

1. Check that `network/connections.csv` exists and is less than about three months old; if not, ask for a fresh export (see "Your connections"). Make sure `scout/target_companies.md` lists the companies the user wants.
2. Run the network_map script (in this app, do the manual equivalent described in the skill) (engineering, product, data or design). It runs locally, makes no network calls and writes `network/map.md`: a heat score per target company, the best people to reconnect with and why, people at past employers, companies where the user knows several people but which are not on the target list, and partial name matches to confirm.
3. Read the map with the user. Confirm or reject the partial matches by adding lines to `network/company_aliases.md`, then rerun. Offer to add the "not on your target list" companies to `scout/target_companies.md` if they fit the profile.
4. **Weekly reconnect plan.** Pick about five people a week, best first: leaders in the user's function at the warmest companies, then recruiters, then engineers and managers, then former colleagues who can introduce. For each, draft a low-ask catch-up note: a real reason to get in touch (shared history, something they published), one line on what the user is doing now, and no job request in the first message. Long-dormant connections (two or more years) get a warmer, more personal opening. Record them in `network/contacts.md` with path type CONNECTION and status DRAFTED, with a target send date. The daily plan picks them up.
5. **Second degree.** The export lists only first-degree connections. For cold companies, ask the user who might know someone there, or, in browser mode, read the user's own people search for that company filtered to second-degree connections, one page at a time, and note the shared connection who could introduce.
6. Rerun the map when the export, the target list or the aliases change, and after each scout run that adds companies.

### Status changes

FOUND → DRAFTED → SENT → REPLIED → INTRO MADE / REFERRED → CLOSED. Change to SENT or later only when the user says so, and record the date and "user said". When the user says a note was sent, set the follow-up date in the tracker's "Next actions" list.

### Your connections

The best source is the user's own export of their connections (for example, LinkedIn: Settings, Data privacy, Get a copy of your data, Connections). It arrives as a CSV with first name, last name, company, position and connected-on date. Save it as `network/connections.csv` in the workspace. It stays on the user's machine and is never copied anywhere else. Re-ask for a fresh export every few months.

### Output

Show the user: the ranked paths in a short table (person, why, how to reach, label, source), the drafts, and the order and timing. End with what you could not find.


## track

_When to use: Show and update the user's job applications in the WritePitch tracker, list follow-ups due, record status changes the user reports, and close roles into the ledger. Use when the user asks what is due, reports applying or hearing back, or wants a status overview._

## Track applications

### States

TARGET → RESUME READY → APPLIED → SCREENING → INTERVIEWING → OFFER, plus OUTREACH SENT, WATCH, and CLOSED (with an outcome: not selected, withdrawn, declined, posting closed, rejected by the user).

### Rules

- `tracker/application_tracker.md` is the source of truth for status. Change a state only on the user's word, and record the date and "user said" as the source.
- A claimed application without a confirmation email stays APPLIED with a note "confirmation not checked" until the user confirms.
- Every row keeps: company, role, official link (labelled OFFICIAL or AGGREGATOR), state, date, resume version sent, fit score, next action and its due date, contacts (details live in `network/contacts.md`).
- When the user reports applying or sending a note, set the follow-up due date at once (defaults in `writepitch-plan`) and offer `writepitch-outreach` if no warm path has been checked. When they report an interview, offer `writepitch-interview prep`.
- Keep a dated "Next actions" list at the top of the tracker. Each follow-up gets a due date (default: 7 days after applying, 5 business days after an interview).

### Commands

- **status (default):** show the next actions that are due or overdue, then a compact table by state. Flag rows with no next action.
- **update:** change state, add the resume version or a contact, set the next follow-up.
- **plan:** run the `writepitch-plan` skill (today's recommended next steps across every role).
- **close:** write one row to `tracker/closed_ledger.md` first (company, role, job id, outcome, date decided, resume version), then move the tracker row to the closed section. If `config.md` says `delete_closed_jds: true`, delete `jobs/<job>/JD_VERBATIM.md` only after the ledger row exists. Keep the resume versions and reviews.

### Version link

When the user reports applying, record which resume version they sent and mark it SENT in `resumes/resume_index.md`. If they are not sure, list the versions for that job with dates and ask.


## plan

_When to use: Give the user today's job-hunt plan from their WritePitch workspace - reminders and follow-ups due, recommended next steps across every role (apply, reach out, follow up, prepare, close), open fact questions that would raise scores, and a learning plan for honest gaps. Keeps a short session-state note so work resumes cleanly. Use when the user asks what to do next, what is due, for reminders, a morning plan or a weekly review._

## Plan the next steps

### Read

`state/session_state.md`, `tracker/application_tracker.md`, `network/contacts.md`, `scout/scout_seen.md` (last run), `facts/experience_facts.md` (RECONCILE items), `facts/gaps.md`, `resumes/resume_index.md`, every `jobs/*/` folder (what exists: outline, versions, reviews, interview prep) and `plan/learning_plan.md`. Use today's date from the system or ask.

### Modes

- **today (default):** the daily plan below.
- **week:** the same, plus a pipeline summary (counts by state, response rate, roles stuck more than 14 days with no next action), what worked (which paths got replies) and one change to try.
- **gaps:** build or update `plan/learning_plan.md` (see below).
- **remind:** set up a daily reminder (see below).

### The daily plan

Write it as one short list, at most twelve items, in this order, each with the reason and the skill that does it:

1. **Due or overdue today.** Follow-ups from the tracker's "Next actions" list and `network/contacts.md`; interviews in the next 72 hours (offer `writepitch-interview prep`); offers or deadlines.
2. **Ready to send.** Resumes that passed the review gates but are not marked APPLIED; drafted notes not marked SENT. Remind the user that they send; ask them to tell you when they have.
3. **Unconfirmed.** Applications with "confirmation not checked", rows with no resume version, outreach with no date. Ask one question per item.
4. **Best next moves on open roles,** ranked by fit, then by how fresh the posting is, then by whether a warm path exists:
   - TARGET with fit 7+ and no outline → `writepitch-outline`.
   - Outline approved, no resume → `writepitch-build`.
   - Resume ready, no warm path checked → `writepitch-outreach`.
   - APPLIED more than 7 days, no contact → `writepitch-outreach` (hiring manager), then a follow-up.
   - Posting older than 45 days or no longer live → suggest WATCH or close.
5. **Facts that would move scores.** MISSING_EVIDENCE findings from recent reviews and RECONCILE items, each as one direct question, with the role it would help.
6. **Reconnect this week.** Up to five people from the network map's weekly plan whose send date has come, with their drafted notes. If `network/map.md` is missing or older than the target list, suggest `writepitch-outreach map`.
7. **Pipeline health.** If fewer than three active applications or no new outreach this week, say so and suggest a scout run or a search-firm round (`writepitch-outreach firms`).
8. **One growth step** from the learning plan, if one exists.

End with one line: what you recommend doing first.

Rules:
- Recommend; never act on the user's behalf. Nothing is marked applied, sent or closed without the user's word.
- Be honest about long shots. If a role is below 6 and has no warm path, say it is not worth more resume time.
- When the user reports something (applied, sent, heard back), update the tracker through `writepitch-track` and the contacts file, then set the next follow-up date.

### Reminders

Follow-up defaults: 7 days after applying, 5 business days after a note or an interview, once only, then stop. Every follow-up gets a due date in the tracker's "Next actions" list when the triggering event is recorded.

To be reminded without asking, set up a daily run with the user's tool, the same way as the scout (scheduled tasks in Claude, or a cron job that runs `claude -p`, `gemini -p` or `codex exec`) with the prompt "Run the writepitch-plan skill for the workspace at <path>." It can be combined with the scout: "Run writepitch-scout, then writepitch-plan." Record the choice in `config.md` (`plan_frequency`).

### Learning plan (`gaps` mode)

For each gap in `facts/gaps.md` that the target roles keep asking for:
- Say whether it can be closed in weeks (a course, a small project, a certification) or only by a job.
- For closable gaps, propose a short plan: what to do, by when, and the exact wording the user may claim once done ("completed X", "built a prototype that does Y"). Never let a plan item become a claim before the user confirms it is done; then add it to the facts.
- Suggest visibility steps tied to real work (a write-up, a talk, an open-source contribution) only when the user wants them.
Keep a dated log at the bottom of `plan/learning_plan.md`.

### Session state

`state/session_state.md` holds the working notes: active threads, decisions in the user's words with dates, and open questions. Read it at the start of any session. Rewrite it (do not append forever) after an outline is approved, a resume is built, the user applies, or the user makes a decision. Keep it under about 60 lines.


## interview

_When to use: Prepare the user for interviews from their WritePitch facts and stories - a story bank with a 60-second pitch and question map, short cue cards and a read-aloud rehearsal script, per-company prep for a recruiter screen or a panel, and mock interviews that mark each answer. Use when the user has a screen or interview coming, wants to practise stories, or asks how to answer a question._

## Interview preparation

### Files

- `interview/story_bank.md`: the user's stories, pitch, question map, stats ledger and practice log (one file for all jobs).
- `interview/cue_cards.md`: one-screen reminders, a few beats per story.
- `interview/rehearsal_script.md`: read-aloud versions, about two minutes each.
- `jobs/<job>/interview_prep.md`: prep for one company and one round.

### Modes

#### bank (build or update the story bank)

1. Start from `facts/stories.md` and the fact file. Pick five to eight stories that cover the common question types for the user's level: building something new, modernising or fixing something, a failure or mistake, a hard people call, influencing without authority or a hard stakeholder, an AI or technology bet (if relevant), and why they are looking.
2. For each story write: the situation in one line, what the user did (their own actions, "I" not "we"), the result with only confirmed numbers, and the lesson. Mark the facts each line rests on.
3. Write a 60-second pitch (about 150 words): who they are, the through-line, two proofs, what they want next.
4. Add a **question map**: likely question → which story to lead with.
5. Add a **rules block** at the top, copied from the wording rules that matter when speaking (what not to say, how to phrase sensitive items such as a role ending). An exit line the user has vetted is used word for word.
6. Add a **stats ledger**: every number used in any story, with its fact source. A number changes only on the user's decision.
7. Use the user's sentences where they gave them. Mark any line you wrote that they have not said as `[draft, your words?]` and ask them to replace it before an interview.

Then write `cue_cards.md` (beats only) and `rehearsal_script.md` (spoken versions).

#### prep <job> (one company, one round)

Read `JD_VERBATIM.md`, `panel.md`, the resume version sent and public company news. Ask who the interviewer is and the format (recruiter screen, hiring manager, panel, executive, length, video or not). Write `jobs/<job>/interview_prep.md`:
1. **How to play it:** what this round is checking (a recruiter screen checks match, risk on level and pay, and clear answers; a hiring manager checks depth and judgment; a panel checks specific skills), and the answer shape: one sentence, one proof, stop.
2. **Pitch** tuned to this role.
3. **Likely questions and answers,** each from the story bank, with the facts behind it. Where only the user can answer (why this level, pay expectations, notice period), mark it "your answer needed" and give a draft.
4. **Questions to ask** them, two or three, tied to the posting or public news.
5. **Do not say:** wording-rule items, gaps not to volunteer, confidential details.
6. **Company facts** you can use, each with its public source and date.
7. **Risk questions:** the hardest questions the hiring-manager persona would ask about the user's gaps, with an honest answer for each.

#### practise

Play the interviewer for the chosen round. Ask one question, then one follow-up that probes numbers and the user's own role. After each answer, mark it: **unsupported claim** (not in the facts), **too long**, **vague ownership** ("we" with no "I"), **missing result**, or **good**, with one line on how to fix. Keep going until the user stops. Log fixes in the story bank's practice log, and update stories only with the user's agreement.

#### debrief

After an interview, ask what was asked, what went well and badly, and who they met. Record the questions in the story bank (they often recur), update the tracker through `writepitch-track` (state, date, next step) and add any people met to `network/contacts.md`. Draft a short thank-you note for the user to send.


## profile

_When to use: Review and rewrite the user's public professional profile (for example LinkedIn headline, About, role entries and skills) against their WritePitch facts, test whether recruiters' searches would find it, keep a keyword bank for ATS and recruiter search, and draft cover notes for a job. Recommends only; the user posts. Use when the user asks about their LinkedIn or online profile, being found by recruiters, keywords, or a cover letter or note._

## Profile, keywords and cover notes

### Profile review (`profile`)

Ask the user to paste their current profile text (or, in browser mode, open their own profile page for you to read). Never log in or edit it for them.
1. **Compare with peers.** Look at a few public profiles of people already in the target role and level (found by web search) and note what they show: scope in the headline, metrics in the About, a scope line per role. Do not copy their text.
2. **Gaps.** List what is missing or out of date against the fact base: headline with no scope or domain, an About without numbers, roles with no description, titles or dates that differ from the facts or the resume.
3. **Rewrite** each section within the site's limits (for LinkedIn: headline 220 characters, About about 2,600): a scope-first headline with target keywords; a short first-person About with three to five confirmed numbers; a scope line and two or three bullets per role; a skills list drawn from the keyword bank.
4. **Confirm before you post.** List every title, date or number that differs between the profile, the resume and the facts. The user picks the version that matches their records (background checks use them). Record the decision as a wording rule.
Save the result to `profile/profile_recommendations.md`.

### Recruiter search test (`search`)

Checks whether the profile would come up when a recruiter searches for the user's target roles, and fixes it with backed keywords only.

1. **Profile text.** Make sure `profile/public_profile.md` holds the current profile under its headings (headline, current title, location, open-to-work titles and locations, About, Experience, Skills). Ask the user to paste it, or read their own profile page in browser mode.
2. **Write the searches.** In `profile/recruiter_searches.md`, write five to ten searches a recruiter would actually run for the target roles, using `profile/search_profile.md` and the saved postings (`jobs/*/JD_VERBATIM.md`). For each: the title variants recruiters use for that level, two to four must-have terms (each with its common variants, such as "Go | Golang"), a few nice-to-have terms, and the location or remote. Include at least one adjacent-title search and one search with the most common hard requirement in the postings. Show the searches to the user before running.
3. **Run** the recruiter_search script (in this app, do the manual equivalent described in the skill). It runs locally and writes `profile/recruiter_search_report.md`: FOUND, WEAK or MISSED per search, where each term was found, fixes that use only keywords the keyword bank marks as backed, titles to add to open-to-work settings, terms not yet in the bank, and terms the facts do not back.
4. **Explain the result** in plain words. Recruiter tools give the most weight to the headline, current title, skills and open-to-work settings, and less to text buried in the About or role descriptions. The script approximates this; it is not any vendor's ranking.
5. **Fix.** Propose exact edits: the headline (within its character limit), skills to add or reorder, open-to-work titles and locations (target titles the user has not held belong here, not in the headline), and a role bullet where a backed term is missing. For each "not in your keyword bank" term, check the facts: if a fact backs it, add it to the bank as backed; if not, add it to `facts/gaps.md`. Never add an unbacked term to make a search pass.
6. **Rerun** after the user updates `public_profile.md` with what they actually posted, and report the before and after. Suggest a rerun when the target roles change or after five new saved postings.

### Keyword bank (`keywords`)

Build `profile/keyword_bank.md` from the fact base and the postings the user has saved: group keywords by theme (domain, technical, leadership, tools), and mark each as **backed** (a fact supports it) or **not backed** (never used until a fact supports it). After each new JD, add the terms it uses that the user can honestly claim, and list the frequent ones they cannot as gaps in `facts/gaps.md`. The build and review skills read this file for keyword coverage.

### Cover note (`cover <job>`)

Only when the posting asks for one or the user wants it. Three short paragraphs, under 250 words: why this role (tied to something specific in the posting), two or three confirmed facts that answer its top requirements, and a plain close. No repeated resume bullets, no flattery of the company. Save as `jobs/<job>/cover_note_v<N>.md` and log it in `resumes/resume_index.md`. If the user says they intend to apply with it, the fact auditor checks it along with the resume.


## explain

_When to use: Explain how WritePitch works to the user (facts, experiences, wording and style rules, the outline gate, the blind weighted review panel, scouting, outreach, tracking, daily plans, interview prep and profile) and suggest the next step. Use when the user asks how it works, what to do next, or right after onboarding._

## Explain WritePitch

Give the short version unless the user asks for more. Plain words, no jargon. Then suggest one next step based on what exists in the workspace.

### Short version (say it in about this many words)

WritePitch keeps your job hunt honest and sharp.

1. **Your facts are the source of truth.** Everything you have done lives in your fact file, each claim confirmed by you. Anything unclear stays an open question and is never used until you answer it. Your stories sit beside the facts for interviews.
2. **Rules stop overstatement.** Your wording rules say what you can and cannot claim (for example "budget, not P&L"). Style rules keep the writing plain and human.
3. **Every resume starts as an outline you approve.** For each job, I save the full posting, show you who will read your resume (the ATS, the recruiter, the hiring manager and the interviewers for that level) and what each of them needs to see, then outline how you would pitch, with your gaps and an honest fit score.
4. **Then I write it, check it, and hand it to a blind panel.** Each reviewer plays one of those people, reads it cold, and scores it on a weighted scale. A separate auditor checks every claim against your facts. I reconcile them, tell you where they disagree, fix what your facts support, ask you for what is missing, and repeat until it is ready or more rounds stop helping.
5. **Finding roles and people.** An optional daily scout searches job boards and company career pages and brings you only roles verified on the company's own site. For each role worth chasing, I find the likely hiring manager, the recruiter, relevant search firms and anyone you already know there, rank the warmest way in and draft short notes. You send them; I never contact anyone.
6. **A tracker and a daily plan keep you moving.** The tracker holds the truth on every application, including which resume version you sent. Each day (or when you ask) I tell you what is due, what to do next and which facts would raise your scores.
7. **Interviews and your profile.** Your stories become a story bank, a 60-second pitch and prep for each round, with mock practice. Your LinkedIn or other profile gets checked against the same facts.

### Full version

Add: the workspace map from the core skill, the persona table from `personas.md` for the user's level, the readiness weights and gates from `rubrics.md`, the stop rules, the scout's two modes, the outreach ground rules, and how reminders work.

### Next step

- No workspace: offer `writepitch-onboard`.
- Facts with many RECONCILE items: offer `writepitch-facts`.
- No tracked jobs: offer to take a job link (`writepitch-jd`) or set up scouting (`writepitch-scout setup`).
- Jobs in TARGET with no outline: offer the outline for the best one.
- Follow-ups due or no plan yet today: give the plan (`writepitch-plan`).
- Resume ready, no warm path checked: offer `writepitch-outreach`.
- Interview coming: offer `writepitch-interview prep`.

