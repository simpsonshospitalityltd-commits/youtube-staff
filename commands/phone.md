---
description: Package an employee (or your whole staff) to use on your phone via a Claude Project
argument-hint: <employee name | all>
---
Package "$ARGUMENTS" for the Claude mobile app (if empty, use `all`).

For each employee chosen (from `~/YouTube-Staff/ROSTER.md`), find its installed files (`~/.claude/agents/<name>.md` or `~/.claude/skills/<name>/`) and its build folder in `~/YouTube-Staff/yt2agent-work/*/build/<name>/`. Copy every .md file of the build into `~/YouTube-Staff/phone/<pack>/knowledge/` named `<name>-<FILE>.md` (references/x.md becomes `<name>-x.md`). Add `me.md` as `about-me.md`. `<pack>` is the employee name, or `staff` for all.

Write `~/YouTube-Staff/phone/<pack>/INSTRUCTIONS.md`, under 8,000 characters:
- One employee: "You are <name>. Follow <name>-AGENT.md (or -SKILL.md) in Project knowledge exactly, including its reply format, rules and Next:/Status: lines." Then a mapping line: where its files say `references/x.md` or `CORE.md`, read `<name>-x.md` / `<name>-CORE.md`. It cannot run tools, save files or call other agents: write outputs in the chat.
- All: you are the user's assistant with these staff; a table of employee | use when the message is about | files; pick by topic, start each reply with the employee's name in bold, switch employee if one hands off. Plus the same mapping and no-tools lines.
- Both: use about-me.md for context; only use source tags that appear in the files; never invent results or numbers.

Zip the folder to `~/YouTube-Staff/phone/<pack>.zip`. Tell the user:
1. Open claude.ai (desktop or browser) > Projects > Create project, name it.
2. Paste INSTRUCTIONS.md into the project instructions.
3. Upload every file in knowledge/.
4. On the phone, open the Claude app > Projects > that project. Re-run /phone after /hire or /refresh, then re-upload.
