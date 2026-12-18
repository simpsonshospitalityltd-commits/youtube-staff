# YouTube Staff

Hire AI employees from the YouTube creators you already learn from. Give it a channel or a few videos and a job; it watches every video, writes down the method, and becomes a staff member that does that job, citing the video and minute behind every rule.

## Needs
- Claude Code (any paid Claude plan)
- Mac or Linux with Python 3.9+. Windows works through WSL.
- About 3 GB free disk space for the video tools and speech model

## Install (2 minutes)
1. Unzip this folder somewhere it can stay, e.g. your home folder, so it ends up at `~/youtube-staff`.
2. In Claude Code run:
   ```
   /plugin marketplace add ~/youtube-staff
   /plugin install youtube-staff@youtube-staff
   ```
3. Restart Claude Code, then run `/setup`.

**Using VS Code?** Type the same two `/plugin` lines into the Claude panel. If the panel doesn't accept them, open VS Code's terminal (Terminal > New Terminal) and run:
```
claude plugin marketplace add ~/youtube-staff
claude plugin install youtube-staff@youtube-staff
```
(No `claude` command? Install it once: `curl -fsSL https://claude.ai/install.sh | bash`.)
Then reload VS Code (Cmd/Ctrl+Shift+P > "Reload Window") and type `/setup` in the Claude panel. It installs once and works in both VS Code and the terminal.

## Commands
| Command | What it does |
|---|---|
| `/setup` | One-time: installs the video tools, asks 3 questions, suggests starter jobs |
| `/scout <topic>` | Finds the best creators and videos to learn a job from |
| `/hire <links> - <job>` | Turns videos into a new employee. Quick (~10-15 min) by default; add `full` for the deep build |
| `/staff` | Lists your employees and what each one does |
| `/dashboard` | Opens a page tracking every employee: times used (through /ask or called directly), last used, open next steps, who needs a refresh |
| `/ask <question>` | Sends your question to the right employee; remembers decisions and facts about you |
| `/today` | Morning check-in: today's one priority and first step |
| `/refresh <name>` | Teaches an employee the creator's newest videos |
| `/phone <name or all>` | Packs your staff into a Claude Project to use on your phone |
| `/fire <name>` | Removes an employee |

Example: `/hire https://www.youtube.com/@somecreator - review my sales calls and tell me what to fix`

## Good to know
- A quick hire takes about 10-15 minutes; a full hire 20-60. `starter-jobs.md` has 10 ideas to start from. Videos without captions are transcribed on your machine, which is slower.
- Everything stays on your computer until you choose /phone. Your staff, notes and log live in `~/YouTube-Staff`.
- Employees only say what their videos say. Ask something the videos never covered and they tell you so instead of making it up.
- Build employees for your own use. The videos belong to their creators, so don't sell or share what you build from them.

## Credits
The video-to-agent engine is youtube-to-agent by Jens Heitmann, MIT licence (see `skills/youtube-to-agent/LICENSE`).
