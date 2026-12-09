# WritePitch in the Gemini app (web and Mac): lite edition

The Gemini app supports **skills**: reusable instructions with attached reference files, run with `/` and their name or picked automatically. (Skills replace Gems; see Google's [transition notes](https://support.google.com/gemini/answer/18560919).) WritePitch ships as one skill for the app.

## Install

1. Download [`dist/gemini-app/writepitch-gemini-app.zip`](../dist/gemini-app/writepitch-gemini-app.zip) and unzip it. You get a `writepitch` folder with `SKILL.md` and seven reference files.
2. In the Gemini **web app** or **Mac app** (Google says creating skills from files works only there for now), open your skills and create a new skill by uploading `writepitch/SKILL.md`.
3. Add the other seven files from the folder to the skill (or upload the whole folder with "Replace skill", which Google documents for updating a skill's files).
4. In any chat, type `/writepitch` and say "help me get started".

Requires a personal Google account (18+); Google says work and school accounts are coming. If the menus differ from these steps, follow [Google's help page](https://support.google.com/gemini/answer/18560919), which is the source of truth.

## What is the same

Onboarding and the fact challenge, the verbatim job posting, the review panel derived for each job, the outline you approve, the build, the fact audit, outreach drafts with labelled contact sources, the tracker, the daily plan, interview prep and the profile review. Same rules: facts first, your wording rules win, nothing is marked applied or sent without your word, WritePitch never contacts anyone.

## What is different

| Full edition (Claude Code, Codex, Gemini CLI, Antigravity) | Gemini app edition |
|---|---|
| Each reviewer is a separate blind subagent | Reviews run in one chat, one reviewer at a time (not fully blind). For a blind review, WritePitch gives you one prompt per reviewer to paste into a new chat |
| Your workspace is a local folder | Your workspace is a "WritePitch workspace" folder in Google Drive (if Drive is connected), or files you keep and attach. WritePitch gives you each updated file in full to save |
| Scripts: style scan, network map, recruiter search, DOCX/PDF rendering | Done by hand by Gemini from the same rules; paste the Markdown resume into Google Docs to export PDF or DOCX |
| Daily scout and plan can run on a schedule | Run them when you want ("find new roles", "what is my plan today"). Google's skill docs do not mention scheduling |

## Keeping it current

The pack is built from the same skills as the full edition by `python3 scripts/build_gemini_app_pack.py`, and a test fails if the committed pack is out of date. After an update, download the new zip and use "Replace skill".
