---
title: Hierarchical Control Theory — Organizing Around Controlled Perceptions, Not Tasks
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-06
tags: [control-theory, perception, feedback-loop, principle]
---

## Summary

Hierarchical Control Theory (HCT), most closely associated with William T. Powers's Perceptual Control Theory (*Behavior: The Control of Perception*, 1973; *Making Sense of Behavior*, 1998), makes a claim that inverts most productivity thinking: **organisms don't primarily control their actions — they control their perceptions**, through nested layers of continuous negative-feedback loops. A person doesn't "do" a fixed behavior; they vary whatever action is available to keep a *perceived* variable within a desired range, the same way a thermostat varies heating output to hold a perceived temperature constant, or a hand varies its position to keep a balanced broom upright. Powers proposed 11 such levels, from concrete to abstract — intensity, sensation, configuration, transition, event, relationship, category, sequence, program, principle, system concept — where each higher level's output sets the *reference value* the level below tries to match. Applied to life organization (the second half of this principle, a direct extension rather than Powers's own writing): instead of organizing a calendar around tasks, organize it around **controlled perceptions** — ongoing states you want to keep true ("I am physically capable," "my important relationships feel connected") — with projects and tasks treated as interchangeable *strategies* for holding those perceptions in range, disturbances (illness, a bad week, low motivation) treated as the normal input a control loop exists to reject rather than as personal failure, and conflict diagnosed as two control systems holding incompatible reference values rather than as a time-management problem.

## BFO classification

This principle contributes a mechanism the vault didn't have a clean name for yet: a **closed loop of continuous, variable action against a stable reference**, distinct from both mechanism B (periodic review/revision of a plan) and mechanism E (a static, decomposed goal hierarchy). A "controlled perception" is a **quality** (bucket 2, the same bucket `energy_required` and `principles/08`'s energy state already occupy) — it inheres in the person and changes continuously — but HCT adds the missing piece the vault's existing quality-handling never made explicit: a quality has a **reference value** (a desired range), and the gap between the reference and the current quality (the *error*) is what drives a **process** (bucket 4) to run, with the specific process varying freely as long as it closes the gap. This is why HCT explains rather than merely restates several existing principles: `principles/03`/`04`/`08`'s quality-precondition matching (C) works *because* it's implicitly managing a reference/perception gap; `principles/09`/`12`/`13`/`18`'s role/goal hierarchies (E) work *because* they're nested reference-setting, each level's target constraining the level below; and `principles/10`'s Build-Measure-Learn loop is, structurally, already a single HCT control loop (hypothesis = reference, measurement = perception, pivot/persevere = compare-and-act) that just never named itself that way.

The genuinely new operational content, not reducible to B, C, or E: (1) the loop is **continuous**, not periodic — action varies moment-to-moment to hold the perception steady, rather than waiting for a scheduled review to revise anything; (2) **disturbance, not failure**, is the correct vocabulary for anything that pushes a controlled perception off target — the control system's job is to reject disturbances, not to have avoided them; (3) **conflict is a relation between two reference values**, not a scheduling problem, and is only resolved by finding a higher-level principle that reconciles them, never by better time management at the level where the conflict is felt.

## The pattern

1. **Start from controlled perceptions, not projects.** For each life domain (health, relationships, work, learning, finances, home, identity), name the ongoing state you want to remain true — not a goal with an endpoint, a perception to keep in range.
2. **Attach measurable feedback to each perception.** "Exercise three times" is a strategy; "energy level, resting heart rate, sleep quality" is the actual feedback the control loop needs. Without a way to sense the perception, there's no loop, only a hope.
3. **Treat projects and tasks as substitutable control strategies**, not the goal itself. If the controlled perception is "my work is progressing," writing, meeting a collaborator, prototyping, and reviewing literature are interchangeable means — if one strategy stops working, swap it for another that serves the same reference, rather than treating the abandoned strategy as a failure.
4. **Model every calendar block as a loop, not a label.** Reference → observe → act → compare → adjust — a block exists to move a perception toward its reference, and the specific activity inside it should be allowed to vary if the perception isn't moving.
5. **Review each level of the hierarchy at its own natural frequency**, not all at once: identity/principles at most once a year, direction quarterly, projects weekly, actions daily, immediate adjustments continuously. Reviewing tasks daily while never checking whether the higher-level perceptions are actually being maintained is the specific failure mode this principle exists to catch.
6. **Reframe a miss as a disturbance, not a failure.** Ask "what disturbance entered the loop" (illness, an emergency, low motivation, a financial shock), then adapt the strategy while keeping the same reference value — this is the same reframe `principles/20`'s cadence ladder already applies mechanically (a miss demotes the cadence, it doesn't delete the commitment); HCT supplies the reason it's the right reframe.
7. **Diagnose recurring stress as conflicting reference values, not a scheduling problem.** "Be an excellent parent" (→ spend evenings with family) versus "get the promotion" (→ spend evenings working) is not solved by better time-blocking at that level — it's resolved by finding a higher-level principle or identity statement that reconciles both, the same "look upward in the hierarchy" move `principles/12`'s Vision/Purpose already gestures at without formalizing.

## Calendar implementation

- Represent each controlled perception as its own note: `title` (the perception, stated as an ongoing state — "I am physically capable"), a `reference` field (the desired range or direction), and a `current_state` field (logged periodically, the actual feedback).
- Link tasks/projects to the perception they serve via the existing `guided_by` field (`principles/21`) rather than treating the task itself as the goal — several different tasks can share one `guided_by` target, making their substitutability visible.
- Reuse `principles/20`'s cadence fields for the review-frequency-by-level table: `ideal_cadence: yearly` for identity/system-concept-level perceptions, `quarterly` for direction, `weekly` for projects, `daily` for actions — this principle is what justifies *why* the cadence should differ by level, not just that it can.
- When two notes' `reference` values pull in opposite directions for the same block of calendar time (e.g. two `guided_by` targets both claiming the same evening), that's a conflict to resolve by identifying or writing a higher-level note that reconciles both — not by re-blocking the calendar.

## Obsidian usage

Gap/error check across controlled perceptions, largest gaps first:

```dataview
TABLE reference, current_state
FROM "calendar"
WHERE contains(tags, "controlled-perception")
SORT current_state ASC
```

Review-frequency-by-level, reusing the cadence ladder's own field:

```dataview
TABLE ideal_cadence, current_state
FROM "calendar"
WHERE contains(tags, "controlled-perception")
GROUP BY ideal_cadence
```

Potential conflicts — two guided_by targets both pointing at the same time window:

```dataview
TABLE guided_by, dtstart
FROM "calendar"
WHERE guided_by
SORT dtstart ASC
```

## Sources

- William T. Powers, *Behavior: The Control of Perception* (1973) — the foundational text
- William T. Powers, *Making Sense of Behavior: The Meaning of Control* (1998) — the more accessible follow-up
- International Association for Perceptual Control Theory, [PCT in 11 Steps](https://www.iapct.org/pct/pct-in-11-steps/) and [What is PCT?](https://www.iapct.org/pct/what-is-pct/)
- perceptualcontroltheory.org, [Core Principles of Perceptual Control Theory — Powers' Hierarchy Explained](https://perceptualcontroltheory.org/theory/)
- The life-organization application (controlled perceptions as calendar organizing principle, projects as substitutable strategies, review-by-hierarchy-level, conflict-as-incompatible-references) is this session's own synthesis extending HCT, not Powers's own writing.
