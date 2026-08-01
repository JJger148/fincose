---
title: Principles Index
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-02
tags: [index]
---

# Principles Index

Twenty-two researched, BFO-classified principles. Each note follows the same shape: Summary → BFO classification → The pattern (actionable) → Calendar implementation → Obsidian usage → Sources.

| # | Principle | Primary BFO buckets | Feeds into |
|---|---|---|---|
| [01](01-parkinsons-law-and-timeboxing.md) | Parkinson's Law & Time Boxing | Process, Temporal region | every scheduled entry |
| [02](02-time-blocking-and-calendar-theming.md) | Time Blocking & Calendar Theming | Temporal region, Process | `calendar/ideal-week.md` |
| [03](03-deep-work-philosophies.md) | Deep Work Philosophies | Process, Quality, Disposition | `process_class: deep_work` |
| [04](04-shallow-work-batching-buffers.md) | Shallow Work, Batching & Buffers | Temporal region | `process_class: admin`/`transition` |
| [05](05-rituals-morning-shutdown.md) | Rituals — Morning & Shutdown | Process, Process boundary | `process_class: ritual` |
| [06](06-weekly-quarterly-review.md) | Weekly & Quarterly Review | Process, Information artifact | vault maintenance cadence |
| [07](07-habit-stacking-implementation-intentions.md) | Habit Stacking & Implementation Intentions | Disposition | ritual sub-items |
| [08](08-energy-management-circadian.md) | Energy Management & Circadian Scheduling | Quality | `energy_required` field |
| [09](09-role-balance-lead-measures.md) | Role Balance & Lead Measures | Role | `role` field |
| [10](10-build-measure-learn-validated-learning.md) | Build-Measure-Learn & Validated Learning (*The Lean Startup*, Eric Ries) | Process (chained), Information artifact | `depends_on` chains, `principles/06` |
| [11](11-facilitation-principles-for-meetings.md) | Facilitation Principles for Meetings That Matter (Weisbord & Janoff) | Process, Temporal region, Role | `process_class: social` |
| [12](12-focus-vision-and-the-good-life.md) | Focus, Vision & the Good Life (*The Art of Focus*, Dan Koe) | Disposition, Role, Quality | `principles/09`, `process_class: deep_work` |
| [13](13-managerial-leverage-and-output.md) | Managerial Leverage & Output (*High Output Management*, Andrew S. Grove) | Process, Quality, Role | `process_class: ritual` (one-on-ones), `principles/09` |
| [14](14-self-image-and-the-psychology-of-winning.md) | Self-Image & the Psychology of Winning (Denis Waitley) | Quality, Disposition | `principles/05`, `principles/06` |
| [15](15-redeeming-the-time-biblical-strategies.md) | Redeeming the Time — Ten Biblical Strategies (*Mastering Life Before It's Too Late*, Robert J. Morgan) | Temporal region, Process, Disposition | `principles/05`, `06`, `08` |
| [16](16-internet-addiction-as-social-configuration.md) | Internet Addiction as Social Configuration, Not Personal Pathology (Emaline Friedman) | Process, Function, Site | `principles/04`, `06`, `12` |
| [17](17-calendar-as-task-orchestration.md) | Calendar as Task Orchestration — The Agent-in-Block Execution Model | Information artifact, Process, Temporal region | `principles/02`, `06`, `09`, `10` |
| [18](18-vision-builder-decomposition-hierarchy.md) | Vision Builder — the Decomposition Hierarchy as Primary Ontology | Role, Disposition, Process | `principles/06`, `09`, `12` |
| [19](19-strategy-matrix-impact-speed-prioritization.md) | Strategy Matrix — Impact × Speed Prioritization | Quality, Information artifact | `principles/03`, `04`, `06` |
| [20](20-cadence-ladder-and-scheduling-queue.md) | The Cadence Ladder and the Scheduling Queue (user-authored) | Temporal region, Information artifact | `principles/06`, `17`, `19` |
| [21](21-fractal-calendar-recursive-node-schema.md) | Time as a Fractal Tree — Recursive Process Composition Within a BFO Frame (user-authored) | Process (recursive), Generically dependent continuant, Temporal region | `principles/01`, `02`, `06`, `18` |
| [22](22-hierarchical-control-theory-controlled-perceptions.md) | Hierarchical Control Theory — Organizing Around Controlled Perceptions, Not Tasks (Powers) | Quality, Process, Role/goal hierarchy | `principles/08`, `09`, `10`, `12`, `20`, `21` |

See `ontology/BFO-MAPPING.md` for how these fit together, and `ontology/frontmatter-schema.md` for the field reference used across every note.

## Cross-principle analysis

- [`strategy-and-rollout-guide.md`](strategy-and-rollout-guide.md) — **start here.** Teaches the mechanisms behind the principles and turns the analysis into a phased build-out (Foundation → Deepen → Conditional → Standing governance).
- [`analysis-overlap-and-nutzwert.md`](analysis-overlap-and-nutzwert.md) — the underlying appendix: the full mechanism-overlap matrix, the Nutzwertanalyse scoring table, a citation-centrality count, and the reasoned "3 most important principles."
- [`analysis-dependency-graph.md`](analysis-dependency-graph.md) — a different question: not what mechanism each principle shares or how often it's cited, but what each principle actually **presupposes** — a build-order dependency graph (with a Mermaid diagram) from the one true primitive (`principles/01`) up through the governance core (06⟷09) to the theoretical ceiling (`principles/22`).

## Pending / external inbox

Resources noted but not yet reviewed in enough depth to distill into a numbered, BFO-classified principle:

| Resource | Status | Note |
|---|---|---|
| [Genesis Training Home](https://pathofmanliness.com/genesis-training-home/) (Path of Manliness / Core) | placeholder | See `pending-genesis-training.md` |
