---
name: writepitch-scout
description: Find new job postings that match the user's WritePitch search profile, verify each on the company's own careers page or ATS, rate fit against the fact base, log what was seen and add strong matches to the tracker. Runs on demand, can be set up to run daily, and can use a browser tool on job sites the user is signed into. Use when the user asks for new roles or a job digest.
---

# Scout verified roles

`WRITEPITCH_ROOT` means the WritePitch folder: two levels above this file (Claude Code: `${CLAUDE_PLUGIN_ROOT}`; Gemini CLI: the extension folder; Codex and Antigravity: the installed plugin folder).

Read `WRITEPITCH_ROOT/skills/writepitch/SKILL.md` first.

## Setup (`writepitch-scout setup`)

Ask, in one short group:
1. **How to search.**
   - *Web mode:* web search and fetch only. Works anywhere.
   - *Browser mode:* uses a browser tool connected to the user's own browser (for example the Claude in Chrome extension, or a browser MCP server in Codex or Gemini CLI), so the scout can open job sites the user is signed into (LinkedIn, niche boards, alumni boards) and their saved searches. On the first run, the user shows it which saved searches or alerts matter; record those URLs in `scout/target_companies.md` under "Saved searches".
2. **How often.** On demand, or daily. For daily, use the scheduled-task feature of the user's tool if it has one (for example scheduled tasks in Claude, or a cron job that runs the CLI non-interactively, such as `claude -p`, `gemini -p` or `codex exec`), with the prompt "Run the writepitch-scout skill for the workspace at <path> and give me the digest." If none is available, the user runs the scout each morning.
3. **Seed companies.** Ask for 10 to 30 companies they would like to work for, and add similar ones from their industries and stage preferences. Write them to `scout/target_companies.md` with the careers page or ATS board URL for each.

## Each run

1. **Load state.** Read `profile/search_profile.md`, `tracker/application_tracker.md`, `tracker/closed_ledger.md`, `scout/scout_seen.md`, `scout/target_companies.md` and `facts/gaps.md`. Never report as new anything already tracked, seen, closed or excluded.
2. **Search two ways.**
   - *Company first:* check a rotating slice of the target companies' careers pages or ATS boards (Greenhouse, Lever, Ashby, Workday, SmartRecruiters) for matching titles.
   - *Board queries:* searches such as `site:boards.greenhouse.io "<title>" <location or remote>`, the same for Lever, Ashby and Workday, then general boards (for example LinkedIn Jobs, Indeed, Wellfound, Built In, Dice, Welcome to the Jungle, the monthly Hacker News "Who is hiring" thread, and niche boards for the user's field; for director level and above, executive boards and search-firm listings). Read only what each site shows to the public or to the user's own signed-in browser, and respect each site's terms. In browser mode, open the user's saved searches in a new tab.
3. **Verify before rating.** A role is VERIFIED only if it is on the company's own careers page or ATS, shows a live apply button or a posted date within about 60 days, and passes the user's location, authorization and level filters. Aggregator-only or unreadable postings are UNVERIFIED: list them on one line, never rate them.
4. **Rate fit** 1 to 10 against the facts and gaps: 8 to 10 strong on level, domain and requirements; 6 to 7 good with named gaps; 4 to 5 stretch; below 4 omit. Give one line on why and the main gap. Note company health signals you can find (stage, size, recent layoffs or leadership churn) and label them as public news.
5. **Update files.** Append every role reviewed to `scout/scout_seen.md` (date, company, title, link, VERIFIED or not, fit). Add verified roles rated 6 or more to the tracker as TARGET with the official link. Add newly found companies to `scout/target_companies.md`, and if any were added and `network/connections.csv` exists, rerun `python3 WRITEPITCH_ROOT/scripts/network_map.py <workspace>` so the map stays current.
6. **Digest.** Start with one line ("3 new verified roles; 1 strong match"). Then follow-ups and reminders due (the `writepitch-plan` list, short form). Then each new role, best first: title, company, location, link, fit, why and main gap. For each role rated 7 or more, add one line on the warmest path you can see (the company's row in `network/map.md`, a recruiter named on the posting) and suggest `writepitch-outreach`. Then the unverified line. End with what was searched and any site that blocked access.

## Limits

- Never apply, create accounts, message anyone or mark anything applied.
- If a site blocks automated access, do not work around it; use another source and say so.
- In browser mode, work in a new tab, read pages as text, and stop and ask if a login or captcha appears.
