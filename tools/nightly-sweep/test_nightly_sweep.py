#!/usr/bin/env python3
"""Tests for nightly_sweep.py. Run: python3 -m pytest test_nightly_sweep.py
(or plain python3 test_nightly_sweep.py)."""

import os
import tempfile
from datetime import datetime, timedelta
from pathlib import Path

import nightly_sweep as sweep

NOW = datetime(2026, 12, 14, 3, 0)


def board(status, updated, log_lines=()):
    log = "\n".join(f"- {ts} seat: did a thing" for ts in log_lines)
    return (
        "# State board: example\n\n"
        f"- Status: {status}\n"
        "- Ball (current owner): analyst\n"
        f"- Last updated: {updated}\n\n"
        f"## Log\n\n{log}\n"
    )


def write(tmp, name, text):
    path = Path(tmp) / name
    path.write_text(text, encoding="utf-8")
    return path


def test_recent_files_uses_modification_time():
    with tempfile.TemporaryDirectory() as tmp:
        fresh = write(tmp, "report.md", "done")
        old = write(tmp, "old.md", "done long ago")
        other_seat = write(tmp, "other-report.md", "not mine to pick up")
        for path, when in ((fresh, NOW - timedelta(hours=2)),
                           (old, NOW - timedelta(hours=50)),
                           (other_seat, NOW - timedelta(hours=1))):
            os.utime(path, (when.timestamp(), when.timestamp()))
        found = sweep.recent_files([tmp], NOW - timedelta(hours=24), ["other-"])
        assert [p.name for _, p in found] == ["report.md"]


def test_stale_header_flagged():
    with tempfile.TemporaryDirectory() as tmp:
        path = write(tmp, "board.md", board(
            "in progress", "2026-12-13 10:00", ["2026-12-13 22:30"]))
        findings = sweep.check_board(path, NOW, timedelta(hours=24))
        assert any("stale header" in f for f in findings)


def test_stalled_board_flagged_but_done_board_is_not():
    with tempfile.TemporaryDirectory() as tmp:
        stalled = write(tmp, "a.md", board("waiting", "2026-12-11 09:00"))
        done = write(tmp, "b.md", board("done", "2026-12-01 09:00"))
        assert any("stalled" in f for f in
                   sweep.check_board(stalled, NOW, timedelta(hours=24)))
        assert sweep.check_board(done, NOW, timedelta(hours=24)) == []


def test_missing_header_field_flagged():
    with tempfile.TemporaryDirectory() as tmp:
        path = write(tmp, "board.md", "# State board: x\n\n- Status: done\n")
        findings = sweep.check_board(path, NOW, timedelta(hours=24))
        assert any("Ball" in f for f in findings)


def test_healthy_board_is_quiet():
    with tempfile.TemporaryDirectory() as tmp:
        path = write(tmp, "board.md", board(
            "in progress", "2026-12-13 23:00", ["2026-12-13 23:00"]))
        assert sweep.check_board(path, NOW, timedelta(hours=24)) == []


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"ok {name}")
