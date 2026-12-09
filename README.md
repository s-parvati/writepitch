<p align="center">
  <img src="docs/images/banner.svg" alt="WritePitch: facts-first resumes, judged by the people who will read them" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-blue.svg"></a>
  <img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude%20Code-plugin-4f46e5">
  <img alt="Codex plugin" src="https://img.shields.io/badge/Codex-plugin-10a37f">
  <img alt="Gemini CLI extension (beta)" src="https://img.shields.io/badge/Gemini%20CLI-extension%20(beta)-1a73e8">
  <img alt="Version 0.4.0" src="https://img.shields.io/badge/version-0.4.0-lightgrey">
</p>

**WritePitch is a plugin for Claude Code, Codex and Gemini CLI that runs your job hunt on one rule: nothing goes on your resume unless you can back it up.**

It builds a record of what you have actually done, tailors a resume to each job from an outline you approve, and then hands the draft to a blind panel of reviewers played by the people who will really read it: the applicant tracking system, the recruiter, the hiring manager and the interviewers. It tells you where they agree, where they disagree, and what would change their minds. It also scouts verified openings and tracks every application, including which resume version you sent.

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

---

## A review panel built for each job

<p align="center">
  <img src="docs/images/review-panel.svg" alt="Review panels for an intern, a senior engineer, a Director and a VP" width="100%">
</p>

When you add a job, WritePitch places it on a career ladder and works out who will judge you. An intern is screened by a campus recruiter and hired by an engineering manager. A Director is read by a search firm and hired by a Senior Director or VP. For each reviewer you get a short persona card: what they check in the first ten seconds, what they must see, and what makes them stop reading. You confirm or correct the cards before any review runs, so you know exactly who you are pitching to.

---

## The architecture

<p align="center">
  <img src="docs/images/how-it-works.svg" alt="Your private workspace feeds a per-job pipeline: verbatim JD, review panel, outline you approve, write and verify, blind panel, ready to apply" width="100%">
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

## Install

WritePitch is one repo that installs as a Claude Code plugin, a Codex plugin or a Gemini CLI extension. The skills are shared; each tool reads its own manifest.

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

Output is Markdown by default. For DOCX or PDF, install `python-docx` (and LibreOffice for PDF) and ask for it.

## Quick start

Start with onboarding. It asks what you are looking for (titles, level, industries, location, pay, deal-breakers), reads your current resume, extracts your facts, challenges them with you, and builds a neutral master resume. Then add a job, approve an outline, build, review and track.

| Step | Claude Code and Gemini CLI | Codex |
|---|---|---|
| Set up your workspace, profile and facts | `/writepitch:onboard` | `$writepitch-onboard` |
| Add, fix and challenge facts and stories | `/writepitch:facts` | `$writepitch-facts` |
| Save a posting, see your fit and your review panel | `/writepitch:jd <url or text>` | `$writepitch-jd <url>` |
| Approve how you'll pitch | `/writepitch:outline <job>` | `$writepitch-outline` |
| Write a new resume version and self-check it | `/writepitch:build <job>` | `$writepitch-build` |
| Blind weighted panel plus fact audit, iterated | `/writepitch:review <job>` | `$writepitch-review` |
| Find roles verified on company careers pages | `/writepitch:scout` | `$writepitch-scout` |
| Follow-ups due, status changes, closing roles | `/writepitch:track` | `$writepitch-track` |
| The tour | `/writepitch:explain` | `$writepitch-explain` |

You can also just say what you want ("here's a job I like", "review my resume for this role"); the right skill is picked from its description.

### What was tested

| Tool | Checked |
|---|---|
| Claude Code | `claude plugin validate` passes; skills, commands and reviewer agents load |
| Codex | Marketplace adds and the plugin installs with `codex plugin`; reviewer agent files convert to valid Codex agent TOML |
| Gemini CLI | `gemini extensions validate` passes; the extension installs and lists all skills and the context file. Subagents are a Gemini preview feature and have not yet been run end to end |

## See it before you use it

[`examples/fictional-user`](examples/fictional-user) is a made-up engineer part-way through a search: facts with open questions, wording rules from the challenge round, a review panel for a Staff Engineer posting, a resume and a reconciled review round.

## Your data stays yours

Your facts, resumes, applications and contacts live in a workspace folder on your machine, never in the plugin. The repo's `.gitignore` excludes workspace folders, and onboarding warns you if yours would be committed. WritePitch never applies to jobs, sends messages or creates accounts for you. Details in [docs/PRIVACY.md](docs/PRIVACY.md).

## Make it yours

Weights, target score, round limits and scouting mode live in your workspace's `config.md`. Edit the style rules freely. To add a career ladder or a new reviewer, see [docs/CUSTOMIZING.md](docs/CUSTOMIZING.md). The full design is in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Contributing

Issues and pull requests are welcome, especially new career ladders (sales, operations, research) and reviewer personas. Please keep everything generic: no real people, companies or postings. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
