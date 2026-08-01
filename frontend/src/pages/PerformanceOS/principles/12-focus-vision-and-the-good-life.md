---
title: Focus, Vision and the Good Life
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-05
tags: [focus, vision, dan-koe, principle]
---

## Summary

Dan Koe's *The Art of Focus* treats focus as a trainable lens rather than a fixed trait: most distraction is really the absence of a goal specific enough to filter information through. He structures "the good life" around three pillars — Focus, Energy, Experience — and a four-part Formula: an Anti-Vision and Vision (what you're avoiding and what you're building toward), a Purpose (the single most pressing problem you're currently solving), a Path (a hierarchy of goals that evolves as skill grows), and a Priority (the one thing that actually has to happen today). Entropy is treated as constant — focus decays by default and has to be re-chosen, not achieved once and kept.

## BFO classification

Vision and Anti-Vision function as a **disposition** (bucket 3b) — a standing orientation that isn't active by default but shapes what gets realized when a daily choice triggers it. Purpose and Path are the **role**-linked goal hierarchy (bucket 3) already modeled in `principles/09`; Koe's contribution is insisting the hierarchy evolve rather than stay fixed. Priority is the day's actual **process** (bucket 4) selection — the point where the disposition/role hierarchy finally touches a scheduled block. Focus itself is a **quality** (bucket 2) precondition, the same bucket `principles/03` and `08` use for concentration and energy state — the claim specific to this book is that the quality is trainable, not fixed by temperament.

## The pattern

1. **Write an Anti-Vision before a Vision.** Naming what you're actively avoiding clarifies faster than positive aspiration alone.
2. **Name your Purpose as a problem, not an identity.** "The most pressing problem I'm solving right now" stays revisable; a permanent identity label doesn't.
3. **Build a Path that's expected to change.** This quarter's Path should look different from next year's — treat the hierarchy as a working draft, not a plan to defend.
4. **Pick one Priority per day** that's a direct instance of the Path. Running several unrelated projects in parallel is scattered generalism, not the "specialized generalism" the book argues for.
5. **Treat entropy as constant.** Focus isn't a state you reach and keep — it has to be re-chosen against decay, same as any other maintained quality.
6. **Run yourself as a feedback loop.** Self-experiment, tighten the loop between problem and solution, and let the tightening of the loop itself become the skill.

## Calendar implementation

- Vision/Anti-Vision and Purpose live as `information_artifact` notes, reviewed at the `principles/06` cadence rather than scheduled directly.
- Path goals feed `principles/09`'s role/lead-measure table — each Path item should map to a declared `role`.
- The daily Priority becomes a single `process_class: deep_work` block, `energy_required: high`, placed in the day's best-quality window per `principles/08`.

## Obsidian usage

```dataview
TABLE role, priority
FROM "calendar"
WHERE process_class = "deep_work" AND created = date(today)
```

A "today's Priority" field on the daily note makes the day auditable against the Path — did the scheduled deep-work block match the one stated priority, or did something else quietly take its place.

## Sources

- Dan Koe, [The Art of Focus — Official Book Summary](https://thedankoe.com/letters/the-art-of-focus-official-book-summary-by-the-author-dan-koe/)
- BlinkyRead, [The Art of Focus by Dan Koe — Book Summary Key Ideas](https://blinkyread.com/the-art-of-focus-by-dan-koe-book-summary-key-ideas/)
