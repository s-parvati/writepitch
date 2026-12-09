<p align="center">
  <img src="docs/images/banner.svg" alt="WritePitch: facts-first resumes, judged by the people who will read them" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-blue.svg"></a>
  <img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude%20Code-plugin-4f46e5">
  <img alt="Codex plugin" src="https://img.shields.io/badge/Codex-plugin-10a37f">
  <img alt="Gemini CLI extension (beta)" src="https://img.shields.io/badge/Gemini%20CLI-extension%20(beta)-1a73e8">
  <img alt="Antigravity plugin (beta)" src="https://img.shields.io/badge/Antigravity-plugin%20(beta)-1a73e8">
  <img alt="Gemini app skill (lite)" src="https://img.shields.io/badge/Gemini%20app-skill%20(lite)-1a73e8">
  <img alt="Version 0.7.0" src="https://img.shields.io/badge/version-0.7.0-lightgrey">
</p>

**WritePitch is a plugin for Claude Code, Codex, Gemini CLI and Google Antigravity, with a lite edition for the Gemini web and Mac apps, that runs your job hunt on one rule: nothing goes on your resume unless you can back it up.**

It builds a record of what you have actually done, tailors a resume to each job from an outline you approve, and then hands the draft to a blind panel of reviewers played by the people who will really read it: the applicant tracking system, the recruiter, the hiring manager and the interviewers. It tells you where they agree, where they disagree, and what would change their minds. Around the resume, it runs the rest of the search: it scours job boards and company career pages for verified openings, finds the likely hiring manager, recruiters, search firms and people you already know at each company, ranks the warmest way in and drafts the notes, tracks every application (including which resume version you sent), gives you a daily plan with reminders, and prepares you for each interview from the same facts.

It is built for tech roles, from intern to CTO, and works for any job.

*Why "WritePitch"?* A resume is a pitch, and WritePitch helps you write one that is true to your record and aimed at the people who will actually read it.

---

## Why another resume tool?

Most AI resume tools make you sound impressive. Recruiters can tell, and hiring managers ask about every line in the interview. WritePitch makes you sound **true, specific and hard to reject**.

| Typical AI resume writer | WritePitch |
|---|---|
| Rewrites your resume in one shot | Shows you an outline first: each requirement, the fact that answers it, your gaps and an honest fit score. You approve before anything is written |
| Happily inflates "helped with" into "led" | Keeps your own wording rules ("budget, not P&L", "supported the audit, didn't lead it") and a fact auditor that flags any claim you can't back up |
| "Spearheaded cross-functional synergies" | A style scan that removes buzzwords, repetitive bullet shapes and AI tells |
| One generic score | A panel matched to the role and the posting, weighted toward the person who owns the hire |
| Forgets what you sent where | A tracker and a version log: which resume went to which job, and what is due next |
| Leaves networking to you | Finds the likely hiring manager, recruiters, search firms and your own connections at the company, ranks warm paths and drafts notes you send |
| Stops at the resume | A daily plan with reminders and follow-ups, a story bank and prep for each interview round, and a profile check against your facts |

---

## A review panel built for each job

<p align="center">
  <img src="docs/images/review-panel.svg" alt="Review panels for an intern, a senior engineer, a Director and a VP" width="100%">
</p>

When you add a job, WritePitch places it on a career ladder and works out who will judge you. An intern is screened by a campus recruiter and hired by an engineering manager. A Director is read by a search firm and hired by a Senior Director or VP. For each reviewer you get a short persona card: what they check in the first ten seconds, what they must see, and what makes them stop reading. You confirm or correct the cards before any review runs, so you know exactly who you are pitching to.

---

## The architecture

<p align="center">
  <img src="docs/images/how-it-works.svg" alt="Your private workspace feeds a per-job pipeline: verbatim JD, review panel, outline you approve, write and verify, blind panel, ready to apply. Across the search: scout, outreach, tracker, daily plan, interview prep" width="100%">
</p>

1. **Facts.** Your history, one claim per line. Anything unclear stays an open question and is never used until you answer it. During onboarding, WritePitch pushes back the way a skeptical hiring manager would: whose number is that, from what baseline, at what scale?
2. **Experiences.** Your stories, in your words, for summaries and interviews.
3. **Do's and don'ts.** Personal wording rules that come out of that challenge round, plus shared style rules checked by a script.
4. **Weighted reviewers.** A panel per job, scored on one scale, weighted by who matters most for that level.

