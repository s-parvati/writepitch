# WritePitch workspace templates

The starting content of every workspace file, by path. Files under `_job/` are copied once per job into `jobs/<company>-<role>/`.

## File: config.md

````markdown
# WritePitch settings

Edit the values after the colons. Claude reads this file before reviews and closing roles.

- target_readiness: 8.0        # stop iterating once the weighted readiness score reaches this and both gates pass
- max_rounds_before_asking: 3  # review rounds before Claude asks whether to keep going
- runs_per_reviewer_final: 3   # runs per screening reviewer for the final pre-apply check (1 = faster, 3 = steadier)
- delete_closed_jds: true      # delete a saved JD after its ledger row is written
- render_default: none         # none | docx | pdf | both
- scout_mode: web              # web | browser (Claude in Chrome)
- scout_frequency: on-demand   # on-demand | daily
- plan_frequency: on-demand    # on-demand | daily (morning plan with reminders)
- follow_up_days_after_apply: 7
- follow_up_business_days_after_note: 5
- max_follow_ups: 1

## Reviewer weights (leave blank to use the defaults for the role's level)

| Reviewer | Weight |
|---|---|
| ATS | |
| Recruiter | |
| Hiring manager | |
| Panel interviewer | |
| Skip-level or executive | |
````

## File: _job/JD_VERBATIM.md

````markdown
# <Company>: <Role> (verbatim job description)

- URL:
- Captured: YYYY-MM-DD
- How: fetched | browser | pasted by user
- Verified on company's own site or ATS: yes | no
- Job id:

---

<The full posting, word for word: overview, responsibilities, requirements, preferred, pay, location, benefits, EEO text, application questions. No summary, no trimming.>
````

## File: _job/outline.md

````markdown
# Outline: <Company>, <Role>

Status: AWAITING APPROVAL | APPROVED YYYY-MM-DD

## Requirements
| JD requirement (quoted) | Facts that answer it | Strength |
|---|---|---|

## Gaps and questions for you

## Positioning
- Headline:
- Lead achievements (and the persona each is aimed at):
- Section order:

## Changes from the master
- Add:
- Reword:
- Cut:

## Keywords
- Will appear:
- Will not (not true):

## Fit
- Score:
- Hardest persona's likely objection and the answer:

## Length budget
````

## File: _job/panel.md

````markdown
# Review panel: <Company>, <Role>

Ladder: <ladder> · Target rung: <rung> · Rungs for level calibration: <below> / <target> / <above>
Confirmed by user: yes | no (proceeded without reply)

## 1. ATS (<vendor if known>) · weight <n>%
- Must find:
- Instant no:

## 2. Recruiter: <persona> · weight <n>%
- Who:
- First look (10 seconds):
- Must see:
- Instant no:

## 3. Hiring manager: <persona> · weight <n>%
- Who:
- First look:
- Must see:
- Instant no:

## 4. Panel interviewer: <persona> · weight <n>%
- Who:
- Will probe:
- Instant no:

## 5. Skip-level or executive: <persona> · weight <n>% (senior roles only)
- Who:
- Must see:
- Instant no:

## Level calibration and fact audit
Reported beside the score, not weighted.

## Hardest audience for this candidate
````

## File: _job/standing_facts.md

````markdown
# Standing facts for reviewers

Decided items reviewers must not spend findings on. Short, neutral, no advocacy.

## Hard exclusions (never raise)
-

## Calibration context (may be noted in level fit or interview questions only)
-
````

## File: facts/experience_facts.md

````markdown
# Experience facts

The source of truth for every resume, message and fit score. One claim per line.
- [CONFIRMED]: stated clearly by the user or a document they gave. Usable.
- [RECONCILE]: unclear, inconsistent or unverified. Never used until the user answers the question.

## Contact (used on resumes only)
- Name:
- Email:
- Phone:
- Location (city, region):
- Links (LinkedIn, GitHub, portfolio):

## <Employer>, <Title> (<Mon YYYY> – <Mon YYYY or Present>)
Scope: <team size, direct reports, budget, regions, users>
- [CONFIRMED] <claim> (source: <document or "user, YYYY-MM-DD">)
- [RECONCILE] <claim> — question: <what is unclear>
Tools:
Domain and compliance:

## Education
-

## Patents, publications, certifications, awards
-
````

## File: facts/gaps.md

````markdown
# Honest gaps

What target roles usually ask for that the facts do not show. Used in every fit score.

| Gap | Fixable by | Notes |
|---|---|---|
| | presentation / a fact not yet given / not fixable | |
````

## File: facts/stories.md

````markdown
# Stories

In the user's own words. Each rests on facts in experience_facts.md. Never add a detail the user did not give.

## Pitch (60 seconds)

## 1. Built something from scratch
Cue (one line):
Two-minute version:
Facts it rests on:

## 2. Turnaround or modernization
Cue:
Two-minute version:
Facts it rests on:

