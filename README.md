# solo-ai-ops-kit

A practical kit for running a one-person business with a fleet of AI agents.

I run an online store and several content sites alone, with AI agents as my
only "staff". This repository collects the operating patterns that made that
work: how to split roles between agents, how to hand work over without
losing track, and how to keep human approval where it actually matters.

It also includes a small real tool I use for shipping decisions
(`tools/yupack-split`).

## Contents

- `docs/fleet-design.md` — the core design: constrain *manners*, not
  capability; one project, one owner; a shared state board.
- `docs/daily-operations.md` — the daily rhythm: usage checks, quota
  allocation, handovers, and a nightly sweep.
- `templates/` — copy-paste templates for the state board, work handovers,
  and usage snapshots.
- `tools/yupack-split/` — a CLI that finds the cheapest way to split a
  shipment into Japan Post Yu-Pack boxes.

## Design principles (short version)

1. **Bind manners, not capability.** Agents keep their full abilities; what
   you standardize is behavior: log start/finish, keep one owner per
   project, record every execution in one line.
2. **Grade the approvals.** Payments and permission changes always need a
   human. Publishing pre-approved content does not. Reversible deletes are
   free; irreversible ones are not.
3. **Keep the canonical record in plain documents.** Platforms and agent
   products change every few months. Markdown files and simple data survive
   every migration; platform-specific state does not.
4. **One ball per project.** Every project has exactly one agent who owns
   it right now, written on the state board. Everyone else supports.

See `docs/fleet-design.md` for the full reasoning.

## License

MIT. See `LICENSE`.

## About

Maintained by a solo EC operator in Japan who designs store systems and
writes about running a business with AI agents.
