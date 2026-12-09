---
name: writepitch-outreach
description: Find the people around a job the user is pursuing (likely hiring manager, named recruiters, search firms, peers and the user's own connections), rank the warmest paths in, and draft short notes the user sends themselves. Uses public business sources and the user's own connections export only. Use when the user asks who to contact about a role, wants a referral, or wants an outreach note.
---

# Find people and warm paths for a job

`WRITEPITCH_ROOT` means the WritePitch folder: two levels above this file (Claude Code: `${CLAUDE_PLUGIN_ROOT}`; Gemini CLI: the extension folder; Codex and Antigravity: the installed plugin folder).

Read `WRITEPITCH_ROOT/skills/writepitch/SKILL.md` first.

## Inputs

- `jobs/<job>/JD_VERBATIM.md` and `jobs/<job>/panel.md` (the hiring manager persona tells you which title to look for).
- `network/connections.csv` if the user supplied one (see "Your connections").
- `network/contacts.md` (people already found, so you never repeat a search or a note).
- `facts/experience_facts.md`, `facts/stories.md`, `rules/wording_rules.md`, `rules/style_rules.md` for any draft.
- `tracker/application_tracker.md` for the role's state.

If the job has no folder yet, ask for the posting and run `writepitch-jd` first.

## Ground rules

1. **Public business sources only.** Company team and leadership pages, engineering blogs and talks, press releases, conference speaker lists, the posting itself (some name the recruiter or hiring manager), public professional profiles found by web search, and public search-firm pages.
2. **Never use** data brokers, people-search sites, contact-enrichment tools or anything that sells personal data. Never look up personal emails, home addresses, phone numbers or family details. Never test an address by sending mail to it.
3. **Never log in, create accounts, send, connect, follow or message anyone.** The user sends every note. In browser mode, read only pages the user has open or asks you to open, one at a time, in a new tab. No bulk scraping. Stop if a site's terms, a login wall or a captcha get in the way.
4. **Label every contact detail:**
   - `PUBLISHED`: the person or company published it. Give the source URL.
   - `PATTERN GUESS`: a work email guessed from a published company pattern. Say what the pattern is based on, mark it unverified, and suggest a profile message first.
   - `NONE FOUND`: say so. Do not guess a name.
   - `USER LIST`: from a list the user supplied (see `firms`).
5. **Every claim about a person is a guess until confirmed.** Write "likely hiring manager" unless the posting or the company names them. Never assert someone's role from a stale page; give the page date when you can.
6. **Drafts follow the facts and the style rules.** One or two confirmed facts that match the role, one clear ask, under 100 words for a note and under 300 characters for a connection request. Run `python3 WRITEPITCH_ROOT/scripts/style_scan.py` on each draft and fix what it flags.

## Steps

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

## Modes

- **job <job> (default):** the steps above, for one posting.
- **firms:** a search-firm and recruiter round not tied to a posting, useful for senior roles where many searches are retained. Find firms with a practice that matches the user's function, level, industry and location from the firms' own public pages (practice area, partner bios, location). Pick one named person per firm. Draft one short email per person (who the user is in two lines, two or three confirmed facts, the roles and locations they want, an attached resume version), each sent separately, never as a group. Record them in `network/contacts.md` with path type SEARCH FIRM and a follow-up date 10 days out. If the user supplies a contact list they licensed or exported themselves, label those details `USER LIST` and do not re-verify them through other tools.
- **map:** the network map across every target company, built before any role opens (see "Network map" below).
- **network:** people to reconnect with who are not tied to a posting: former managers, former colleagues now at target companies, and people at companies on `scout/target_companies.md`. Suggest a short catch-up note with no ask in the first line.

## Network map (`map`)

1. Check that `network/connections.csv` exists and is less than about three months old; if not, ask for a fresh export (see "Your connections"). Make sure `scout/target_companies.md` lists the companies the user wants.
2. Run `python3 WRITEPITCH_ROOT/scripts/network_map.py <workspace> --function <the user's function>` (engineering, product, data or design). It runs locally, makes no network calls and writes `network/map.md`: a heat score per target company, the best people to reconnect with and why, people at past employers, companies where the user knows several people but which are not on the target list, and partial name matches to confirm.
3. Read the map with the user. Confirm or reject the partial matches by adding lines to `network/company_aliases.md`, then rerun. Offer to add the "not on your target list" companies to `scout/target_companies.md` if they fit the profile.
4. **Weekly reconnect plan.** Pick about five people a week, best first: leaders in the user's function at the warmest companies, then recruiters, then engineers and managers, then former colleagues who can introduce. For each, draft a low-ask catch-up note: a real reason to get in touch (shared history, something they published), one line on what the user is doing now, and no job request in the first message. Long-dormant connections (two or more years) get a warmer, more personal opening. Record them in `network/contacts.md` with path type CONNECTION and status DRAFTED, with a target send date. The daily plan picks them up.
5. **Second degree.** The export lists only first-degree connections. For cold companies, ask the user who might know someone there, or, in browser mode, read the user's own people search for that company filtered to second-degree connections, one page at a time, and note the shared connection who could introduce.
6. Rerun the map when the export, the target list or the aliases change, and after each scout run that adds companies.

## Status changes

FOUND → DRAFTED → SENT → REPLIED → INTRO MADE / REFERRED → CLOSED. Change to SENT or later only when the user says so, and record the date and "user said". When the user says a note was sent, set the follow-up date in the tracker's "Next actions" list.

## Your connections

The best source is the user's own export of their connections (for example, LinkedIn: Settings, Data privacy, Get a copy of your data, Connections). It arrives as a CSV with first name, last name, company, position and connected-on date. Save it as `network/connections.csv` in the workspace. It stays on the user's machine and is never copied anywhere else. Re-ask for a fresh export every few months.

## Output

Show the user: the ranked paths in a short table (person, why, how to reach, label, source), the drafts, and the order and timing. End with what you could not find.
