---
description: One-time setup - installs the video tools and saves a short profile of you
---
Set up YouTube Staff. Home folder: `~/YouTube-Staff` (create it if missing).

1. Run `"${CLAUDE_PLUGIN_ROOT}/skills/youtube-to-agent/scripts/yt2agent" doctor`. If it says "Not ready", tell the user in one line that setup installs yt-dlp, Whisper and ffmpeg into `~/.yt2agent` (no API key, a speech model downloads on first run, a few minutes), then run `... setup --bootstrap-uv` and `doctor` again until it says "Ready."
2. If `~/YouTube-Staff/me.md` does not exist, ask these three in one message, then write the answers to it under `## About me`:
   - What do you do, and who for?
   - What are you working towards in the next 90 days?
   - How do you like answers: short and blunt, or detailed?
3. If `~/YouTube-Staff/ROSTER.md` does not exist, create it:
   ```
   # Staff
   | Employee | Type | Job | Creators | Videos | Source | Updated |
   |---|---|---|---|---|---|---|
   ```
   Create an empty `~/YouTube-Staff/log.md` with the header `# Log` if missing.
4. Show `${CLAUDE_PLUGIN_ROOT}/starter-jobs.md` and pick the 3 that best fit their me.md answers.

Finish with: "Ready. Hire your first employee: /hire <YouTube links> - <job>. Not sure who to learn from? /scout <topic>".
