# solo-ai-ops-kit

A practical kit for running a one-person operation with a fleet of AI
agents — the methods, the coordination protocol, and the small tools.

One human runs the business. Every other "seat" is an AI agent: a
consultant that plans and reviews, an executor that operates machines and
browsers, an analyst that keeps ledgers and measures results, and an
anticipatory agent that prepares work before it is asked for. The seats
are different products from different vendors. This repository is the
operating system that makes them work as one team instead of four
unrelated chatbots.

## What you can do with this

- **Coordinate several AI agents on one project without collisions.**
  One project has exactly one owner at a time ("one ball"), recorded on a
  shared state board that every seat reads before acting and updates when
  it starts and finishes. See `docs/fleet-design.md`.
- **Hand work between agents as documents, not chat messages.** A request
  states the outcome, the limits, and what "done" looks like; the report
  answers per item, including failures. One bad item never blocks the
  rest of the batch. See `templates/handover.md` and
  `templates/examples.md`.
- **Keep human approval where it matters and nowhere else.** Payments and
  permission changes always need the owner; publishing pre-approved
  content does not; reversible deletes are free, permanent ones are not.
  Graded approvals prevent both accidents and approval fatigue.
- **Run the fleet on subscription quotas without babysitting.** A morning
  usage snapshot per seat, a fixed quality-first allocation, and surplus
  spent on raising a seat's model/effort instead of shuffling tasks.
  See `docs/daily-operations.md`.
- **Detect stalls and recover without the owner.** A nightly sweep picks
  up unprocessed reports by modification time, fixes stale board headers,
  and restarts work that has been stuck for over 24 hours.
- **Survive changing agent products.** The canonical record is plain
  Markdown and simple data in a shared folder. Platforms are replaceable
  seats; the documents are the business.

Concrete end-to-end scenarios are in `docs/use-cases.md`.

## Contents

- `docs/fleet-design.md` — the core design: constrain *manners*, not
  capability; one project, one owner; graded approvals; the signal
  mechanism; known failure modes.
- `docs/daily-operations.md` — the daily rhythm: usage checks, quota
  allocation, handovers, publish checks, stall recovery, nightly sweep.
- `docs/use-cases.md` — worked scenarios: a listing-watch pipeline, a
  multi-seat content pipeline, cross-seat fact-checking, quota-aware
  scheduling.
- `templates/` — copy-paste templates for the state board, work
  handovers, per-item delegation, and usage snapshots, plus filled examples.
- `tools/yupack-split/` — a small real CLI that finds the cheapest way to
  split a shipment into Japan Post Yu-Pack boxes.
- `tools/nightly-sweep/` — the nightly sweep as a runnable, read-only
  script: mailbox pickup by modification time, stale board headers,
  stall detection.

## Status

Actively developed, in the open. The design documents describe the system
as it currently runs; new mechanisms are added as the operation learns
them. See `CHANGELOG.md` and the roadmap at the bottom of
`docs/use-cases.md`.

## Design principles (short version)

1. **Bind manners, not capability.** Agents keep their full abilities;
   what you standardize is behavior: log start/finish, keep one owner per
   project, record every execution in one line.
2. **Grade the approvals.** Payments and permission changes always need a
   human. Publishing pre-approved content does not. Reversible deletes
   are free; irreversible ones are not.
3. **Keep the canonical record in plain documents.** Platforms and agent
   products change every few months. Markdown files and simple data
   survive every migration; platform-specific state does not.
4. **One ball per project.** Every project has exactly one agent who owns
   it right now, written on the state board. Everyone else supports.

## License

MIT. See `LICENSE`.

## About

Maintained by a solo EC operator in Japan who designs store systems and
writes about running a business with AI agents.
