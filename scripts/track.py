#!/usr/bin/env python3
"""Hook: append one line to ~/YouTube-Staff/usage.log each time a hired employee is used.
Reads the hook event JSON on stdin. Never blocks Claude: any error is swallowed, exit 0, no output."""
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

DEDUPE_SECONDS = 60  # a typed /name usually also fires a Skill call; count it once


def home():
    return Path(os.environ.get("YOUTUBE_STAFF_HOME", "~/YouTube-Staff")).expanduser()


def roster_names(h):
    f = h / "ROSTER.md"
    if not f.exists():
        return set()
    rows = [l.strip().strip("|").split("|")[0].strip() for l in f.read_text().splitlines() if l.strip().startswith("|")]
    return {r.lower() for r in rows[2:] if r}


def employee(event, names):
    """(name, via) or None."""
    tool, inp = event.get("tool_name"), event.get("tool_input") or {}
    if tool in ("Agent", "Task"):
        cand, via = inp.get("subagent_type", ""), "agent"
    elif tool == "Skill":
        cand, via = inp.get("skill", ""), "skill"
    elif "prompt" in event:
        m = re.match(r"\s*/([\w:-]+)", event["prompt"]) or re.search(r"@(?:agent-)?([\w-]+)", event["prompt"])
        cand, via = (m.group(1) if m else ""), "typed"
    else:
        return None
    cand = cand.split(":")[-1].lower()  # plugin-namespaced skills: "plugin:name"
    return (cand, via) if cand in names else None


def record(event, now=None):
    h = home()
    hit = employee(event, roster_names(h))
    if not hit:
        return False
    now = now or dt.datetime.now().replace(microsecond=0)
    log = h / "usage.log"
    if log.exists():
        last = log.read_text().strip().splitlines()[-1:] or [""]
        parts = [p.strip() for p in last[0].split("|")]
        try:
            if parts[1] == hit[0] and (now - dt.datetime.fromisoformat(parts[0])).total_seconds() < DEDUPE_SECONDS:
                return False
        except (IndexError, ValueError):
            pass
    with log.open("a") as f:
        f.write(f"{now.isoformat()} | {hit[0]} | {hit[1]}\n")
    return True


if __name__ == "__main__":
    try:
        record(json.load(sys.stdin))
    except Exception:
        pass
    sys.exit(0)
