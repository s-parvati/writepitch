<p align="center">
  <img src="docs/images/banner.svg" alt="NextRole: facts-first resumes, judged by the people who will read them" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-blue.svg"></a>
  <img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude%20Code-plugin-4f46e5">
  <img alt="Version 0.1.0" src="https://img.shields.io/badge/version-0.1.0-lightgrey">
</p>

**NextRole is a Claude Code plugin that runs your job hunt on one rule: nothing goes on your resume unless you can back it up.**

It builds a record of what you have actually done, tailors a resume to each job from an outline you approve, and then hands the draft to a blind panel of reviewers played by the people who will really read it: the applicant tracking system, the recruiter, the hiring manager and the interviewers. It tells you where they agree, where they disagree, and what would change their minds. It also scouts verified openings and tracks every application, including which resume version you sent.

It is built for tech roles, from intern to CTO, and works for any job.

---

## Why another resume tool?

Most AI resume tools make you sound impressive. Recruiters can tell, and hiring managers ask about every line in the interview. NextRole makes you sound **true, specific and hard to reject**.

| Typical AI resume writer | NextRole |
|---|---|
| Rewrites your resume in one shot | Shows you an outline first: each requirement, the fact that answers it, your gaps and an honest fit score. You approve before anything is written |
| Happily inflates "helped with" into "led" | Keeps your own wording rules ("budget, not P&L", "supported the audit, didn't lead it") and a fact auditor that flags any claim you can't back up |
| "Spearheaded cross-functional synergies" | A style scan that removes buzzwords, repetitive bullet shapes and AI tells |
| One generic score | A panel matched to the role and the posting, weighted toward the person who owns the hire |
| Forgets what you sent where | A tracker and a version log: which resume went to which job, and what is due next |

---

## A review panel built for each job

<p align="center">
  <img src="docs/images/review-panel.svg" alt="Review panels for an intern, a senior engineer, a Director and a VP" width="100%">
</p>

When you add a job, NextRole places it on a career ladder and works out who will judge you. An intern is screened by a campus recruiter and hired by an engineering manager. A Director is read by a search firm and hired by a Senior Director or VP. For each reviewer you get a short persona card: what they check in the first ten seconds, what they must see, and what makes them stop reading. You confirm or correct the cards before any review runs, so you know exactly who you are pitching to.

---

## The architecture

<p align="center">
  <img src="docs/images/how-it-works.svg" alt="Your private workspace feeds a per-job pipeline: verbatim JD, review panel, outline you approve, write and verify, blind panel, ready to apply" width="100%">
</p>

1. **Facts.** Your history, one claim per line. Anything unclear stays an open question and is never used until you answer it. During onboarding, NextRole pushes back the way a skeptical hiring manager would: whose number is that, from what baseline, at what scale?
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
- **Knows when to stop.** NextRole iterates until you hit your target score, or two rounds in a row stop helping, or every remaining gap is something only a new fact can fix. Then it tells you which facts would move the needle.

---

## Quick start

```text
/plugin marketplace add <github-user>/nextrole
/plugin install nextrole@nextrole
/nextrole:onboard
```

Onboarding asks what you are looking for (titles, level, industries, location, pay, deal-breakers), reads your current resume, extracts your facts, challenges them with you, and builds a neutral master resume. Then:

```text
/nextrole:jd https://jobs.example.com/staff-backend-engineer   # save the posting, see your fit and your review panel
/nextrole:outline acme-staff-backend-engineer                  # approve how you'll pitch
/nextrole:build acme-staff-backend-engineer                    # write it, self-check it
/nextrole:review acme-staff-backend-engineer                   # blind panel, reconcile, iterate
/nextrole:track                                                # what's due, what's open
```

Output is Markdown by default. For DOCX or PDF, install `python-docx` (and LibreOffice for PDF) and ask for it.

## Commands

| Command | What it does |
|---|---|
| `/nextrole:onboard` | Private workspace, target profile, resume intake, fact extraction and challenge, master resume |
| `/nextrole:facts` | Add, fix and challenge facts and stories |
| `/nextrole:jd <url or text>` | Saves the full posting, gives an honest fit read, derives the review panel |
| `/nextrole:outline <job>` | One-page pitch plan. Waits for your approval |
| `/nextrole:build <job>` | Writes a new resume version and self-checks it; optional DOCX or PDF |
| `/nextrole:review <job>` | Blind weighted panel plus fact audit, reconciled, iterated |
| `/nextrole:scout` | Finds roles verified on company careers pages, on demand or daily, by web search or through the Claude in Chrome extension on job sites you use |
| `/nextrole:track` | Follow-ups due, status changes, closing roles |
| `/nextrole:explain` | The tour |

## See it before you use it

[`examples/fictional-user`](examples/fictional-user) is a made-up engineer part-way through a search: facts with open questions, wording rules from the challenge round, a review panel for a Staff Engineer posting, a resume and a reconciled review round.

## Your data stays yours

Your facts, resumes, applications and contacts live in a workspace folder on your machine, never in the plugin. The repo's `.gitignore` excludes workspace folders, and onboarding warns you if yours would be committed. NextRole never applies to jobs, sends messages or creates accounts for you. Details in [docs/PRIVACY.md](docs/PRIVACY.md).

## Make it yours

Weights, target score, round limits and scouting mode live in your workspace's `config.md`. Edit the style rules freely. To add a career ladder or a new reviewer, see [docs/CUSTOMIZING.md](docs/CUSTOMIZING.md). The full design is in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Contributing

Issues and pull requests are welcome, especially new career ladders (sales, operations, research) and reviewer personas. Please keep everything generic: no real people, companies or postings. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
