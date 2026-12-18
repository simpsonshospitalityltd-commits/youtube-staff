---
description: Teach an employee the creator's newest videos
argument-hint: <employee name>
---
Refresh "$ARGUMENTS" (if empty, show /staff and ask which).

1. Find its row in `~/YouTube-Staff/ROSTER.md` and its work folder in `~/YouTube-Staff/yt2agent-work/`. If Source is "links", ask the user for new video links and use those.
2. Tool: `"${CLAUDE_PLUGIN_ROOT}/skills/youtube-to-agent/scripts/yt2agent"`. Run `list "<source>" --since <Updated date> --min-minutes 4` and keep titles that fit the job line. None: say "Up to date" and stop.
3. Following the youtube-to-agent skill (`${CLAUDE_PLUGIN_ROOT}/skills/youtube-to-agent/SKILL.md`): fetch them into the same corpus (with the translated-caption check from /hire), write notes for each, update CORE.md and then the build copy. The newest source wins where they disagree about something that changes over time.
4. `check` (draft, then full after one cold run) must print PASSED, then reinstall with `install ... --corpus ... --force`.
5. Update the row's Videos and Updated, append `<YYYY-MM-DD> | <name> | refreshed (+<n> videos) |` to the log, and tell the user what changed in 3 bullets with tags.
