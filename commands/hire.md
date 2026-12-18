---
description: Turn YouTube videos (links, a playlist or a channel) into a new AI employee
argument-hint: <YouTube links or channel> - <the job> [full]
---
Hire a new employee from: $ARGUMENTS

If `~/YouTube-Staff/ROSTER.md` is missing, run the /setup steps first. If no links are given, show `${CLAUDE_PLUGIN_ROOT}/starter-jobs.md`, suggest /scout, and stop.

**Mode.** Quick unless the arguments say `full`. Tell the user which, in one line:
- **Quick** (about 10-15 min): 3-5 videos, the most recent that fit the job. Step 10: one cold run only, saved as the example file; skip the drift review and the ten-tag audit. Tell the user they can rebuild it as full later with `/hire <same links> - <job> full`.
- **Full** (20-60 min): 8-15 videos and every step as written.

Follow the `youtube-to-agent` skill in this plugin (`${CLAUDE_PLUGIN_ROOT}/skills/youtube-to-agent/SKILL.md`) from Step 0 to Step 11, with these settings:

- Tool: `"${CLAUDE_PLUGIN_ROOT}/skills/youtube-to-agent/scripts/yt2agent"`.
- Work folder: `~/YouTube-Staff/yt2agent-work/<slug>/`, not the current project. Builds stay there for good, because installed employees read their depth files from it.
- If no job is given, ask the one Step 1 question: "After this I can hand it ___ and get ___."
- After every fetch, check the first `[0:00]` line of each transcript. If an English video came back in another script or language, it got a machine-translated caption track: fetch it again with `--whisper always` into a scratch folder and copy its transcript back.
- Install at user scope unless the user says otherwise. Ask "Install it?" in one line before installing.
- The build sounds like the creators, not the user. Do not blend `me.md` into it.

After install, add or replace its row in `~/YouTube-Staff/ROSTER.md`: name, skill or agent, job line, creators, video count, the channel/playlist URL (or "links") in Source, today's date in Updated. Also append `<YYYY-MM-DD> | <name> | hired (<mode>, <n> videos) |` to `~/YouTube-Staff/log.md`.

End with: one example `/ask` question for it, and "Use it on your phone: /phone <name>".
