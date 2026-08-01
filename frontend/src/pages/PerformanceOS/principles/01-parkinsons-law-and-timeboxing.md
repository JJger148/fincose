---
title: Parkinson's Law and Time Boxing
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-02
tags: [time-boxing, principle, deep-work]
---

## Summary

Work tends to expand to fill whatever time is available for it — an open-ended task will consume a day if given a day, and two hours if given two hours. Time boxing is the countermeasure: instead of working on something "until it's done," you commit in advance to a fixed duration and treat the end of that duration as a hard stop. The constraint itself creates urgency and forces triage of what's essential.

## BFO classification

Time boxing is the act of binding a **process** to a **one-dimensional temporal region** with a firm **process boundary** at both ends. Nothing about the process changes — what changes is that it now has a size and an end. This is bucket 4 (process) and bucket 6 (temporal region) working together; the note you're reading, and any calendar entry that implements it, are bucket-7 information artifacts *describing* that binding, not the binding itself.

## The pattern

1. **Brain dump, then select.** Capture everything competing for attention without filtering; then pick the 2–3 tasks that would make the day a success.
2. **Estimate, then pad.** Assign a duration to each; multiply first-guess estimates by roughly 1.25–1.5×, since most people underestimate.
3. **Box it, don't just block it.** A block reserves *when*; a box also constrains *how long*. Use boxing specifically for open-ended, perfectionism-prone, or ambiguous work — writing, research, design, editing — where "done" is a judgment call rather than a fact.
4. **Hard stop, no extensions.** When the timer ends, stop — even mid-sentence — and decide deliberately whether the task earns another box, rather than sliding by default.

## Calendar implementation

- `duration_minutes` is mandatory on every process-type entry — an entry with no duration isn't time-boxed, it's just a label.
- Prefer 25/50/90-minute boxes; match the size to the task's cognitive weight (see `principles/03` for deep-work-specific durations).
- Set a visible/audible timer as the enforcement mechanism — the box only works if the boundary is real, not aspirational.

## Obsidian usage

Tag time-boxed notes with `bfo_type: process` and a `duration_minutes` value; a Dataview query can then surface everything you've boxed today:

```dataview
TABLE duration_minutes, process_class, energy_required
FROM "calendar"
WHERE bfo_type = "process" AND created = date(today)
SORT duration_minutes DESC
```

## Sources

- CalendarZ, [Time Blocking vs. Time Boxing](https://www.calendarz.com/blog/the-productivity-debate-of-2026-time-blocking-vs-time-boxing)
- Super Productivity, [Timeboxing: The #1 Productivity Technique](https://super-productivity.com/blog/timeboxing-productivity-science/) and [Time Boxing Method Guide](https://super-productivity.com/guides/time-boxing-method/)
- Tampo, [Time Blocking and Time Boxing: Who Really Wins?](https://tampoapp.com/blog/time-blocking-and-time-boxing-who-really-wins)
