---
title: Time Blocking and Calendar Theming
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-02
tags: [time-blocking, calendar, principle]
---

## Summary

Time blocking moves every item on your task list directly onto the calendar, so the calendar becomes a proactive map of the day rather than a reactive list of appointments. Benjamin Franklin's daily schedule, Bill Gates's precisely gridded days, and Cal Newport's daily time-block pages are all the same move at different levels of granularity. "Calendar theming" (or "themed days") is the same partitioning applied one level up — Monday is the CEO/admin day, Tuesday is the deep-work day — so that decisions about *what kind of work happens when* are made once, at the week level, instead of every morning.

## BFO classification

A day is a **temporal interval** (bucket 6). Time blocking mereologically partitions that interval into contiguous, non-overlapping child intervals, and pre-assigns a **process** type (bucket 4) to each one *before* the day starts. Calendar theming performs the identical partition on the **week** as the parent temporal region instead of the day. The distinction between a **hard block** (non-negotiable, anchored by an external constraint — a fixed meeting) and a **soft block** (your own work, flexible endpoint) is a distinction in how firmly the process boundary is fixed, not a distinction in process type.

## The pattern

1. **Plan the week before the week starts**, working backward from what's already fixed on the calendar (hard blocks) to find the open time (available for soft blocks).
2. **Never mix cognitive contexts in one block.** Batch shallow, similar-context tasks together (all "admin," all "calls") rather than interleaving them with deep work.
3. **Insert a processing block immediately after any meeting or interaction** (15–30 minutes) to turn notes into tasks and close the loop, so the meeting's residue doesn't bleed into the next block.
4. **Theme entire days where your calendar allows it** — a day with a single dominant process type protects against death-by-a-thousand-context-switches better than a day with the same mix repeated in miniature.
5. **Review and revise the template quarterly**, not daily — the template is meant to reduce decisions, not add a new one every morning.

## Calendar implementation

- Each block/day theme gets one `process_class` value; if you find yourself wanting two, the block is too big — split it.
- Hard blocks: set `recurrence` to match the actual external commitment; treat their boundaries as immovable.
- Soft blocks: still give them a `duration_minutes`, but allow the *content* to flex while the *slot* stays fixed.
- Color-code by `process_class` in your calendar UI (see `calendar/event-types.md`) so the week's theme is visible at a glance without reading each event title.

## Obsidian usage

The canonical weekly theme lives in `calendar/ideal-week.md` — treat it as the single source of truth and generate/regenerate the `.ics` file from it rather than editing individual calendar entries by hand.

## Sources

- Simply Psychology, [Cal Newport Time Block Planning](https://www.simplypsychology.org/cal-newport-time-block-planning-efficiency.html)
- Cal Newport, [Deep Habits: Plan Your Week in Advance](https://calnewport.com/deep-habits-plan-your-week-in-advance/)
- Michael Sliwinski, [How I Plan My Week — Cal Newport's Weekly Template](https://michael.team/week/)
- Time Blocking Tool, [Why Time Blocking Works: Elon Musk, Psychology, & Efficiency](https://timeblockingtool.com/why-time-blocking-works-elon-musk-psychology-efficiency/)
