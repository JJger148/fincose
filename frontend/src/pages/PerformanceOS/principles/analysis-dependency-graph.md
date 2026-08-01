---
title: Cross-Principle Analysis — Dependency Graph
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-07
tags: [analysis, dependency-graph]
---

## Purpose and method

This is a third lens on the same 22 principles, distinct from the other two analyses:

- `analysis-overlap-and-nutzwert.md` asks **"what mechanism is this running on"** (shared tooling) and **"how much standalone value does it return"** (Nutzwertanalyse).
- Its Part 3 asks **"how often is this cited"** (a citation count — evidence of use, not of logical dependency).
- This document asks a different question: **"what does each principle actually presuppose, and what would break if it were removed?"** — a build-order, not a popularity count.

The relationships below are read from what each principle's own text actually requires, not just from where it happens to link elsewhere. Four relationship types recur enough to name:

| Tag | Meaning |
|---|---|
| **substrate** | B literally cannot be expressed without A's structure already existing (e.g. no principle involving a calendar block works without `principles/01`'s boundary) |
| **generalizes / extends** | B takes A's specific mechanism and widens or specializes it |
| **formalizes** | B names a relation A always implicitly needed but never made explicit |
| **retroactive / theoretical** | B is recognized, after the fact, as an instance of a pattern named by a later principle |

---

## The spine

```mermaid
graph TD
    P01["01 · Parkinson's Law & Time Boxing"]
    P02["02 · Time Blocking & Theming"]
    P03["03 · Deep Work"]
    P04["04 · Shallow Batching"]
    P05["05 · Rituals"]
    P06["06 · Weekly/Quarterly Review"]
    P07["07 · Habit Stacking"]
    P08["08 · Energy Management"]
    P09["09 · Role Balance"]
    P10["10 · Build-Measure-Learn"]
    P11["11 · Meeting Facilitation"]
    P12["12 · Vision/Path/Priority (Koe)"]
    P13["13 · Managerial Leverage (Grove)"]
    P14["14 · Self-Image (Waitley)"]
    P15["15 · Redeeming the Time (Morgan)"]
    P16["16 · Internet Addiction (Friedman)"]
    P17["17 · Calendar Orchestration"]
    P18["18 · Vision Builder"]
    P19["19 · Strategy Matrix"]
    P20["20 · Cadence Ladder"]
    P21["21 · Fractal Tree (BFO)"]
    P22["22 · HCT (Powers)"]

    P01 --> P02
    P01 --> P05
    P01 --> P08
    P01 --> P11
    P05 --> P15
    P08 --> P03
    P02 --> P04
    P05 --> P07
    P05 --> P14
    P02 --> P06
    P06 --> P09
    P09 --> P06
    P09 --> P12
    P12 --> P13
    P09 --> P18
    P18 --> P19
    P06 --> P10
    P10 --> P17
    P17 --> P20
    P18 --> P21
    P18 --> P22
    P21 --> P22
    P16 -.-> P08
```

(This is the *spine* — one primary parent per principle, kept legible. The full parent/child set, including secondary dependencies, is in the table below.)

---

## Full dependency table