## 3. A hard people decision
Cue:
Two-minute version:
Facts it rests on:

## 4. Conflict with a senior stakeholder
Cue:
Two-minute version:
Facts it rests on:

## 5. A failure and what changed after
Cue:
Two-minute version:
Facts it rests on:

## Why I am looking (one honest, short answer)
````

## File: interview/story_bank.md

````markdown
# Story bank

Built by `writepitch-interview bank` from your facts and stories. Your words win; lines marked `[draft, your words?]` need your version before an interview.

## Rules for every story
(Copied from your wording rules: what not to say, how to phrase sensitive items.)

## 60-second pitch

## Stories
### 1. <short name>
- Situation:
- What I did:
- Result (confirmed numbers only):
- Lesson:
- Facts used:

## Question map
| Likely question | Lead with |
|---|---|
| Tell me about yourself | 60-second pitch |

## Stats ledger (a number changes only on your decision)
| Number | Used in | Fact source |
|---|---|---|

## Practice log
````

## File: network/README.md

````markdown
# Network

- `contacts.md`: people found for outreach, with how sure we are and where it came from.
- `connections.csv` (optional, you add it): your own export of your connections, for example from LinkedIn (Settings, Data privacy, Get a copy of your data, Connections). It is used only to find warm paths and stays on your machine.
````

## File: network/company_aliases.md

````markdown
# Company aliases

Used by `scripts/network_map.py` to match your connections' employers to your target companies.

One line per company: the name as it appears in your target list, a colon, then other names separated by semicolons (renames, acquisitions, regional entities).
To stop a wrong match, add a line starting with `not:`.

Examples (replace with your own):
- Example Corp: Example Corporation; Example Labs; Old Example Name
- not: Example Corp Foundation
````

## File: network/contacts.md

````markdown
# Contacts

People found for outreach. Public business sources only. Status changes only on your word.

Labels: PUBLISHED (with source), PATTERN GUESS (unverified), USER LIST (from a list you supplied), NONE FOUND.
Path types: CONNECTION, FORMER COLLEAGUE, INTRO VIA <name>, HIRING MANAGER, RECRUITER, SEARCH FIRM, PEER.
Status: FOUND, DRAFTED, SENT, REPLIED, INTRO MADE, REFERRED, CLOSED.

| Date | Company | Job | Name | Title | Path type | Contact (label) | Source | Status | Next step and date |
|---|---|---|---|---|---|---|---|---|---|
````

## File: plan/learning_plan.md

````markdown
# Learning plan

Built by `writepitch-plan gaps` from `facts/gaps.md`. A plan item becomes a claim only after you confirm it is done.

| Gap | Closable how | Plan | By when | What you may claim when done | Status |
|---|---|---|---|---|---|

## Log
````

## File: profile/keyword_bank.md

````markdown
# Keyword bank

Keywords for the ATS and recruiter search, grouped by theme. Only **backed** terms (a fact supports them) are used in resumes and profiles.

| Theme | Keyword | Backed by (fact) or NOT BACKED |
|---|---|---|
````

## File: profile/public_profile.md

````markdown
# Public profile

Paste your current profile text under each heading (for example from LinkedIn). Used by `writepitch-profile` and `scripts/recruiter_search.py`. Stays in your workspace.

## Headline

## Current title

## Location

## Open to work
Titles: . Locations: .

## About

## Experience

## Skills
````

## File: profile/recruiter_searches.md

````markdown
# Recruiter searches

The searches a recruiter would likely run for your target roles. `writepitch-profile search` writes these from your search profile and saved postings; edit freely.

Format, one block per search:

### <short name>
- title: title one | title two          (any one)
- must: term | variant ; second term    (every ;-group must match)
- nice: term ; term                     (optional)
- location: city | remote               (optional)
````

## File: profile/search_profile.md

````markdown
# Search profile

Last updated: YYYY-MM-DD

## Targets
- Titles:
- Acceptable adjacent titles:
- Function and level:
- Seniority floor (what would be a step down):

## Industries and companies
- Rate up:
- Rate down:
- Avoid:
- Company stage and size:
- Companies to include:
- Companies to avoid:

## Location and work
- Home location:
- Onsite / hybrid / remote:
- Relocation:
- Travel tolerance:
- Work authorization and sponsorship:

## Compensation
- Floor:
- Target:
- Negotiable:

## Timeline and constraints
- Current status:
- Start date / urgency:
- Deal-breakers:
- Pace and culture preferences:

## Known gaps the user worries about
-
````

## File: resumes/master.md

````markdown
# Firstname Lastname

City, Region · email@example.com · +1 555 000 0000 · linkedin.com/in/your-name

## Summary

Three sentences, about 80 words, opening with something specific to you.

## Experience

### Title | Employer | City
Mon YYYY – Present

- Bullet from a confirmed fact.

## Education

### Degree, Institution
YYYY

## Skills

Only what you can discuss in an interview.
````

## File: resumes/resume_index.md

