# Filled examples

The templates with realistic content, so the shape is obvious. The
project below is fictional; the mechanics are the ones in daily use.

## State board (filled)

```markdown
# State board: Winter article series

- Status: in progress
- Ball (current owner): Executor
- Last updated: 2026-01-14 09:20

## Summary

Four seasonal articles. Drafts 1–3 are published and verified.
Article 4 is waiting on one product decision from the owner.

## Open items

- [ ] Article 4: replacement product pick — waiting on Owner
- [ ] Hub article: publish decision — waiting on Owner

## Log

- 2026-01-13 15:02 Analyst: outline and facts for articles 1–4 done
- 2026-01-13 18:40 Writer: drafts complete, ball to Executor
- 2026-01-14 09:20 Executor: articles 1–3 published, live check OK
```

Note the header: status, ball, and last updated change in the *same*
edit as the log line. A fresh log under a stale header is a process bug
the nightly sweep fixes in place.

## Handover (filled)

```markdown
# Handover: Check product links in article 4

- From: Analyst
- To: Executor
- Date: 2026-01-14

## What I need

Open each of the 5 product links in article 4 in a real browser and
report, per link: opens / does not open. For links that open, record
the current price and stock state. Do not edit the article.

## Context

Two links returned 404 in a text fetch, which does not prove they are
dead in a real browser. The article itself is already approved; this
check only establishes facts for the owner's decision.

## Report back

Per item: done / not done / blocked (and why). One failing item does
not stop the rest of the batch.
```

Three things make this handover work: the outcome is stated first, the
limit ("do not edit") is explicit, and the report format is agreed
before the work starts.