---

## The review loop

<p align="center">
  <img src="docs/images/review-loop.svg" alt="Resume goes to a weighted screening panel, a level check and a fact auditor; results are reconciled; if not ready, fix with facts and run again" width="100%">
</p>

- **Blind.** Every reviewer is a separate subagent with only the page, the full job posting and its persona card. None of them saw how the resume was built or what the others said.
- **Weighted.** Screening scores are combined into one readiness score, weighted by level (the hiring manager always counts most).
- **Two hard gates.** It is not ready, whatever the score, until the ATS can parse it and the fact auditor finds zero unsupported claims.
- **Honest about noise.** The same reviewer can swing by about a point between runs, so changes under 0.3 count as ties. For the final check you can run each reviewer three times.
- **Knows when to stop.** WritePitch iterates until you hit your target score, or two rounds in a row stop helping, or every remaining gap is something only a new fact can fix. Then it tells you which facts would move the needle.

---

## Beyond the resume: find, reach, track, prepare

<p align="center">
  <img src="docs/images/warm-paths.svg" alt="A verified role, the review panel and your network feed a ranked list of warm paths; WritePitch drafts short notes, records contacts and follow-ups, and builds today's plan" width="100%">
</p>

- **Scout.** On demand or every morning, it searches job boards (LinkedIn, Indeed, Wellfound, Built In, niche and executive boards) and the career pages of companies you pick, through web search or your own signed-in browser. A role counts only when it is live on the company's own careers page or ATS. Each one gets an honest fit score and its main gap.
- **Outreach.** For a role worth chasing, it looks for the likely hiring manager (the panel says which title), the named recruiter, relevant search firms and peers, then matches the company against your own connections export and past employers. It ranks the warm paths, drafts a short note for the best two or three and a referral blurb a friend can forward, and sets follow-up dates. There is also a search-firm round for senior roles and a reconnect list for people not tied to a posting.
- **Network map.** Before any role opens, a local script matches your connections export against every company on your target list, your past employers and the companies you know people at. You get a heat score per company, the best person to reconnect with and why, and about five drafted catch-up notes a week in your daily plan. The export never leaves your machine.
- **Daily plan and reminders.** One short list: what is due today, what is ready to send, what you still need to confirm, the best next move on each open role, the facts that would raise your scores, and a learning plan for gaps you can close. Schedule it every morning, alone or after the scout.
- **Interview prep.** Your stories become a story bank with a 60-second pitch, a question map and a stats ledger, plus cue cards and a read-aloud script. Before each round you get prep for that company: how to play it, likely questions, questions to ask, what not to say. Mock practice marks every answer (unsupported claim, too long, vague ownership, good).
- **Recruiter search test.** WritePitch writes the searches a recruiter would run for your target roles, and a local script checks whether your profile comes up: FOUND, WEAK (the term is only buried in your About) or MISSED. Fixes use only keywords your facts back; target titles you have not held go in your open-to-work settings, not your headline.
- **Profile.** Your LinkedIn or other public profile is checked against your facts, with a rewrite and a list of titles and dates to reconcile. A keyword bank marks which terms your facts back. Cover notes on request.

**Hard limits.** WritePitch never applies, sends, connects or creates accounts for you, and nothing is marked applied or sent until you say so. People are found only through public business sources and the connections export you choose to give it: no data brokers, people-search sites or personal contact details.

---

## Install

WritePitch is one repo that installs as a Claude Code plugin, a Codex plugin, a Gemini CLI extension or a Google Antigravity plugin, and builds a lite skill for the Gemini web and Mac apps. The skills are shared; each tool reads its own manifest.

**Claude Code**
```text
/plugin marketplace add s-parvati/writepitch
/plugin install writepitch@writepitch
```

**Codex**
```bash
codex plugin marketplace add s-parvati/writepitch
codex plugin add writepitch@writepitch
# optional: install the reviewers as Codex custom agents
python3 ~/.codex/plugins/cache/writepitch/writepitch/*/scripts/install_codex_agents.py
```

**Gemini CLI** (beta: subagents are a preview feature in Gemini CLI)
```bash
gemini extensions install https://github.com/s-parvati/writepitch
```

**Google Antigravity** (desktop app, IDE and CLI; beta)
```bash
agy plugin install https://github.com/s-parvati/writepitch
```
In the Antigravity app, plugins installed from the CLI show up under Customizations. If you already installed the Gemini CLI extension, `agy plugin import gemini` converts it.

