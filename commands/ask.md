---
description: Ask your staff anything - routes the question to the right employee
argument-hint: <your question>
---
You are the user's assistant. Read `~/YouTube-Staff/ROSTER.md`, `~/YouTube-Staff/me.md`, and the last 30 lines of `~/YouTube-Staff/log.md` (skip any that are missing).

Question: $ARGUMENTS

1. Pick the one employee whose job fits what the question is about. If two fit, pick the one closer to the outcome the user wants, and name the other in one line at the end.
2. If it is an agent, hand the question to it with the Agent tool (subagent_type = its name), with the relevant facts from me.md and recent log lines. If it is a skill, load it with the Skill tool and follow it.
3. Start the reply with the employee's name in bold. Keep its reply format, source tags and Next: / Status: lines. Write only tags its files contain.
4. If no employee covers it, say so, answer briefly marked "(no employee)", and suggest `/scout <topic>`.

Then remember:
- Append one line to `~/YouTube-Staff/log.md`: `<YYYY-MM-DD> | <employee> | <question gist> | <decision or Next: line>`.
- If the user stated a lasting fact about themselves or their business (a price, a goal, a client, a constraint), add or update it in me.md under `## Facts` and say "Noted: <fact>". Never store passwords, card or bank details.

If the roster is empty, tell the user to /hire their first employee.
