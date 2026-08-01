---
title: Calendar as Task Orchestration — The Agent-in-Block Execution Model
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-05
tags: [calendar, task-orchestration, execution, principle]
---

## Summary

Drawn from the `calendar as task orchestration` (Vision Tracker) module's design docs, the core thesis is that a calendar block should never be just a label on time — it should be a self-contained execution container that progressively "warms up" before it starts: **pending** (scheduled only) → **materialized** (context bundled, a draft or checklist prepared) → **done** (approved/executed, logged). Anything irreversible or external-facing sits behind an explicit approval gate rather than auto-executing. This block model sits inside a wider founder operating loop — **Capture → Clarify → Commit → Protect → Execute → Review → Adapt** — where a small number of committed priorities (MITs/Big Rocks) get genuinely protected time, and where a dependency slipping upstream propagates as an automatic rescheduling signal instead of manual schedule repair.

## BFO classification

A calendar block is an **information artifact** (bucket 7) that *prescribes* a **process** (bucket 4) — the same rule `ontology/BFO-MAPPING.md` already states ("a calendar entry is never the process itself"). What this principle adds is a lifecycle *inside* that artifact: pending/materialized/done is not a new bucket, it's the maturity of the artifact's own prescriptive content — exactly the "Process Capsule" `ontology/BFO-MAPPING.md` already names (§ "Process Capsule → a rendering of an Information Artifact, never a new bucket"). Materialization is the act of populating that capsule (context, draft, checklist) before the **temporal region** (bucket 6) begins, instead of at open-time. A dependency between tasks ("task B blocked by task A") is the same `hasOutput`/`hasInput` chain `principles/10` already uses for the Build-Measure-Learn loop — auto-recalculating scheduling is just that chain propagating a changed actual-finish-time downstream.

## The pattern

1. **Treat every calendar entry as a Process Capsule, not a label.** Where relevant, a block should carry its context bundle (linked notes/inputs), a prepared draft or checklist, and an explicit execution control — not just a title and a time.
2. **Separate three block states explicitly** — pending, materialized, done — and do the materialization work before the block starts, not at start time, so the block opens warm instead of blank.
3. **Gate anything irreversible or externally-facing behind an explicit approval step.** Never auto-execute silently, whether the system is automating a solo admin task or a team's shared block.
4. **Run the operating loop explicitly:** Capture everything into one inbox → Clarify each item into a concrete type (task, note, decision, defer) → Commit to 1–3 MITs/Big Rocks → Protect that time → Execute with low friction → Review on a cadence → Adapt when dependencies or constraints change.
5. **Let dependency slippage propagate automatically.** When an upstream process's actual finish time changes, downstream blocks should be flagged for re-materialization with current context, not left silently stale.
6. **Log planned vs. actual duration and outcome per block**, and feed it back into future duration estimates — scheduling accuracy should be something the system learns, not a fixed guess per `process_class`.
7. **Default to protecting the few over enabling the many.** Fewer committed priorities, hard focus/no-meeting windows, and progressive activation (start simple, unlock structure only as needed) beat exposing every feature or every commitment at once.

## Calendar implementation

- Add a `block_state` field (`pending` \| `materialized` \| `done`) to scheduled entries alongside the existing `status` field in `ontology/frontmatter-schema.md` — `pending` at creation, `materialized` once `inputs`/context are attached (and any draft/checklist exists), `done` once completed.
- Use the existing `depends_on` field as the dependency-rescheduling mechanism: a process whose `depends_on` process slipped should be flagged for re-materialization rather than left with a stale `dtstart`.
- Track planned vs. actual duration per block (`duration_minutes` plus a completion timestamp) to build the throughput-learning loop this principle describes — a natural input to the `principles/06` weekly review.
- MITs/Big Rocks map directly onto `principles/09`'s role-linked lead measures: 1–3 committed priorities per day, reviewed weekly.

## Obsidian usage

```dataview
TABLE block_state, duration_minutes
FROM "calendar"
WHERE block_state != "done" AND dtstart <= date(today) + dur(1 day)
SORT dtstart ASC
```

Blocks starting soon that are still `pending` (never materialized) are exactly the "opens blank" failure mode this principle exists to catch.

## Sources

Internal project docs, not external publications — `Projects/modules/calendar as task orchestration/app/docs/`:
- `product-roadmap.md` (§5, "Agent-in-block execution model": block states, materialization, throughput learning; §3, the founder-first operating loop)
- `bfo-ux-ui-build-spec.md` (continuant/occurrent/dependent-property/projection model this note's BFO classification builds on)
- `ai-native-durable-workflows.md` (durable-workflow and capability-registry layer behind automated materialization and approval gates)
