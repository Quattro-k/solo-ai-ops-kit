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
