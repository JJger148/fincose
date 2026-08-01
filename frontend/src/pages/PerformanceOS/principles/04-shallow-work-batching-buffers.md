---
title: Shallow Work, Batching, and Buffers
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-02
tags: [shallow-work, batching, principle]
---

## Summary

Switching between unrelated activities leaves "attention residue" — part of the mind stays stuck on the previous task, degrading focus on the next one. Task batching groups similar low-cognitive-demand activities into a single window so the mind loads one context once instead of repeatedly. Buffers — short unscheduled gaps between blocks — absorb the transition cost that batching within a block eliminates but block-to-block switching still incurs.

## BFO classification

Batching and buffering are both operations on the **temporal region** structure (bucket 6) of a day, not on the processes themselves. Batching merges several small **processes** of the same `process_class` into one larger temporal region to avoid paying a context-switch cost per item. A buffer is a small, deliberately *empty* temporal region inserted at a **process boundary** — it has no `process_class` because its function is precisely to not contain a process.

## The pattern

1. **Group by cognitive context, not by topic.** All email, all quick calls, all expense reports — one block, regardless of which project each belongs to.
2. **Batch short things into one longer block**; batch predictable recurring things (weekly reports) into a recurring themed slot.
3. **Insert a 15–30 minute buffer after any meeting, before returning to deep work** — this is where meeting notes get turned into tasks and the calendar gets updated, so the meeting's loose ends don't intrude on the next block.
4. **Never mix a shallow batch with a deep-work block.** If deep work and shallow admin sit back-to-back with no buffer, the shallow-work mindset carries residue into the deep-work window.
5. **Default to shorter, themed admin blocks** rather than one giant "misc" block — a block called "Family Emails" gets treated differently than a block simply called "Admin."

## Calendar implementation

- `process_class: admin`, `energy_required: low`, and — critically — a `process_class: transition` entry with no cognitive content, just a fixed short duration, wherever two different-context blocks meet.
- Batches should be recurring (`recurrence: weekdays` or a specific `weekly:<day>`) so they become as automatic as a ritual.
- Keep buffers real, i.e. present on the calendar as their own entry — an implied gap gets silently eaten by whichever neighboring block runs long.

## Obsidian usage

A quick audit query for "unbuffered" transitions — deep-work blocks with no adjacent transition entry — is a good weekly-review check (see `principles/06`).

## Sources

- Simply Psychology, [Cal Newport Time Block Planning](https://www.simplypsychology.org/cal-newport-time-block-planning-efficiency.html)
- Try-Fail-Learn-Repeat, [Book Review: Deep Work](https://www.try-fail-learn-repeat.com/book-review-deep-work-by-cal-newport/)
