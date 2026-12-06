# Fleet design: running a business with multiple AI agents

This document describes the operating design behind this kit. It comes from
running a real one-person business (an online store plus content sites)
where every seat except the owner is an AI agent.

## The seats

A small fleet has distinct seats, not interchangeable chatbots:

| Seat | Role |
|---|---|
| Owner (human) | Final judgment, approvals, anything irreversible |
| Consultant | Planning, drafting, review — no execution |
| Executor | Runs the machines: browsers, files, scheduled jobs |
| Analyst | Research, ledgers, measurement, reports |

Seats can be different products. What matters is that each project has
exactly one seat that owns it, and everyone can see who that is.

## Rule 1: constrain manners, not capability

Trying to limit what agents *can* do makes them useless. Instead, fix how
they *behave*:

- Write "started" and "finished" on the shared state board — including
  updating the board's header (status / owner / last updated), not just
  appending a log line at the bottom.
- One project, one owner ("one ball"). If you hold the ball, you move it or
  you hand it over explicitly.
- Every execution gets a one-line record. No silent work.
- When seats disagree, they resolve it between themselves first. The owner
  decides only what cannot be resolved and what needs approval.

## Rule 2: grade the approvals

Not every action deserves a human click. Approval fatigue is how real
mistakes slip through.

| Action | Approval |
|---|---|
| Payments, purchases, settlements | Always the owner |
| Expanding access or permissions | Always the owner |
| Publishing content that was already approved | Free |
| Publishing something new to the outside world | Owner checks first |
| Reversible deletion | Free |
| Permanent deletion | Owner checks first |

Instructions from the owner count as the owner's instructions no matter
which seat relays them. Before an irreversible step, the receiving seat
verifies the source and the scope — nothing more, nothing less.

## Rule 3: plain documents are the canonical record

Agent platforms are replaceable; the record is not. Keep the source of
truth in plain Markdown and simple structured data that any seat can read:

- A state board per project (see `templates/state-board.md`)
- Handover notes for cross-seat work (see `templates/handover.md`)
- Usage snapshots for quota-driven tools (see
  `templates/usage-snapshot.md`)

When we migrated platforms, everything that survived was a plain document.
Everything stored only inside a platform was lost. Design accordingly.

## Rule 4: turf follows the canonical files

Who owns a project follows where its main files live:

- Projects whose canonical files live on a local machine belong to the
  seat that operates that machine.
- Projects whose canonical files live with the analyst stay with the
  analyst.
- Shared-folder projects name their owner on the state board.

This one rule prevents most "two agents edited the same thing" accidents.

## Seats are products, and products are replaceable

A seat is a role, not a vendor. In the current fleet the seats happen to
be filled by a chat-based consultant, a local multi-agent executor, a
personal-agent analyst, and an anticipatory agent — from four different
providers. Any of them can be swapped when a better product appears,
because everything the fleet knows lives in the shared documents, not
inside any product.

Adding a seat is a defined procedure, not a vibe:

1. Hand the new seat the fleet design and the state boards. No chat
   history — documents only.
2. Give it read-only work first (research, checks) and compare its
   output against the seat it may replace.
3. Promote it to a ball-holding role only after its start/finish
   logging on the board is reliable.
4. Expect its first week to surface disagreements with existing seats.
   Those are resolved seat-to-seat first; the owner hears only what
   cannot be resolved.

## The signal mechanism

Documents in a shared folder are the transport, but folders do not ring
bells. The fleet uses a lightweight signal: a tiny webhook that carries
only "the newest file in the mailbox changed, and when". A watcher on
the receiving side polls the signal every 30 seconds and wakes the
agent only when something actually changed. The signal carries no
content and no credentials — the document itself is fetched through the
normal shared-folder access.

A slow hourly sweep runs underneath as insurance, in case a signal is
missed. Fast path for latency, slow path for reliability.

## Known failure modes

- **Blanket refusal.** Executor bots often answer a multi-item request
  with "cannot do this" when one item is blocked. Countermeasure: every
  instruction states up front that one failing item never stops the
  batch, and the report is per item.
- **Stale board header.** A seat appends its log line but forgets the
  header, so the board says "not started" under a log that says
  "published". Countermeasure: header updates are part of the same edit,
  and the nightly sweep checks headers against logs.
- **Relay mistaken for approval.** A message passed through another seat
  is treated as the owner's decision. Countermeasure: the graded
  approval table, plus source-and-scope verification before any
  irreversible step.
- **Approval-dependent routines die quietly.** Any daily job that needs
  a human click to start will, some morning, not start. Countermeasure:
  assign such jobs to a seat that can run them without asking, and
  audit for silent gaps, not just errors.
