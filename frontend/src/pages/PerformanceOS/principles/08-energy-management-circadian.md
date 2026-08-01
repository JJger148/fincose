---
title: Energy Management and Circadian Scheduling
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-02
tags: [energy, circadian, principle]
---

## Summary

Time is a fixed resource but energy is not — the same hour can be worth far more or far less depending on where you are in your circadian and cortisol cycle. Cortisol, the alertness-linked hormone, naturally peaks shortly after waking, which makes late morning a strong window for demanding cognitive work for many people; stacking intense exercise or a large caffeine dose right at waking pushes an already-high signal higher rather than smoothing it. Scheduling, in other words, is not just a time-allocation problem — it's a matching problem between task demand and current energy state.

## BFO classification

Energy, alertness, and cortisol state are all **qualities** (bucket 2) — they inhere in the material entity (you) and change continuously without changing what you fundamentally are. Because a quality has a roughly predictable shape across the day, scheduling becomes the problem of matching a **process's** `energy_required` precondition (bucket 4) to a **temporal region** (bucket 6) where the quality is actually likely to meet that precondition — rather than matching purely by calendar availability.

## The pattern

1. **Identify your own energy curve empirically, not theoretically.** Generic advice ("mornings are best") is a starting hypothesis, not a rule — track actual focus quality by time of day for a couple of weeks before locking in a template.
2. **Protect peak-energy windows for `energy_required: high` processes** (deep work) and route `energy_required: low` processes (admin) to trough windows — the inverse allocation wastes your best hours on your least demanding work.
3. **Delay caffeine roughly 60–90 minutes after waking** to avoid compounding an already-elevated cortisol response into jitteriness rather than clean energy.
4. **Delay high-intensity exercise**, or keep morning movement gentle, if cortisol is already naturally elevated at that hour; place harder training later in the day if energy management (versus pure performance) is the goal.
5. **Schedule deliberate recovery, not just gaps.** Rest is a distinct `process_class`, not the absence of one — a walk, a nap, unstructured time, or simply stopping are all processes that restore the quality state, not empty calendar space.
6. **Re-audit energy patterns at the quarterly review**, since the curve shifts with season, workload, sleep, and life circumstances.

## Calendar implementation

- Every `process` entry should carry `energy_required`; the weekly template (`calendar/ideal-week.md`) places `high` blocks in your identified peak window(s) and `low` blocks elsewhere.
- `process_class: recovery` gets scheduled deliberately, same as any other process — post-lunch walks, a short break every 60–90 minutes, and at least one longer recovery block per day.
- Avoid scheduling `energy_required: high` work immediately after a `process_class: social` block (meetings) without a `transition` buffer (see `principles/04`) — the residual social cognitive load competes with the next block's precondition.

## Obsidian usage

Log a simple 1–5 energy rating in the daily note at a few checkpoints through the day; over a few weeks this becomes the empirical basis for where `energy_required: high` blocks belong in `calendar/ideal-week.md`.

## Sources

- Freedom, [Cortisol Detox Plan for High Performers](https://freedom.to/blog/cortisol-detox-plan-high-performers/)
- Studying Machine, [The Study Rituals of High Achievers](https://www.studyingmachine.com/the-study-rituals-of-high-achievers-what-they-do-every-morning/)
- Simply Psychology, [Cal Newport Time Block Planning](https://www.simplypsychology.org/cal-newport-time-block-planning-efficiency.html) (scheduling complex work in peak-focus windows)
