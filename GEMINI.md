# WritePitch (Gemini CLI extension)

WritePitch runs a facts-first job hunt. Its instructions live in the skills in this extension's `skills/` folder; start with the `writepitch` skill, which holds the core rules and the file map. `WRITEPITCH_ROOT` in those skills means this extension's folder.

Rules that always apply:
- Nothing goes on a resume, message or fit rating unless it traces to a fact the user confirmed in their workspace (`job-hunt-workspace/facts/`).
- Every tailored resume starts as an outline the user approves.
- Reviews use the blind reviewer subagents in `agents/`; each sees only its own inputs.
- Never mark an application as applied or sent unless the user says so. Never apply, send messages or create accounts for the user.
- The user's workspace is private. Never copy it into the extension folder or a public repository.

Commands: `/writepitch:onboard`, `/writepitch:facts`, `/writepitch:jd`, `/writepitch:outline`, `/writepitch:build`, `/writepitch:review`, `/writepitch:scout`, `/writepitch:track`, `/writepitch:explain`.
