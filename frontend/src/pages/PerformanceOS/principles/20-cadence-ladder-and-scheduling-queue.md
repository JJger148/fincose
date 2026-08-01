---
title: The Cadence Ladder and the Scheduling Queue
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-05
tags: [cadence, scheduling, feedback-loop, principle]
---

## Summary

This principle is a user-authored synthesis, not drawn from a published source — recorded here in the same format as the rest of the index because it's a real, implementable mechanism. The core idea: every recurring commitment has an *ideal cadence* — daily, if possible — and when the calendar can't sustain that, the commitment falls back one rung to the next coarser cadence (weekly, then monthly, then quarterly, then yearly) rather than being dropped. What can't happen every day should happen once a week; what can't happen every week should happen once a month; and so on down the ladder. Failure is treated as data, not silence: a single missed cycle just gets rescheduled at the same cadence, but repeated misses at a cadence are evidence that cadence doesn't match actual capacity, and trigger a fallback to the next rung. Anything tied to a real priority must stay visible through this process rather than quietly falling off the ladder — and there should always be an explicit, visible queue of commitments that are *due* for a slot at their current cadence but don't have one yet, waiting for a human to actually place them on the calendar.

This is structurally related to a few well-established patterns, worth naming for context without claiming this principle *is* any of them: **exponential backoff** (retry scheduling in distributed systems — repeated failure backs off to a longer interval before the next attempt, the same direction as this ladder's fallback rule); **spaced repetition / the SM-2 algorithm** (Anki-style flashcard scheduling — the same idea of a self-adjusting interval driven by success/failure history, though spaced repetition runs in the *opposite* direction: success lengthens the interval, failure shortens it, whereas this ladder is about finding a *sustainable* cadence for a commitment rather than optimizing recall); and **GTD's tickler file** (David Allen's 43-folder system — items that aren't actionable now resurface automatically on a future date rather than needing to be remembered, the same shape as the "waiting for a slot" queue below).

## BFO classification

`recurrence`/cadence is already a property of the **temporal region** (bucket 6) a process is bound to (`ontology/frontmatter-schema.md`). What this principle adds is that the cadence is no longer fixed at creation time — it adapts based on the process's own execution history, via a **feedback / review cadence** mechanism (the same mechanism `principles/06`, `principles/10`, and `principles/17` already use) running at the scale of a *single commitment* rather than the whole system. A commitment that is due for a slot but hasn't been bound to a `dtstart` yet is an **information artifact** (bucket 7) in an earlier state than `principles/17`'s `pending` — `pending` already assumes a temporal region exists; this principle names the state *before* that, where the commitment is known to be due but not yet scheduled at all.

## The pattern

1. **Assign every recurring commitment an ideal cadence** — the finest frequency it would ideally run at (daily, weekly, monthly, quarterly, yearly) — as a ceiling to aim for, not a floor to force.
2. **When a slot at the ideal cadence can't realistically be found, fall back one rung coarser rather than dropping the commitment.** What can't fit daily gets a weekly slot; what can't fit weekly gets a monthly slot; down to yearly, and, at the floor, a someday/maybe list rather than continuing to force a cadence at all (GTD's own terminal rung).
3. **Track execution, not just scheduling.** Every cadence cycle ends in one of two states: done or missed.
4. **On a single miss, just reschedule at the same cadence, next available slot.** One miss is noise, not signal — don't change the cadence over it.
5. **On repeated misses at the same cadence** (a small threshold — two or three consecutive cycles), treat that as evidence the assigned cadence doesn't match actual capacity, and fall back one rung — the same ladder, now driven by observed failure instead of an a-priori guess.
6. **Never let importance silently fall off the ladder.** If the commitment is tied to a role's lead measure or marked high-impact, a repeated-miss event must surface explicitly at the next review — the cadence can demote, but the commitment itself must stay visible and keep receiving a slot at whatever cadence it lands on, not quietly disappear.
7. **Maintain an explicit queue of commitments currently due for a slot but not yet bound to a `dtstart`.** This is the "waiting for the human in the loop" set, and clearing it should be the first thing a planning session does — before scheduling anything new and unscheduled.

## Calendar implementation

- New fields alongside the existing ones in `ontology/frontmatter-schema.md`: `ideal_cadence` (`daily`\|`weekly`\|`monthly`\|`quarterly`\|`yearly`), `current_cadence` (same enum, starts equal to `ideal_cadence`), `consecutive_misses` (integer), `cadence_state` (`queued`\|`scheduled`\|`done`\|`missed`).
- A commitment enters `cadence_state: queued` the moment its current cycle opens (e.g. a new week starts for a weekly-cadence item) and has no `dtstart` yet — a state that precedes `principles/17`'s `pending`, since `pending` already assumes a `dtstart` exists.
- The weekly/monthly planning session (`principles/02`, `principles/06`) starts by clearing this queue: every `queued` item gets a `dtstart` (becomes `pending`) before any new, non-recurring work gets scheduled.
- At the end of each cycle, anything still `queued` or `scheduled`-but-not-completed becomes `missed`; increment `consecutive_misses`; once it crosses the threshold, demote `current_cadence` one rung and reset the counter to zero.
- Tie the importance-surfacing rule to existing fields: if `role` is set or `strategy_matrix` is `1.1`/`1.2` (`principles/19`), a `missed` transition must be called out explicitly in the weekly review, regardless of what happens to `current_cadence`.

## Obsidian usage

```dataview
TABLE current_cadence, consecutive_misses
FROM "calendar"
WHERE cadence_state = "queued"
SORT current_cadence ASC
```

This is the queue a planning session should clear first — everything here is due for a slot and doesn't have one yet.

```dataview
TABLE role, strategy_matrix, consecutive_misses
FROM "calendar"
WHERE cadence_state = "missed" AND (role OR strategy_matrix = "1.1" OR strategy_matrix = "1.2")
```

This is the review's honesty check — important things that are failing at their current cadence, surfaced explicitly instead of silently demoting into invisibility.

## Sources

User-authored synthesis (this session, 2026-07-05) — not drawn from a published source. Related concepts referenced for context, not attribution: exponential backoff (retry-scheduling pattern in distributed systems), the SM-2 spaced-repetition algorithm (Anki), and David Allen's tickler-file system (*Getting Things Done*).
