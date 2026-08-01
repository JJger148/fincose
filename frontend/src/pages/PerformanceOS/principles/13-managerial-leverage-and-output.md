---
title: Managerial Leverage and Output
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-05
tags: [management, leverage, andrew-grove, principle]
---

## Summary

Andrew Grove's central formula in *High Output Management* is that a manager's own output is not what they personally produce but the output of their team plus every team they influence — concretely, output = leverage × the sum of managerial activities, where leverage is how much team output a given hour of managerial time moves. The single highest-leverage activity is usually a well-run one-on-one, because Grove's "black box" principle holds that fixing a problem is cheapest at the earliest possible stage, and a one-on-one is where early problem-signals ("indicators") surface first. How closely any one task should be supervised is set by Task-Relevant Maturity (TRM) — the report's experience and readiness for *that specific task* — not a fixed management style applied uniformly across people or time.

## BFO classification

A manager's activities are **process** instances (bucket 4); leverage is not a new bucket but a multiplier property of how one process's output scales into other processes it enables — a well-run meeting, a timely decision, a delegated task. Task-Relevant Maturity is best modeled as a **quality** (bucket 2) of the *report*, not the manager: a precondition that determines how much monitoring process their role currently needs, directly analogous to how `principles/08`'s energy quality determines which `process_class` a temporal region can hold. Objectives and Key Results (MBO, the direct ancestor of OKRs) are **role**-linked lead measures (bucket 3), one organizational level above the personal lead measures `principles/09` already tracks.

## The pattern

1. **Treat your calendar as your actual output-allocation decision**, not a record of busyness — every low-leverage hour is an hour not spent on the few things that move many other people's output.
2. **Run one-on-ones as the report's meeting, not yours.** They set the agenda; you listen for early indicators while the fix is still cheap.
3. **Match supervision style to Task-Relevant Maturity per task, not per person.** The same person can have high TRM on a familiar task and low TRM on a new one, and needs a different management style for each.
4. **Set a short list of Objectives with measurable Key Results per period** — a few, not many, the same "concentrated ambition" logic `principles/09` already uses for personal goals.
5. **Run planning meetings as "free discussion → clear decision → full support."** Disagreement belongs before the decision is made, not after.
6. **Push decisions to whoever has the most task-relevant information**, not to whoever has the most seniority.

## Calendar implementation

- One-on-ones: `process_class: ritual`, `recurrence: weekly:<day>`, short and protected — the same "invariant structure, cheap to run" logic as `principles/05`.
- Objective-setting: feeds `principles/09`'s role/lead-measure table directly — MBO is the same lead-measure discipline, one level up (team, not just self).
- Delegated high-TRM work: schedule the work on the report's calendar, not yours. Your own calendar shows only a monitoring checkpoint (`process_class: admin`, short `duration_minutes`).

## Obsidian usage

```dataview
TABLE role, recurrence
FROM "calendar"
WHERE process_class = "ritual" AND contains(tags, "one-on-one")
```

Missing rows are people you manage without a standing one-on-one — Grove's highest-leverage activity, unscheduled.

## Sources

- ReadingGraphics, [Book Summary — High Output Management](https://readingraphics.com/book-summary-high-output-management/)
- Nat Eliason, [High Output Management by Andy Grove: Notes and Review](https://www.nateliason.com/notes/high-output-management-andy-grove)