````markdown
# Resume versions

Every resume ever built, newest first. Status: DRAFT, REVIEWED, SENT.

| Date | Job | Version | Based on | Changes from master | Readiness | Gates | Status |
|---|---|---|---|---|---|---|---|
| YYYY-MM-DD | master | master-v1 | facts | first master | | | |

## Review score log (one JSON line per round)
````

## File: rules/style_rules.md

````markdown
# Style rules

Applies to every resume, cover note and outreach draft. Write like a sharp, experienced professional, never like a chatbot, a career coach or a brochure. These rules never override the facts or the wording rules. Edit freely; `scripts/style_scan.py` reads the banned lists below.

## Banned verbs
spearheaded, orchestrated, leveraged, fostered, catalyzed, championed, navigated, unlocked, elevated, harnessed, streamlined, revolutionized, transformed, bolstered, galvanized, facilitated, empowered, synergized

## Banned words and phrases
pivotal, seamless, groundbreaking, testament, synergy, dynamic, robust, cutting-edge, best-in-class, fast-paced, results-driven, detail-oriented, cross-functional, thought leader, value-add, passionate, proven track record, world-class, game-changer, delve, tapestry, landscape

## Banned crutches
in order to, by doing so, resulting in, ultimately, demonstrating a commitment to, it's worth noting, serves as, to boost, to drive, to enhance, aligning with

## Structure and rhythm
- No "[action] [task], resulting in [outcome]" loop. Vary the shape; sometimes lead with the outcome.
- No more than about a third of a role's bullets open with the same verb.
- No rule-of-three adjective or noun lists in prose (the skills line is exempt).
- At most one em dash in the whole document. En dashes in date ranges are fine.
- Mix one-line and two-line bullets. No bullet over two lines.
- Do not force a number into every bullet; concrete scope is a valid substitute. Never use a round or invented number.

## Grounding
- No assumed business value ("to boost customer satisfaction") unless it is a fact.
- Plain verbs: built, cut, ran, fixed, wrote, shipped, managed, reduced, moved, hired, launched.
- Exact tool and domain names.
- Name the actual teams instead of "cross-functional".

## Before showing any draft
1. Run the scan and fix every hit.
2. Ask "what still sounds like AI?" and rewrite those lines.
3. Read it aloud: cut anything a hiring manager would roll their eyes at.
4. Check formatting: double spaces, quotes, capitalization, dates, tense.
5. Tell the user what the scan found and what changed.
````

## File: rules/wording_rules.md

````markdown
# Wording rules

Personal rules on what may and may not be claimed. They override everything else when writing. Each rule keeps its reason so it can be applied to new cases.

| Rule | Reason | Added |
|---|---|---|
| Example: say "budget" not "P&L" | Managed a cost budget with no revenue accountability | YYYY-MM-DD |
| Example: "supported" the certification, not "led" | Quality team owned it; I led the engineering evidence | YYYY-MM-DD |
| Example: never name the unreleased product | Under NDA until launch | YYYY-MM-DD |

## Titles and dates as on HR records
-
````

## File: scout/scout_seen.md

````markdown
# Scout seen log

Every role the scout has reviewed, so nothing is reported twice.

| Date | Company | Title | Link | Verified | Fit | Status |
|---|---|---|---|---|---|---|
````

## File: scout/target_companies.md

````markdown
# Target companies

Checked on rotation by the scout. Add a careers page or ATS board URL for each.

| Company | Why | Careers or ATS URL | Last checked |
|---|---|---|---|

## Saved searches (browser mode)
| Site | Search or alert URL | Notes |
|---|---|---|
````

## File: state/session_state.md

````markdown
# Session state

Working notes so any session can pick up where the last one stopped. Rewritten at milestones (outline approved, resume built, applied, a decision); keep it short.

## Active threads

## Decisions (your words, dated)

## Open questions for you
````

## File: tracker/application_tracker.md

````markdown
# Application tracker

The source of truth for application status. States change only on the user's word.
States: TARGET, RESUME READY, APPLIED, OUTREACH SENT, SCREENING, INTERVIEWING, OFFER, WATCH. Closed roles move to closed_ledger.md.
Link labels: OFFICIAL (company careers page or its ATS) or AGGREGATOR (verify before applying).

Last updated: YYYY-MM-DD

## Next actions (due first)
| Due | Company | Role | Action | Contact and channel |
|---|---|---|---|---|

## Open roles
| Company | Role | State | Date | Resume version | Fit | Link | JD file | Next action | Notes |
|---|---|---|---|---|---|---|---|---|---|

## Contacts
People for each role live in `network/contacts.md`. Put their names in the Notes column here.
````

## File: tracker/closed_ledger.md

````markdown
# Closed ledger

One row per closed role, written before its JD file is deleted. No JD text here.

| Date decided | Company | Role | Job id | Outcome | Resume version | Notes |
|---|---|---|---|---|---|---|
````