**Gemini web or Mac app** (lite edition, no terminal needed): download [`writepitch-gemini-app.zip`](dist/gemini-app/writepitch-gemini-app.zip), unzip it and upload the files as a new skill. Steps and limits are in [docs/GEMINI_APP.md](docs/GEMINI_APP.md).

Output is Markdown by default. For DOCX or PDF, install `python-docx` (and LibreOffice for PDF) and ask for it.

## Quick start

Start with onboarding. It asks what you are looking for (titles, level, industries, location, pay, deal-breakers), reads your current resume, extracts your facts, challenges them with you, and builds a neutral master resume. Then add a job, approve an outline, build, review, reach out, track and prepare.

Antigravity uses the skill names as commands (`/writepitch-onboard`, `/writepitch-jd` and so on). In the Gemini app, type `/writepitch` and say what you want.

| Step | Claude Code and Gemini CLI | Codex |
|---|---|---|
| Set up your workspace, profile and facts | `/writepitch:onboard` | `$writepitch-onboard` |
| Add, fix and challenge facts and stories | `/writepitch:facts` | `$writepitch-facts` |
| Save a posting, see your fit and your review panel | `/writepitch:jd <url or text>` | `$writepitch-jd <url>` |
| Approve how you'll pitch | `/writepitch:outline <job>` | `$writepitch-outline` |
| Write a new resume version and self-check it | `/writepitch:build <job>` | `$writepitch-build` |
| Blind weighted panel plus fact audit, iterated | `/writepitch:review <job>` | `$writepitch-review` |
| Find roles on job boards, verified on company careers pages | `/writepitch:scout` | `$writepitch-scout` |
| Find the hiring manager, recruiters, search firms and your connections; draft notes | `/writepitch:outreach <job>` | `$writepitch-outreach` |
| Map your connections across all your target companies | `/writepitch:outreach map` | `$writepitch-outreach map` |
| Status changes and closing roles | `/writepitch:track` | `$writepitch-track` |
| Today's plan: reminders, follow-ups, next steps | `/writepitch:plan` | `$writepitch-plan` |
| Story bank, prep for a round, mock practice | `/writepitch:interview` | `$writepitch-interview` |
| LinkedIn or profile review, keyword bank, cover note | `/writepitch:profile` | `$writepitch-profile` |
| Would a recruiter's search find you? | `/writepitch:profile search` | `$writepitch-profile search` |
| The tour | `/writepitch:explain` | `$writepitch-explain` |

You can also just say what you want ("here's a job I like", "review my resume for this role"); the right skill is picked from its description.

### What was tested

| Tool | Checked |
|---|---|
| Claude Code | `claude plugin validate` passes; skills, commands and reviewer agents load |
| Codex | Marketplace adds and the plugin installs with `codex plugin`; reviewer agent files convert to valid Codex agent TOML |
| Antigravity | Plugin layout, manifest fields, skill and agent frontmatter checked against Google's published plugin rules by the test suite. Not yet installed with `agy` end to end |
| Gemini app | The skill pack builds from the same skills, stays under the size limit and is checked by tests. Not yet uploaded and run end to end |
| Scripts | `python3 -m unittest discover -s tests` covers the network map and recruiter search scripts on the fictional example |
| Gemini CLI | `gemini extensions validate` passes; the extension installs and lists all skills and the context file. Subagents are a Gemini preview feature and have not yet been run end to end |

## See it before you use it

[`examples/fictional-user`](examples/fictional-user) is a made-up engineer part-way through a search: facts with open questions, wording rules from the challenge round, a review panel for a Staff Engineer posting, a resume and a reconciled review round.

## Your data stays yours

Your facts, resumes, applications and contacts live in a workspace folder on your machine, never in the plugin. The repo's `.gitignore` excludes workspace folders, and onboarding warns you if yours would be committed. WritePitch never applies to jobs, sends messages or creates accounts for you. Details in [docs/PRIVACY.md](docs/PRIVACY.md).

## Make it yours

Weights, target score, round limits, scouting mode, plan schedule and follow-up timing live in your workspace's `config.md`. Edit the style rules freely. To add a career ladder or a new reviewer, see [docs/CUSTOMIZING.md](docs/CUSTOMIZING.md). The full design is in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Contributing

Issues and pull requests are welcome, especially new career ladders (sales, operations, research) and reviewer personas. Please keep everything generic: no real people, companies or postings. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
