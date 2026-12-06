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