| # | Principle | Builds directly on | Relationship | Enables / feeds into |
|---|---|---|---|---|
| 01 | Parkinson's Law & Time Boxing | — (primitive) | — | 02, 05, 08, 11, 15, 17, 21, and transitively everything |
| 02 | Time Blocking & Calendar Theming | 01 | generalizes (same partition, one grain up) | 04, 06, 21 |
| 03 | Deep Work Philosophies | 08 | substrate (needs the energy curve to know *when*) | 06, 22 |
| 04 | Shallow Work, Batching & Buffers | 02 | substrate (needs blocking to batch across a day) | 06, 19, 22 |
| 05 | Rituals — Morning & Shutdown | 01 | substrate (needs a process boundary to anchor to) | 06, 07, 14, 15 |
| 06 | Weekly & Quarterly Review | 02, 03, 04, 05, 08 | substrate (reviews their outputs) | 09 (mutual), 10, 17, 20, 21 |
| 07 | Habit Stacking & Implementation Intentions | 05 | generalizes (names the mechanism 05 uses implicitly) | — |
| 08 | Energy Management & Circadian Scheduling | 01 | substrate | 03, 06, 22 |
| 09 | Role Balance & Lead Measures | 06 | mutual (06 needs something to check; 09 needs a cadence to be checked at) | 12, 18, 22 |
| 10 | Build-Measure-Learn & Validated Learning | 06 | extends (06's review, specialized to product hypotheses) | 17, 22 (retroactive) |
| 11 | Facilitation Principles for Meetings | 01 | substrate (a bounded container, applied to a social process) | — |
| 12 | Focus, Vision & the Good Life (Koe) | 09 | extends (single-level lead measure → multi-level Vision/Path/Priority) | 13, 18, 22 |
| 13 | Managerial Leverage & Output (Grove) | 12 | extends (same pattern, one organizational level up) | — |
| 14 | Self-Image & Psychology of Winning (Waitley) | 05, 07 | conditional (a specific stacked habit riding inside the ritual) | — |
| 15 | Redeeming the Time (Morgan) | 01, 05 | conditional (life-scale boundary + devotional anchor) | — |
| 16 | Internet Addiction as Social Configuration (Friedman) | — (standalone by design) | loosely related to 08 (attention as a captured quality) | — (deliberately not integrated) |
| 17 | Calendar as Task Orchestration | 01, 06, 10, 18 | extends (10's chaining, applied to the calendar block's own lifecycle) | 20 |
| 18 | Vision Builder — Decomposition Hierarchy | 09, 12 | extends (the abstract hierarchy, instantiated as an actual tree) | 17, 19, 21, 22 |
| 19 | Strategy Matrix — Impact × Speed | 04, 18 | extends (04's batching, sharpened; classifies 18's nodes) | — |
| 20 | The Cadence Ladder and the Scheduling Queue | 06, 17 | extends (06's review logic + 17's throughput learning, applied per-item) | 22 |
| 21 | Time as a Fractal Tree (BFO process recursion) | 01, 02, 06, 18 | formalizes (`guided_by`, the relation 18 always needed) + validates (01/02's binding didn't need replacing) | 22 |
| 22 | Hierarchical Control Theory (Powers) | 03, 04, 08, 09, 10, 12, 18, 20, 21 | retroactive / theoretical (explains *why* the quality-matching and hierarchy mechanisms work; reveals 10 as one of its own loops) | — (newest; nothing cites it yet) |

---

## Reading the spine

**01 is the only true primitive.** Nothing in this vault works without a process bound to a temporal region with a real boundary — remove it and 21 of the 22 principles lose their substrate (16 is the one exception, since its claim is deliberately about the platform, not the calendar).

**Two branches grow directly out of 01**, and they don't talk to each other until 06: a **quality branch** (08 → 03/04 → 22) concerned with *what state a process needs*, and a **boundary/ritual branch** (05 → 07/14/15, plus 02 → 04, plus 11) concerned with *where a process sits and how it repeats*. Both branches feed their outputs into 06, which is the first point in the graph where everything reconverges.

**06 and 09 are a genuine cycle, not a hierarchy** — the review needs a role/lead-measure structure to check (09), and role balance needs a recurring cadence to actually get checked at (06). Treat this pair as one governance core rather than trying to rank one above the other; the earlier centrality analysis found 06 cited far more often, but that's a citation count, not a claim that 06 is logically prior to 09.

**Everything from 12 onward is downstream of the governance core.** The goal hierarchy (12 → 13, 12/09 → 18), its refinement (18 → 19), the systems layer (06 → 10 → 17 → 20), and the architecture/theory layer (18 → 21 → 22) all ultimately trace back through 09/06. This is the single biggest structural fact in the graph: **the vault's most abstract, most recently-added principles (18 through 22) are not free-floating additions — every one of them has a direct, traceable dependency on the original nine.**

**22 sits at the top of the graph with the most incoming edges (nine) and zero outgoing ones.** That's not a coincidence of when it was written — structurally, a principle whose entire content is "here's the theoretical reason several other principles work" *should* have maximum in-degree and no out-degree, almost by definition. It's the graph's ceiling, not its foundation. (Compare `principles/01`, the graph's floor: minimum in-degree, maximum reachable set.)

**Two leaves stand apart from the whole structure on purpose:** 16 (Friedman) connects only loosely, by design — it's the vault's check against over-integrating every concern into one tidy hierarchy. 11 (Meeting Facilitation) connects only to the single primitive it needs (01) and nothing else — not because it's unimportant, but because it's genuinely context-gated (only relevant once you're running meetings), so it never needed to plug into the goal-hierarchy or systems layers the way everything else did.
