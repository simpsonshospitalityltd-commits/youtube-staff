"""Run: python3 tests/test_dashboard.py"""
import datetime as dt
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import dashboard  # noqa: E402

with tempfile.TemporaryDirectory() as d:
    home = Path(d)
    assert "No staff yet" in dashboard.build(home)  # empty home must not crash

    (home / "ROSTER.md").write_text("""# Staff
| Employee | Type | Job | Creators | Videos | Source | Updated |
|---|---|---|---|---|---|---|
| offer-builder | agent | product -> offer | Creator A | 5 | https://youtube.com/@a | 2026-12-01 |
| old-coach | skill | list -> priority | Creator B | 4 | links | 2026-09-01 |
""")
    (home / "log.md").write_text("""# Log
2026-12-01 | offer-builder | hired (quick, 5 videos) |
2026-12-10 | offer-builder | should I raise to <b>£500</b>? | Next: test £500 on 3 leads
2026-12-12 | Offer-Builder | bundle or not? | Next: build bundle
2026-12-12 | today | call 3 leads
not a log line
""")
    page = dashboard.build(home, today=dt.date(2026, 12, 13))
    assert "&lt;b&gt;£500" in page and "<b>£500" not in page  # user text is escaped
    assert "<b>2</b><span>uses this week" in page  # no usage.log yet: falls back to /ask lines; hire and today lines are not uses
    assert "run /refresh old-coach" in page and "<b>1</b><span>need a refresh" in page
    assert "Next: build bundle" in page
print("ok")

# usage.log (from the hook) wins over log.md once it exists
import track  # noqa: E402
import os  # noqa: E402

with tempfile.TemporaryDirectory() as d:
    home = Path(d)
    os.environ["YOUTUBE_STAFF_HOME"] = d
    (home / "ROSTER.md").write_text("| Employee | Type |\n|---|---|\n| offer-builder | agent |\n| coach | skill |\n")
    t0 = dt.datetime(2026, 12, 12, 9, 0, 0)
    assert track.record({"tool_name": "Agent", "tool_input": {"subagent_type": "offer-builder"}}, t0)
    assert not track.record({"tool_name": "Agent", "tool_input": {"subagent_type": "offer-builder"}}, t0 + dt.timedelta(seconds=30))  # deduped
    assert track.record({"prompt": "/coach plan my day"}, t0 + dt.timedelta(minutes=5))
    assert not track.record({"tool_name": "Skill", "tool_input": {"skill": "youtube-staff:coach"}}, t0 + dt.timedelta(minutes=5, seconds=10))  # same use
    assert track.record({"prompt": "hey @agent-offer-builder price check"}, t0 + dt.timedelta(hours=1))
    assert not track.record({"tool_name": "Agent", "tool_input": {"subagent_type": "web-fetch"}}, t0 + dt.timedelta(hours=2))  # not staff
    assert not track.record({"prompt": "/hire some links"}, t0 + dt.timedelta(hours=3))
    page = dashboard.build(home, today=dt.date(2026, 12, 13))
    assert "<b>3</b><span>uses this week" in page
    assert "<dt>Times used</dt><dd>2</dd>" in page and "<dt>Times used</dt><dd>1</dd>" in page
print("ok usage")
