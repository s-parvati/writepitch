---
name: writepitch-jd
description: Save a job posting verbatim into the WritePitch workspace, check it is live on the company's own site, add it to the tracker, and derive the review panel (hiring manager, recruiter, interviewers) for that role, shown to the user as persona cards. Use when the user pastes a job link or job description text.
---

# Capture a job and define who will judge it

`WRITEPITCH_ROOT` means the WritePitch folder: two levels above this file (Claude Code: `${CLAUDE_PLUGIN_ROOT}`; Gemini CLI: the extension folder; Codex and Antigravity: the installed plugin folder).

Read `WRITEPITCH_ROOT/skills/writepitch/SKILL.md` and `WRITEPITCH_ROOT/skills/writepitch/references/personas.md` first.

## 1. Capture the full posting

- Fetch the URL in `$ARGUMENTS`, or take the pasted text.
- Prefer the company's own careers page or its ATS (Greenhouse, Lever, Ashby, Workday, SmartRecruiters). If the link is an aggregator, look for the official posting and say which one you used.
- If the page cannot be read (JavaScript-only, blocked), try a browser tool if one is available. Otherwise ask the user to paste the full text. **Never proceed on a summary.**
- Save the whole posting word for word to `jobs/<company>-<role-slug>/JD_VERBATIM.md` using `WRITEPITCH_ROOT/templates/_job/JD_VERBATIM.md`: overview, responsibilities, requirements, preferred, pay, location, benefits, EEO text and any application questions. Header: URL, date captured, how captured, whether verified on the official site.
- Postings get taken down. Save it today even if the user has not decided.

## 2. Quick fit read

From the facts and `facts/gaps.md`, give a one-paragraph honest fit: score 1 to 10, the two strongest matches, the main gap, and any hard filter (location, authorization, level) that fails.

## 3. Build the panel → `jobs/<job>/panel.md`

Follow `personas.md`: place the role on a ladder, fill the panel, adjust for the JD's "reports to" line, company stage and industry, and write a persona card for each reviewer with its weight, using `WRITEPITCH_ROOT/templates/_job/panel.md`. End with the hardest audience for this candidate and why.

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

## 4. Track it

Add a row to `tracker/application_tracker.md` in state TARGET (or the state the user names) with the official link, fit score and the JD file name. Never mark it applied.

## 5. Next step

Offer `writepitch-outline` for this job.
