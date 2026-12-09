# Resume standard

The resume must pass three readers in order: a parser, a recruiter skimming for about six seconds, and a hiring manager reading for two minutes. Structure for all three, then let the facts carry it.

## Layout (all levels)

- Single column. No tables, text boxes, columns, icons, images or graphics.
- Nothing that matters in headers or footers. Name and contact details go in the body, on the first lines.
- Standard headings only: Summary, Experience, Education, Skills (plus Projects, Publications, Patents, Certifications when they exist).
- Dates and titles in plain text, in a consistent format (for example "Mar 2021 – Present").
- Reverse chronological order.
- File name: `Firstname_Lastname_Resume_<Company>_<Role>` in the requested format.

## Shape by level

| Level | Length | Order | Emphasis |
|---|---|---|---|
| Intern, student, new grad | 1 page | Education, Projects, Experience, Skills | Coursework and projects that match the JD, tools used, links to code |
| Individual contributor | 1 to 2 pages | Summary, Experience, Skills, Education | What you built, at what scale, with what result |
| Manager, Director | 2 pages | Summary, Experience (with a one-line scope per role), Skills, Education | Teams and managers led, delivery, hiring, budget, cross-team results |
| VP and above | 2 pages | Summary, Selected highlights (3 to 4), Experience, Earlier career (condensed), Education, Board or advisory | Outcomes for the business, org built, budget, strategy turned into delivery |

## Writing

- Summary: about three sentences, about 80 words, opening with something specific to this person. Never "Results-driven [title] with X years".
- Bullets: one or two lines each, never more. Mix lengths. Vary the shape; do not repeat "[verb] [task], resulting in [outcome]".
- Lead some bullets with the outcome ("Cut release time from 6 months to 5 weeks by ...").
- Use concrete scope (team size, budget, number of teams, users, regions) where a number is not available.
- Use the JD's own terms where they are true. Each keyword once per section, in context. No keyword stuffing.
- Skills line: only what the user can discuss in an interview.
- Earlier roles get fewer bullets. Roles older than about 15 years can be condensed to one line each.

## Self-verify checklist (before any review)

1. Fact trace: every number and claim maps to a line in `facts/`.
2. Wording rules: no violation of `rules/wording_rules.md`.
3. Parse: extract the text (for PDF, `pdftotext -layout`; for markdown, read it raw) and check reading order and that name, contact, titles, employers, dates, education and skills come out cleanly.
4. Keywords: required and preferred JD terms covered where true; list what is missing and why.
5. Style: run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/style_scan.py <file> --rules <workspace>/rules/style_rules.md` and fix every hit, then do a "what still sounds like AI?" pass and a read-aloud pass.
6. No placeholders or "(to verify)".
7. Remind the user that a real ATS check on the target company's system is theirs to run; simulated parsing cannot confirm a specific vendor.
