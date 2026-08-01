---
title: Role Balance and Lead Measures
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-02
tags: [roles, goals, principle]
---

## Summary

Left unmanaged, a calendar drifts toward whichever role shouts loudest — usually work — while roles that don't generate urgent inbound pressure (parent, partner, athlete, friend, the identity you're trying to build outside your job) quietly lose their share of the week without any single event ever "failing." The fix from high-performance goal-setting research is to name a small number of wildly important outcomes, act on *lead measures* (the things you directly control, like hours spent) rather than *lag measures* (results you only see later), and keep a visible scoreboard — because what's not scheduled and tracked tends not to happen, regardless of how important it felt in the abstract.

## BFO classification

A role is a **realizable entity** (bucket 3) — something you occupy, not something you inherently are, and it exists whether or not it's currently being exercised. A role is only realized through **processes** (bucket 4) performed while you occupy it. Role balance, concretely, is the question: *across a period, does every role in your portfolio have at least one process realizing it?* An unrealized role doesn't disappear from the ontology — it just silently accumulates a gap between the role you hold and the processes that would actually constitute holding it well.

## The pattern

1. **Enumerate your roles explicitly**, don't leave them implicit. A short, named list (e.g. founder, partner, parent, athlete, friend, the identity you're building) becomes the checklist the weekly review runs against.
2. **Pick a small number of wildly important outcomes per role**, not a long list — ambition concentrated on a few goals per role beats diffuse effort across many.
3. **Track lead measures, not just lag measures.** "Hours in deep work this week" (lead) is something you control directly today; "revenue this quarter" (lag) is not, and only shows the lead measure's effect weeks later.
4. **Keep a visible scoreboard** — a simple weekly tally per role is enough; the value comes from visibility, not sophistication.
5. **At the weekly/quarterly review, check role coverage explicitly** (see `principles/06`) — which roles got a process scheduled, which got squeezed, and why.

## Calendar implementation

- Every `process` entry should carry a `role` field; a `process` with no role is fine (pure admin), but every *role* you've declared should show up as the `role` value on at least one process per week.
- Build `calendar/ideal-week.md` role-first: start by blocking minimum viable time for every role, then fill remaining time with work-role processes — not the reverse.
- Color or group `calendar/event-types.md` by `role` as a secondary lens alongside `process_class`, so a glance at the week shows both "what kind of work" and "which part of my life."

## Obsidian usage

A role-coverage check is a natural weekly Dataview query:

```dataview
TABLE sum(duration_minutes) AS "Minutes this week"
FROM "calendar"
WHERE created >= date(today) - dur(7 days)
GROUP BY role
SORT sum(duration_minutes) ASC
```

Roles at the bottom of that list, week after week, are the ones the quarterly review needs to address directly.

## Sources

- Dan Silvestre, [Deep Work by Cal Newport: Summary and Notes](https://dansilvestre.com/summaries/deep-work-summary/) (Focus on the Wildly Important, lead measures, compelling scoreboard, cadence of accountability)
- Fireberry, [Daily Rituals: The Key to Achieving Success](https://www.fireberry.com/blog/daily-routine-could-predict-your-success) (custom-built routine, tracking to uncover patterns)
