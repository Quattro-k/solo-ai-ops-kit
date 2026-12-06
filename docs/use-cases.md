# Use cases

Worked scenarios for the fleet design. Each one names the seats involved,
the documents that travel between them, and where the human stays in the
loop. Everything here is mechanism — adapt the domains to your own work.

## 1. Listing-watch pipeline (analyst owns)

**Situation.** A buyer watches several marketplaces for underpriced
items. New listings appear and disappear within hours; judgment calls
(model identification, condition, fair price) matter more than raw
alerts.

**Flow.**

1. A scheduled job scans the saved searches on each marketplace and
   appends new items to the ledger (one record per item, with the main
   image URL captured at detection time — pages vanish, so collect it
   then, not later).
2. The analyst seat scores candidates against written criteria
   (price gap vs. sold-price median, recent price drops, time to
   auction end, rarity) and updates the judgment column. The human's own
   evaluation columns are never touched by agents.
3. A morning report lists only the top candidates, ordered by the
   criteria weights. Purchases and bids are always the owner's separate
   decision.
4. A weekly backup of the ledger goes to the shared folder, so any seat
   can rebuild the working state.

**Why it works.** Criteria are written down, so the owner's corrections
become permanent rules ("a missing back cover is a minor defect, not
junk") instead of one-off fixes.

## 2. Content production across four seats (shared folder, ball moves)

**Situation.** Articles for a content site are produced by a pipeline:
outline → composition review → rewrite → fact check → publish.

**Flow.**

1. The analyst drafts the outline and gathers the facts (search data,
   primary sources).
2. The ball moves to the strongest writing seat, which reviews the
   composition and rewrites to a finished draft. The analyst does not
   vote on the writer's proposals; its job is fact-checking and
   implementation support.
3. Product links are created one at a time in a real browser, and each
   link's destination title and image are verified on the spot. Batch
   transcription of link snippets corrupts opaque IDs — this rule was
   learned the expensive way.
4. The executor publishes through the site's pipeline and verifies the
   live pages on desktop and mobile.
5. Every step writes start/finish on the project's state board,
   including the board header. The owner approves new content once,
   before it goes out; format fixes on approved content are free.

**Why it works.** Each seat does the part it is best at, the ball is
never ambiguous, and the owner is asked only about genuinely new
content.

## 3. Cross-seat fact-checking (consultant + analyst)

**Situation.** A draft contains claims about products: dimensions,
prices, availability. Some links no longer open.

**Flow.**

1. The analyst checks each claim against the live page and records:
   confirmed / corrected (with the right value) / unverifiable (and
   why).
2. Items that no longer open are not silently deleted. The rule the
   owner set: find the same product in a current listing; if the exact
   model is gone, a same-category equivalent that fits the text's
   context may be proposed — flagged as a substitute, never swapped in
   silently.
3. Corrections travel back as an addendum document to the writing seat,
   which applies them. The analyst verifies the result on the live page.

**Why it works.** "Unverifiable" is a first-class result. Absence in an
extraction is never treated as absence on the real page.

## 4. Quota-aware scheduling (all seats)

**Situation.** Each seat runs on a different subscription with different
reset clocks (5-hour windows, weekly windows, monthly credits). Heavy
work landing on the wrong seat stalls the whole fleet.

**Flow.**

1. Every morning one designated seat reads every seat's usage and writes
   a snapshot (see `templates/usage-snapshot.md`). The reading seat is
   chosen so the job needs no daily human approval — a reading step
   that needs a click every morning silently stops happening.
2. Allocation is fixed by quality, not by reset timing. Surplus quota is
   spent by raising the model or effort of the seat that has it,
   starting with the seat the owner talks to most.
3. A low weekly percentage right after an external reset is not
   surplus. Burn rate decides, not the headline number.
4. The snapshot and the day's allocation note go to the executor as a
   document. Only the executor changes settings.

**Why it works.** The fleet's scarcest resource is allocated on a
schedule, by a seat that can actually read the meters.

## Roadmap

- A worked example of the nightly sweep's checklist, as a runnable
  script rather than prose.
- A template for per-item delegation instructions (the format that keeps
  a batch moving when individual items fail).
- A second small tool from daily operations, documented the same way as
  `tools/yupack-split`.
- Notes on adding a new seat to an existing fleet: what to hand it,
  what to watch in its first week.
