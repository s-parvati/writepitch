# Privacy

- Your workspace holds personal data: your history, numbers, contacts and applications. It lives on your machine, in a folder you choose, outside the plugin folder.
- The plugin repository contains only generic templates and a fictional example. Never commit your workspace. The `.gitignore` excludes common workspace folder names, and onboarding checks this for you.
- Reviewers are subagents in your own Claude Code session. Nothing is sent anywhere except the model calls your session already makes.
- Scouting uses public sources: company careers pages, public ATS boards and general web search. In browser mode it uses sites you are already signed into, in a tab you can watch. It does not scrape people-search or contact-enrichment sites, does not work around blocks, and stops at logins and captchas.
- Contact details of other people (recruiters, hiring managers) are recorded only from public business sources and only for your own outreach. WritePitch does not use data brokers, people-search or enrichment tools, and does not collect personal emails, phone numbers or addresses. Guessed work emails are labelled as guesses and never tested.
- If you give it an export of your own connections (for example from LinkedIn), it stays in `network/` in your workspace and is used only to find warm paths into companies you target. The network map and recruiter search scripts run locally and make no network calls. The repo's `.gitignore` blocks any `connections.csv` outside the fictional example.
- Reminders and daily plans run on your machine or in your own tool's scheduler, from your workspace files.
- WritePitch never applies, sends messages or creates accounts for you.
