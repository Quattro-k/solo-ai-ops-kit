#!/usr/bin/env python3
"""Nightly sweep checklist, as a runnable script.

Implements the sweep described in docs/daily-operations.md. It is
read-only: it reports findings, and a seat (or the owner) decides what
to fix. Three checks:

1. Mailbox pickup — files in the shared request/report folders whose
   *modification* time is within the look-back window. Modification
   time, not creation time: a completion report appended to an old
   file is new work in an old file, and creation-time scans miss it.
2. Stale board headers — a state board whose header "Last updated"
   is older than the newest timestamp in its own Log section. The
   header is what other seats read first; a fresh log under a stale
   header is a process bug.
3. Stalls — boards still "in progress" or "waiting" whose header has
   not moved for longer than the stall threshold. Stalled work gets
   a small, specific restart instruction; it does not get forgotten.

Exit code is 0 when nothing is flagged and 1 when anything is, so a
scheduler can tell "quiet night" from "look at this" without parsing
the report.
"""

import argparse
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

HEADER_RE = re.compile(r"^-\s+(Status|Ball \(current owner\)|Last updated):\s*(.+)$", re.M)
LOG_TS_RE = re.compile(r"^-\s+(\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2})", re.M)
ACTIVE_STATUSES = ("in progress", "waiting")


def parse_stamp(text):
    text = text.strip().replace("T", " ")
    for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%d"):
        try:
            return datetime.strptime(text[:16] if fmt.endswith("%H:%M") else text[:10], fmt)
        except ValueError:
            continue
    return None


def recent_files(mailboxes, since, exclude_prefixes):
    """Files modified at or after `since`, newest first."""
    found = []
    for box in mailboxes:
        for path in sorted(Path(box).rglob("*")):
            if not path.is_file():
                continue
            if any(path.name.startswith(p) for p in exclude_prefixes):
                continue
            mtime = datetime.fromtimestamp(path.stat().st_mtime)
            if mtime >= since:
                found.append((mtime, path))
    return sorted(found, reverse=True)


def check_board(path, now, stall_after):
    """Return a list of finding strings for one state board."""
    findings = []
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    header = dict(HEADER_RE.findall(text))

    for field in ("Status", "Ball (current owner)", "Last updated"):
        if field not in header:
            findings.append(f"missing header field: {field}")

    header_stamp = parse_stamp(header["Last updated"]) if "Last updated" in header else None
    if "Last updated" in header and header_stamp is None:
        findings.append(f"unparseable Last updated: {header['Last updated']!r}")

    log_stamps = [s for s in (parse_stamp(m) for m in LOG_TS_RE.findall(text)) if s]
    if header_stamp and log_stamps and max(log_stamps) > header_stamp:
        findings.append(
            f"stale header: Last updated {header_stamp:%Y-%m-%d %H:%M} "
            f"but log reaches {max(log_stamps):%Y-%m-%d %H:%M}"
        )

    status = header.get("Status", "").strip().lower()
    if header_stamp and status in ACTIVE_STATUSES and now - header_stamp > stall_after:
        findings.append(
            f"stalled: status {status!r}, header untouched since "
            f"{header_stamp:%Y-%m-%d %H:%M} (ball: {header.get('Ball (current owner)', '?')})"
        )
    return findings


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--mailbox", action="append", default=[],
                        help="shared request/report folder (repeatable)")
    parser.add_argument("--boards", action="append", default=[],
                        help="state-board file or folder of boards (repeatable)")
    parser.add_argument("--since-hours", type=float, default=24,
                        help="mailbox look-back window (default 24)")
    parser.add_argument("--stall-hours", type=float, default=24,
                        help="active board untouched this long is stalled (default 24)")
    parser.add_argument("--exclude-prefix", action="append", default=[],
                        help="skip mailbox files starting with this prefix, "
                             "e.g. another seat's files that are not yours to pick up")
    parser.add_argument("--now", help="override current time, 'YYYY-MM-DD HH:MM' (for tests)")
    args = parser.parse_args(argv)

    now = parse_stamp(args.now) if args.now else datetime.now()
    if now is None:
        parser.error(f"unparseable --now: {args.now!r}")
    since = now - timedelta(hours=args.since_hours)
    flagged = False

    print(f"# Nightly sweep — {now:%Y-%m-%d %H:%M}")

    print(f"\n## Mailbox files modified since {since:%Y-%m-%d %H:%M}")
    files = recent_files(args.mailbox, since, args.exclude_prefix)
    if files:
        for mtime, path in files:
            print(f"- {mtime:%Y-%m-%d %H:%M}  {path}")
    else:
        print("- (none)")

    print("\n## State boards")
    board_paths = []
    for entry in args.boards:
        p = Path(entry)
        board_paths.extend(sorted(p.glob("*.md")) if p.is_dir() else [p])
    if not board_paths:
        print("- (none given)")
    for path in board_paths:
        findings = check_board(path, now, timedelta(hours=args.stall_hours))
        if findings:
            flagged = True
            for finding in findings:
                print(f"- {path}: {finding}")
        else:
            print(f"- {path}: ok")

    return 1 if flagged else 0


if __name__ == "__main__":
    sys.exit(main())
