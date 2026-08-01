---
title: Deep Work Philosophies
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-02
tags: [deep-work, principle, cal-newport]
---

## Summary

Deep work is professional activity performed in a state of distraction-free concentration that pushes cognitive capability to its limit — the kind of effort that creates new value, sharpens skill, and is hard to copy. Its opposite, shallow work, is logistical, low-cognitive-demand activity often done while distracted (email, status updates, most meetings). The output of a knowledge worker is roughly *time spent × intensity of focus* — which is why doubling focus intensity can matter more than doubling hours.

## BFO classification

Deep work and shallow work are both **process** subtypes (bucket 4), but they differ in their **quality** precondition (bucket 2) and their effect on **disposition** (bucket 3b): deep work requires a high-focus quality state to execute well and, when repeated, changes a disposition (skill improves); shallow work has a low quality precondition and, however often repeated, does not build disposition. This is *why* shallow work batches cleanly (no quality precondition to protect) while deep work needs a protected, undivided temporal region.

## The four deep work philosophies

| Philosophy | Pattern | Best suited to |
|---|---|---|
| **Monastic** | Eliminate shallow work almost entirely; isolate for long stretches. | Roles with near-total autonomy over their calendar (research, writing) |
| **Bimodal** | Reserve a few consecutive full days per week (minimum one) for monastic-style focus; the rest is open to shallow work. | Anyone who can carve out whole days, e.g. one theme day per week |
| **Rhythmic** | A fixed 3–4 hour block, same time, most days — turns deep work into a habit rather than a decision. | The default recommendation for most schedules; pairs naturally with time blocking |
| **Journalistic** | Switch into deep work whenever a gap appears, with no fixed schedule. | Only advisable once the skill of instant-focus-switching is already trained |

## The pattern

1. **Schedule deep work; don't wait to feel like it.** Commit a specific block into the calendar in advance — this removes the willpower cost of the *decision* to start.
2. **Protect the block from shallow leakage.** No email, no notifications, no "quick" meetings inside a deep-work box.
3. **Keep a compelling scoreboard.** A simple weekly tally of hours spent in deep work creates a feedback loop that pure intention doesn't.
4. **Run a weekly cadence of accountability** reviewing what led to a good or bad week (see `principles/06`).
5. **Add a routine to the start of the block** (a fixed opening ritual — same location, same drink, same first five minutes) to reduce the transition cost into focus.

## Calendar implementation

- `process_class: deep_work`, `energy_required: high`, `duration_minutes` in the 60–180 range depending on the chosen philosophy.
- Rhythmic philosophy → `recurrence: weekdays` (or `weekly:<days>`) at a fixed time.
- Bimodal philosophy → block full days, `recurrence: weekly:<day>`, and treat the rest of the week as shallow-work default.
- Never schedule deep work back-to-back with a meeting with no buffer — see `principles/04` on transitions.

## Obsidian usage

Track actual (not just planned) deep-work hours in your daily note (`templates/daily-note-template.md` has a field for this) and roll it up weekly:

```dataview
TABLE sum(duration_minutes) AS "Deep work minutes"
FROM "calendar"
WHERE process_class = "deep_work" AND created >= date(today) - dur(7 days)
```

## Sources

- Dan Silvestre, [Deep Work by Cal Newport: Summary and Notes](https://dansilvestre.com/summaries/deep-work-summary/)
- YourStory, [Deep work and focus: how to do meaningful work daily](https://yourstory.com/2026/01/science-deep-work-modern-tools)
- Make Headway, [Cal Newport Time Blocking](https://makeheadway.com/blog/cal-newport-time-blocking/)
