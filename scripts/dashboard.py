#!/usr/bin/env python3
"""Build ~/YouTube-Staff/dashboard.html from ROSTER.md and log.md. Standard library only."""
import datetime as dt
import html
import os
import sys
import webbrowser
from pathlib import Path

STALE_DAYS = 60


def table_rows(text):
    """Rows of the first markdown table as dicts keyed by header."""
    lines = [l.strip() for l in text.splitlines() if l.strip().startswith("|")]
    if len(lines) < 2:
        return []
    cells = lambda l: [c.strip() for c in l.strip("|").split("|")]
    head = cells(lines[0])
    return [dict(zip(head, cells(l))) for l in lines[2:] if cells(l)[0]]


def log_entries(text):
    """'YYYY-MM-DD | who | what | next' lines; anything else is skipped."""
    out = []
    for line in text.splitlines():
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 3:
            continue
        try:
            day = dt.date.fromisoformat(parts[0])
        except ValueError:
            continue
        out.append({"date": day, "who": parts[1], "what": parts[2], "next": parts[3] if len(parts) > 3 else ""})
    return out


def is_question(e):
    return not e["what"].lower().startswith(("hired", "refreshed")) and e["who"].lower() != "today"


def usage_entries(text):
    """'YYYY-MM-DDTHH:MM:SS | name | via' lines written by track.py."""
    out = []
    for line in text.splitlines():
        parts = [p.strip() for p in line.split("|")]
        try:
            out.append({"date": dt.datetime.fromisoformat(parts[0]).date(), "who": parts[1]})
        except (IndexError, ValueError):
            continue
    return out


def build(home, today=None):
    today = today or dt.date.today()
    roster_f, log_f = home / "ROSTER.md", home / "log.md"
    staff = table_rows(roster_f.read_text()) if roster_f.exists() else []
    log = log_entries(log_f.read_text()) if log_f.exists() else []
    usage_f = home / "usage.log"
    # every use (via /ask or called directly) comes from the hook; older installs fall back to /ask log lines
    uses = usage_entries(usage_f.read_text()) if usage_f.exists() else [x for x in log if is_question(x)]
    e = lambda s: html.escape(str(s))

    week = [x for x in uses if (today - x["date"]).days < 7]
    cards, stale = [], 0
    for s in staff:
        name = s.get("Employee", "")
        asks = [x for x in log if is_question(x) and x["who"].lower() == name.lower()]
        used = [x for x in uses if x["who"].lower() == name.lower()]
        try:
            age = (today - dt.date.fromisoformat(s.get("Updated", ""))).days
        except ValueError:
            age = None
        old = age is not None and age > STALE_DAYS
        stale += old
        last = max((x["date"] for x in used), default=None)
        recent = "".join(f"<li>{e(x['what'])}</li>" for x in sorted(asks, key=lambda x: x["date"])[-3:][::-1])
        cards.append(f"""<article class="card">
<header><h2>{e(name)}</h2><span class="tag">{e(s.get('Type', ''))}</span></header>
<p class="job">{e(s.get('Job', ''))}</p>
<dl><div><dt>Learned from</dt><dd>{e(s.get('Creators', ''))}</dd></div>
<div><dt>Videos</dt><dd>{e(s.get('Videos', ''))}</dd></div>
<div><dt>Times used</dt><dd>{len(used)}</dd></div>
<div><dt>Last used</dt><dd>{e(last or 'never')}</dd></div>
<div><dt>Updated</dt><dd class="{'warn' if old else ''}">{e(s.get('Updated', '?'))}{' - run /refresh ' + e(name) if old else ''}</dd></div></dl>
{f'<ul class="recent">{recent}</ul>' if recent else ''}</article>""")

    nexts = [x for x in log if "next:" in x["next"].lower()][-5:][::-1]
    feed = log[-10:][::-1]
    stat = lambda n, label: f'<div class="stat"><b>{n}</b><span>{label}</span></div>'
    empty = '<p class="empty">No staff yet. Run <code>/hire &lt;YouTube links&gt; - &lt;job&gt;</code> or <code>/scout &lt;topic&gt;</code>.</p>'
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>YouTube Staff</title><style>
:root{{--ink:#16181d;--mute:#6b7080;--line:#e4e6eb;--bg:#f6f7f9;--acc:#e5322d}}
*{{box-sizing:border-box}}body{{margin:0;font:15px/1.5 -apple-system,system-ui,Segoe UI,sans-serif;color:var(--ink);background:var(--bg)}}
main{{max-width:1080px;margin:0 auto;padding:40px 20px}}h1{{margin:0 0 4px;font-size:28px}}.sub{{color:var(--mute);margin:0 0 28px}}
.stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin-bottom:28px}}
.stat{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px}}.stat b{{display:block;font-size:30px}}.stat span{{color:var(--mute)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:16px}}
.card{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:20px}}
.card header{{display:flex;justify-content:space-between;align-items:center;gap:8px}}h2{{margin:0;font-size:18px}}
.tag{{font-size:12px;border:1px solid var(--line);border-radius:99px;padding:2px 10px;color:var(--mute)}}
.job{{color:var(--mute);margin:6px 0 14px}}dl{{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:0}}
dt{{font-size:12px;color:var(--mute)}}dd{{margin:0;font-weight:600}}.warn{{color:var(--acc)}}
.recent{{margin:14px 0 0;padding:12px 0 0 18px;border-top:1px solid var(--line);color:var(--mute);font-size:14px}}
section{{margin-top:32px}}h3{{font-size:16px;margin:0 0 10px}}.list{{background:#fff;border:1px solid var(--line);border-radius:12px;margin:0;padding:6px 16px;list-style:none}}
.list li{{padding:8px 0;border-bottom:1px solid var(--line)}}.list li:last-child{{border:0}}.list time{{color:var(--mute);margin-right:8px}}
.empty{{background:#fff;border:1px dashed var(--line);border-radius:12px;padding:24px}}
</style></head><body><main>
<h1>Your staff</h1><p class="sub">Updated {e(today)}. Re-run <code>/dashboard</code> to refresh.</p>
<div class="stats">{stat(len(staff), 'employees')}{stat(len(week), 'uses this week')}{stat(len(uses), 'uses all time')}{stat(stale, 'need a refresh')}</div>
{'<div class="grid">' + ''.join(cards) + '</div>' if cards else empty}
<section><h3>Open next steps</h3><ul class="list">{''.join(f"<li><time>{e(x['date'])}</time><b>{e(x['who'])}</b> - {e(x['next'])}</li>" for x in nexts) or '<li>None yet</li>'}</ul></section>
<section><h3>Recent activity</h3><ul class="list">{''.join(f"<li><time>{e(x['date'])}</time><b>{e(x['who'])}</b> - {e(x['what'])}</li>" for x in feed) or '<li>None yet</li>'}</ul></section>
</main></body></html>"""


def main():
    home = Path(os.environ.get("YOUTUBE_STAFF_HOME", "~/YouTube-Staff")).expanduser()
    home.mkdir(parents=True, exist_ok=True)
    out = home / "dashboard.html"
    out.write_text(build(home))
    print(out)
    if "--no-open" not in sys.argv:
        webbrowser.open(out.as_uri())


if __name__ == "__main__":
    main()
