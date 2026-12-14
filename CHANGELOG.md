# Changelog

## 2026-12-14

- Added `tools/nightly-sweep/`: the nightly sweep checklist as a
  runnable, read-only script — mailbox pickup by modification time,
  stale state-board header detection, and stall flagging past 24
  hours, with tests. (Roadmap item from `docs/use-cases.md`.)

## 2026-12-07

- Added `templates/per-item-delegation.md`: a delegation format that
  keeps a batch moving one item at a time when individual items fail.
- Added `docs/use-cases.md`: four worked scenarios (listing-watch
  pipeline, multi-seat content production, cross-seat fact-checking,
  quota-aware scheduling) and a roadmap.
- Added `templates/examples.md`: filled state-board and handover
  examples.
- `docs/fleet-design.md`: added "Seats are products, and products are
  replaceable", the signal mechanism, and known failure modes.
- `docs/daily-operations.md`: added the publish-check loop and the
  stall-recovery protocol.
- README: rewritten around concrete use cases; status section added.

## 2026-12-06

- Initial public version: fleet design, daily operations, three
  templates, and the Yu-Pack split tool.
