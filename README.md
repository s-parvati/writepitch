# NextRole

**A facts-first job hunt for Claude Code.** NextRole builds a verified record of what you have actually done, tailors a resume to each job through an outline you approve, and puts every draft in front of a blind panel of reviewers matched to the role (the ATS, the recruiter, the hiring manager and the interviewers) before you apply. It also scouts verified openings and tracks every application, including which resume version you sent.

It works for any role. The defaults are tuned for tech roles, from intern to CTO.

## Why

Most AI resume tools make you sound impressive. NextRole makes you sound true, specific and hard to reject:

- **Facts, not vibes.** Every claim on your resume traces to a fact you confirmed. Unclear items stay open questions until you answer them.
- **Do's and don'ts.** Your own wording rules ("budget, not P&L", "supported the audit, didn't lead it") plus shared style rules that strip out AI-sounding filler.
- **Outline before writing.** You approve how you will pitch for each job before a word is written.
- **A panel built for each job.** NextRole reads the JD and works out who will judge you. An intern application is read by a campus recruiter, an engineering manager and a mentor-to-be. A Director application is read by a search firm, a Senior Director or VP, and a product peer. You see each persona, what they look for and what makes them say no, and you can correct it.
- **Blind, weighted reviews.** Each reviewer is a separate subagent that never saw how the resume was built. Their scores are weighted into one readiness score with two hard gates: the ATS must parse it, and a separate fact auditor must find no unsupported claim.
- **Iterate until it is ready.** NextRole reconciles the reviewers, shows you where they disagree, fixes what your facts support, asks you for missing facts, and stops when the score is good enough or more rounds stop helping.

## Install

In Claude Code:

```
/plugin marketplace add <your-github-user>/nextrole
/plugin install nextrole@nextrole
```

Then start with:

```
/nextrole:onboard
```

Optional: `pip install python-docx` and LibreOffice for DOCX and PDF output. Everything works in Markdown without them.

## Commands

| Command | What it does |
|---|---|
| `/nextrole:onboard` | Sets up your private workspace, asks about targets, industries, location and preferences, reads your resume, and builds and challenges your fact base |
| `/nextrole:facts` | Adds, fixes and challenges facts and stories |
| `/nextrole:jd <url or text>` | Saves the full posting, gives an honest fit read, and shows the review panel for that role |
| `/nextrole:outline <job>` | One-page pitch plan: requirements, facts, gaps, cuts, fit score. Waits for your approval |
| `/nextrole:build <job>` | Writes the tailored resume as a new version, self-checks it, optionally renders DOCX or PDF |
| `/nextrole:review <job>` | Runs the blind panel and fact audit, reconciles, and iterates |
| `/nextrole:scout` | Finds verified roles (web search, or your job sites through the Claude in Chrome extension), on demand or daily |
| `/nextrole:track` | Shows what is due, records status changes, closes roles |
| `/nextrole:explain` | Explains how it all works |

## How it works

```
   Your private workspace (never in this repo)
   ┌──────────────────────────────────────────────────────────┐
   │ Facts   Experiences   Wording rules   Style rules         │
   └───────────────┬──────────────────────────────┬───────────┘
                   │ every claim                   │ fact audit
   Verbatim JD → Outline (you approve) → Write + verify → Blind panel → Deliver
        ▲                                                │
     Tracker ◄──── Scout (verified roles only)     Resume versions
```

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the full design and [examples/fictional-user](examples/fictional-user) for a made-up workspace part-way through a search.

## Privacy

Your facts, resumes, applications and contacts live in a workspace folder on your machine (default `./job-hunt-workspace/`), never in the plugin folder. The plugin's `.gitignore` excludes workspace folders, and onboarding warns you if your workspace sits in a git repo that would commit it. See [docs/PRIVACY.md](docs/PRIVACY.md).

NextRole never applies to jobs, sends messages or creates accounts for you.

## Customizing

Reviewer weights, the target score, round limits and scouting mode live in your workspace's `config.md`. Style rules are yours to edit. To add a reviewer or change a ladder, see [docs/CUSTOMIZING.md](docs/CUSTOMIZING.md).

## License

MIT. Contributions welcome: see [CONTRIBUTING.md](CONTRIBUTING.md).
