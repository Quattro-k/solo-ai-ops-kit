# Daily operations

## Morning: read the quotas, then allocate

Agent seats run on subscription quotas that reset on different clocks
(hourly windows, weekly windows, monthly credits). Every morning:

1. Read the current usage of every seat (see
   `templates/usage-snapshot.md`).
2. Decide where today's heavy work goes. Keep assignments fixed by
   quality; spend *surplus* quota on raising the model/effort of the seat
   that has it, instead of shuffling tasks between seats.
3. Never read a low weekly number right after an external reset as
   "surplus". Check the burn rate first.
4. Hand the executor a short allocation note. Setting changes are the
   executor's hands, not the analyst's.

A warning from experience: if the reading step itself needs a human
approval click every morning, it will silently stop happening. Give the
reading job to a seat that can read without asking.

## Handovers

Cross-seat work travels as documents, not chat messages:

- A request states the outcome, the limits, and what "done" looks like.
- A completion report states what was done, per item, including failures.
  One bad item never blocks the rest of the batch.
- A relayed message is a relay, not an approval. Approvals follow the
  grading in `fleet-design.md`.

## Nightly sweep

Once a night, one seat sweeps the shared folders and the state boards:

- Pick up new requests and completion reports by *modification* time,
  not creation time.
- Check that each board's header (status / owner / last updated) matches
  its latest log entries, and fix it in place.
- Forward anything a seat has left unprocessed, and nudge projects that
  have been stalled for more than 24 hours.
- Surface only real decision items to the owner in the morning. Leaks and
  delays are fixed silently; progress is what gets reported.

## Publish checks

Anything scheduled to go out automatically gets a check shortly after
its slot:

1. Confirm through the platform's own API/connector — never by scraping
   the public site, which risks the account.
2. Record the published ID and the exact publication time, converting
   time zones explicitly. (Connector timestamps are not always in the
   zone they appear to be; verify the convention once, in writing, and
   apply it forever.)
3. If the item is missing, report only that. Do not repost on your own:
   a scheduling platform may still deliver it, and a duplicate is worse
   than a delay. The owner decides the recovery.

Follow-up measurements (24 hours, 7 days) are scheduled at publish
time, not remembered later.

## Stall recovery

Work stalls silently more often than it fails loudly. The standing
rule: if a seat's worker has been stuck for over 24 hours, another seat
issues a restart instruction through the shared folder. Restarts are
small and specific — re-run one item, switch the seat assignment for
one task, or split the blockage into "needs approval" (waits for the
owner) and "can proceed" (proceeds). Approval-requiring operations are
never smuggled into a restart instruction.
