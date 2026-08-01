---
title: Strategy Matrix — Impact × Speed Prioritization
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-05
tags: [prioritization, eisenhower, principle]
---

## Summary

The module's triage tool for goals and tasks is a 2×2 "Strategy Matrix," explicitly adapted from the Eisenhower Matrix but built on **Impact × Speed** rather than the classic Importance × Urgency: high-impact/fast → **Do now** (1.1), high-impact/slow → **Schedule** (1.2), low-impact/fast → **Batch** (2.1), low-impact/slow → **Defer** (2.2). Swapping "urgency" for "speed of execution" moves the second axis away from external pressure (what's screaming for attention right now) toward a property actually knowable at planning time (how quickly this particular item can be finished) — which is what makes "Batch" a genuinely distinct, actionable quadrant rather than a vague "not urgent, do later" bucket.

## BFO classification

A strategy-matrix quadrant is a **quality**-like dependent property (bucket 2, the same bucket `energy_required` occupies) attached to a Goal/Task information artifact, jointly encoding two independent process preconditions: **Impact** (how much realizing this process moves a role's lead measure, `principles/09`) and **Speed** (how large a temporal region the process needs, i.e. `duration_minutes`). Unlike `energy_required`, which describes a precondition on the *executor's* quality, the matrix quadrant describes a precondition on the *task itself* — a second, orthogonal classification axis alongside `process_class`, not a replacement for it.

## The pattern

1. **Classify every Goal/Task on two independent axes** — Impact (does this matter) and Speed (how fast can it actually be done) — instead of the single "priority" scalar most task systems default to.
2. **Do quadrant 1.1 (high-impact, fast) immediately.** This is the free win most systems bury under longer "important" items just because both got labeled "high priority."
3. **Schedule quadrant 1.2 (high-impact, slow) as protected deep-work blocks** (`principles/03`) — these need a temporal region, not a same-day slot squeezed in around other work.
4. **Batch quadrant 2.1 (low-impact, fast).** Group many small, low-impact-but-quick items into one shallow-work block (`principles/04`) rather than letting each one interrupt deep work individually.
5. **Defer quadrant 2.2 (low-impact, slow) explicitly**, and revisit at the next review (`principles/06`). Defer is a first-class quadrant with its own handling, not silent neglect.
6. **Re-classify, don't just re-sort.** When a review moves an item between quadrants, that's a signal its actual impact or speed was misjudged the first time — worth noting, not just correcting silently.

## Calendar implementation

- Add a `strategy_matrix` field (`1.1` \| `1.2` \| `2.1` \| `2.2`) to task/goal-linked calendar entries, parallel to `process_class` and `energy_required` in `ontology/frontmatter-schema.md`.
- Default `process_class` by quadrant: 1.1/1.2 → `deep_work`, 2.1 → `admin` (batched), 2.2 → left unscheduled until promoted at review.
- Color the quadrant consistently wherever it appears (this project uses red/coral = Do now, blue = Schedule, amber = Batch, gray = Defer) as a second, quadrant-based legend alongside `calendar/event-types.md`'s existing `process_class` colors.

## Obsidian usage

```dataview
TABLE strategy_matrix, duration_minutes
FROM "calendar"
WHERE strategy_matrix = "2.2"
SORT created ASC
```

Old, still-deferred (2.2) items are exactly what a review should ask about: still genuinely low-impact, or has something changed that promotes them?

## Sources

Internal project docs, not external publications — `Projects/modules/calendar as task orchestration/app/`:
- `src/core/types.ts` (Strategy Matrix definition, explicitly "adapted Eisenhower": Impact × Speed → Do now/Schedule/Batch/Defer)
- `src/components/vision/MatrixPicker.tsx` (quadrant picker/badge implementation)
- `docs/wireframes.md` (§7, "Strategy matrix controls")
- `docs/uxpilot-wireframes.md` (quadrant color specification)
