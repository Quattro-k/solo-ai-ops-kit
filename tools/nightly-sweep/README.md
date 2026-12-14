# nightly-sweep

The nightly sweep from `docs/daily-operations.md`, as a runnable
checklist instead of prose. It is read-only: it prints findings, and a
seat (or the owner) decides what to fix. Exit code 0 means a quiet
night; 1 means something was flagged.

Three checks:

1. **Mailbox pickup by modification time.** Files in the shared
   request/report folders modified within the look-back window,
   newest first. Modification time, not creation time — a completion
   report appended to an old file is new work in an old file, and a
   creation-time scan misses exactly that. Use `--exclude-prefix` for
   files written by seats whose output is not yours to pick up.
2. **Stale board headers.** A state board (see
   `templates/state-board.md`) whose header `Last updated` is older
   than the newest timestamp in its own Log. Other seats read the
   header first, so a fresh log under a stale header misleads the
   whole fleet.
3. **Stalls.** Boards still `in progress` or `waiting` whose header
   has not moved past the stall threshold (default 24 hours). The
   finding names the ball holder, so the restart instruction can be
   small and specific.

## Example

```console
$ python3 nightly_sweep.py \
    --mailbox ~/shared/requests --mailbox ~/shared/results \
    --boards ~/shared/state-boards \
    --exclude-prefix other-seat-
# Nightly sweep — 2026-12-14 03:00

## Mailbox files modified since 2026-12-13 03:00
- 2026-12-13 22:41  ~/shared/results/report-pricing.md

## State boards
- ~/shared/state-boards/content.md: ok
- ~/shared/state-boards/store.md: stalled: status 'waiting', header
  untouched since 2026-12-11 09:00 (ball: executor)
```

## Notes

- Board headers must follow `templates/state-board.md`
  (`Status` / `Ball (current owner)` / `Last updated`, log lines
  starting `- YYYY-MM-DD HH:MM`). Missing or unparseable fields are
  reported as findings, not silently skipped.
- The sweep reports; it never edits a board, forwards a report, or
  restarts work by itself. Those are seat actions with their own
  approval grading (see `docs/fleet-design.md`).
- Run the tests with `python3 test_nightly_sweep.py`.
