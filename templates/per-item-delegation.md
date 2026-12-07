# Per-item delegation: <batch title>

A delegation format for handing a batch of similar items to another
seat. It keeps the batch moving when one item fails, and it stops the
receiving seat from answering a whole batch with one blanket "can't".

Use it whenever you delegate more than one item at once: price checks,
link verifications, record updates, report runs. Copy this file, fill
the brackets, and send it as the instruction itself — not as a
description of the instruction.

## The instruction

> Work through the items below, one item at a time, in order.
> Do not stop the whole batch on one item's failure. Advance every item
> that can proceed; park the blocked ones with their reason and keep
> going.
>
> Before you start, reply with a short summary of what you understood
> plus a list of anything you still need a judgment on (a criterion, a
> threshold, a choice between options). Start the parts that need no
> judgment at once; wait for the judgment answers on the rest. Do not
> surface a new unknown mid-work that you could have named at the
> start.
>
> If a setting or instruction changes while you work, re-read the
> current saved setting, start a fresh session, and confirm you read
> the new version before acting on it. Do not rely on chat text alone
> after a change.
>
> Do not answer the batch with a blanket "can't" or "no permission".
> Verify item by item. A seat that already completed an item is
> evidence that the item is in scope.

## Scope

- In scope: <what the seat may do, with one example>
- Out of scope: <what it must not do, with one example>

## Items

Write the scope as this list. Name each item, its action, its inputs,
and its limits. Keep one item per row; add rows as needed.

| # | Item | Action | Inputs | Limits |
|---|------|--------|--------|--------|
| 1 | <item> | <what to do> | <what it needs> | <what not to do> |
| 2 | <item> | <what to do> | <what it needs> | <what not to do> |

## Report back

One line per item, with its reason. Never report the batch as a single
"done".

- `done` — <item>, <what was verified, against the real record>
- `waiting` — <item>, <what it is waiting on>
- `blocked` — <item>, <why, and the prescription: the value to set, or
  the decision the owner still owes>

When you claim an item is out of scope, quote the setting line you
relied on. When you claim the batch is complete, read the result back
from the real record first — a file received, or a message arrived, is
not proof the work started.

## Why this format

- A literal per-item list survives a session restart; a chat summary
  does not.
- "Keep going on what can proceed" is written in the instruction, so
  the delegate does not have to guess whether partial progress is
  wanted.
- Per-item statuses make a stalled batch visible at a glance, and give
  the owner one decision per blocked item instead of one vague
  "something failed".
- The unknowns-up-front rule moves judgment questions to the cheapest
  moment: before the work, not after it.
