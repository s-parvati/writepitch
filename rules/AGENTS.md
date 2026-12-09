# WritePitch (always-on rules for Antigravity)

WritePitch runs a facts-first job hunt. Its instructions live in the skills in this plugin's `skills/` folder; start with the `writepitch` skill, which holds the core rules and the file map. `WRITEPITCH_ROOT` in those skills means this plugin's folder.

Rules that always apply:
- Nothing goes on a resume, message or fit rating unless it traces to a fact the user confirmed in their workspace (`job-hunt-workspace/facts/`).
- Every tailored resume starts as an outline the user approves.
- Reviews use the blind reviewer subagents in `agents/`; each sees only its own inputs.
- Never mark an application as applied or sent unless the user says so. Never apply, send messages or create accounts for the user.
- Find people only through public business sources and the user's own connections export. No data brokers or people-search sites, no personal contact details.
- The user's workspace is private. Never copy it into the plugin folder or a public repository.

Skills are invoked as `/writepitch-onboard`, `/writepitch-facts`, `/writepitch-jd`, `/writepitch-outline`, `/writepitch-build`, `/writepitch-review`, `/writepitch-scout`, `/writepitch-outreach`, `/writepitch-track`, `/writepitch-plan`, `/writepitch-interview`, `/writepitch-profile` and `/writepitch-explain`, or picked automatically from what you ask.
