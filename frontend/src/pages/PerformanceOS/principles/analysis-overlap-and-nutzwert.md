---
title: Cross-Principle Analysis — Overlap Matrix and Nutzwertanalyse
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-05
last-reviewed: 2026-07-07
tags: [analysis, overlap-matrix, nutzwertanalyse]
---

## Purpose and method

This is a meta-analysis over all 22 principles in `principles/00-index.md` — not a principle itself, so it's unnumbered, same convention as `pending-genesis-training.md`. This is the third pass, extended to cover `principles/22` (Hierarchical Control Theory) on top of the prior update for `principles/20`–`21`.

Three deliverables now, one added this round:
1. **Pattern analysis** — which underlying mechanism each principle actually runs on, and where principles overlap because they share one.
2. **Nutzwertanalyse** (weighted utility scoring) — each principle scored 1–5 on four criteria (Performance, Focus, Ease of Adaptation, Ease of Implementation), weighted, and ranked.
3. **Structural centrality** *(new)* — an objective count of how often each principle is actually cross-referenced by the other 21, as a second, independent signal of "importance" alongside the Nutzwertanalyse's value ranking.

**Methodological caveat, unchanged from the original:** the scores are structured judgment calibrated against each principle's actual content, not empirical data from tracking your own outcomes. Treat weights and scores as a starting configuration to argue with. The centrality counts in Part 3, by contrast, are not judgment — they're `grep` counts over the actual files, verifiable by rerunning the count.

### What changed since the last version

- Principle 22 (Hierarchical Control Theory) added a third new mechanism, **K — closed-loop perceptual control**: continuous variable-action error-correction against a stable reference, distinct from both periodic review (B) and static goal decomposition (E). Re-examining principle 10 (Build-Measure-Learn) in light of K shows it was *already* a single instance of this loop (hypothesis=reference, measurement=perception, pivot/persevere=compare-and-act) — retroactively marked K as well, not a new mechanism gained today, a pattern recognized in hindsight.
- **C (quality-precondition matching) pulls ahead again, 9/22**, since HCT's controlled perceptions are themselves qualities with reference values.
- **E (role/goal hierarchy) grows to 7/22** — HCT's nested perceptual hierarchy is, structurally, another instance of E, one level more general than the others (it explains *why* nested goal hierarchies work, rather than just being another one).

---

## 1. Pattern analysis — eleven underlying mechanisms

| Code | Mechanism | BFO grounding |
|---|---|---|
| **A** | Hard temporal boundary | A process bound to a temporal region with a firm, non-negotiable process boundary |
| **B** | Feedback / review cadence | A periodic process whose product is a revised information artifact |
| **C** | Quality-precondition matching | A process's execution quality gated by a bucket-2 quality (energy, focus, attention, self-image, TRM) |
| **D** | Disposition/habit trigger | A bucket-3b disposition anchored to an existing process's boundary |
| **E** | Role/goal hierarchy | Bucket-3 role-linked objectives, decomposed or scored as lead measures |
| **F** | Batching / context grouping | Same-`process_class` items merged into one temporal region to avoid context-switch cost |
| **G** | Process chaining | Explicit `depends_on`/`hasOutput`-`hasInput` links between sequential processes |
| **H** | External system/environment critique | The site or an external function, not just the individual's disposition, co-produces the outcome |
| **I** | Adaptive / self-adjusting recurrence *(new)* | A recurrence pattern that changes based on the process's own execution history, not fixed at creation — `principles/20`'s cadence ladder |
| **J** | Recursive mereological composition *(new in v2)* | An occurrent recursively composed of sub-occurrents (`part_of`) at every scale, distinct from sequential chaining — `principles/21`'s process tree |
| **K** | Closed-loop perceptual control *(new)* | Continuous variable-action error-correction against a stable reference, distinct from periodic review (B) or static decomposition (E) — `principles/22`'s HCT loop |

### Mechanism → principle mapping

| # | Principle | A | B | C | D | E | F | G | H | I | J | K |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 | Parkinson's Law & Time Boxing | ✓ | | | | | | | | | | |
| 02 | Time Blocking & Calendar Theming | ✓ | | | | | ✓ | | | | | |
| 03 | Deep Work Philosophies | ✓ | | ✓ | | | | | | | | |
| 04 | Shallow Work, Batching & Buffers | ✓ | | ✓ | | | ✓ | | | | | |
| 05 | Rituals — Morning & Shutdown | ✓ | | | ✓ | | | | | | | |
| 06 | Weekly & Quarterly Review | | ✓ | | | ✓ | | | | | | |
| 07 | Habit Stacking & Implementation Intentions | | | | ✓ | | | | | | | |
| 08 | Energy Management & Circadian Scheduling | | | ✓ | | | | | | | | |
| 09 | Role Balance & Lead Measures | | ✓ | | | ✓ | | | | | | |
| 10 | Build-Measure-Learn & Validated Learning | | ✓ | | | | | ✓ | | | | ✓ |
| 11 | Facilitation Principles for Meetings | ✓ | | | | | | | | | | |
| 12 | Focus, Vision & the Good Life (Koe) | | | ✓ | ✓ | ✓ | | | | | | |
| 13 | Managerial Leverage & Output (Grove) | | ✓ | ✓ | | ✓ | | | | | | |
| 14 | Self-Image & Psychology of Winning (Waitley) | | | ✓ | ✓ | | | | | | | |
| 15 | Redeeming the Time (Morgan) | ✓ | | | ✓ | | | | | | | |
| 16 | Internet Addiction as Social Configuration (Friedman) | | | ✓ | | | | | ✓ | | | |
| 17 | Calendar as Task Orchestration | ✓ | ✓ | | | | | ✓ | | | | |
| 18 | Vision Builder — Decomposition Hierarchy | | ✓ | | | ✓ | | | | | | |
| 19 | Strategy Matrix — Impact × Speed | | ✓ | ✓ | | | ✓ | | | | | |
| 20 | The Cadence Ladder and the Scheduling Queue | | ✓ | | | | | | | ✓ | | |
| 21 | Time as a Fractal Tree (BFO process recursion) | | | | | ✓ | | | | | ✓ | |
| 22 | Hierarchical Control Theory (Powers) | | | ✓ | | ✓ | | | | | | ✓ |
| | **Column total** | **7** | **8** | **9** | **5** | **7** | **3** | **2** | **1** | **1** | **1** | **2** |

### What the totals say

- **C (quality-precondition matching) is now the single most common mechanism again, 9/22**, having briefly tied B last round. HCT's controlled perceptions are the clearest possible case of C: a quality with an explicit reference value.
- **E (role/goal hierarchy) jumps to 7/22.** HCT doesn't just use E, it explains why E works at all — nested references, not just nested goals.
- **G (process chaining) stays the rarest "old" mechanism (2/22)** — Lean Startup (10) and Calendar Orchestration (17) — unchanged, since HCT's contribution is K, not G.
- **H, I, and J remain singletons** (16, 20, 21) — see the prior version's note: these are still the vault's only non-recombinant mechanisms among principles sourced from outside this session's direct synthesis, or authored directly in it.
- **K is used by 2/22** — principle 22 itself, plus principle 10 retroactively. This matters more than the raw count suggests: it means at least one *already-adopted, already-scored* principle (Build-Measure-Learn, Nutzwert 3.25) was quietly running an HCT-shaped loop the whole time, without the vault having named the pattern. Expect more retroactive K-tagging as other principles get re-read through this lens — this analysis didn't go back and re-audit all 21 for it, only the one case principle 22 flagged directly.

### Updated overlapping clusters

- **10 + 22** (K): Build-Measure-Learn and Hierarchical Control Theory are the same closed loop at two different levels of generality — 10 is K applied specifically to product/hypothesis validation, 22 is K stated as the general case. Worth reading 10 as a worked example of 22, not a separate technique.
- **22 + 09 + 12 + 18** (E): HCT's "controlled perceptions per life domain" is structurally the same nested-hierarchy move as role balance, Koe's Vision/Path/Priority, and the Vision Builder tree — this is now a four-principle cluster on E, and HCT is arguably the one that should anchor the other three conceptually, since it supplies the *reason* nesting works (each level sets a reference for the level below) rather than just another instance of nesting.
- **22 + 20** (a conceptual, not mechanism, overlap): HCT's "disturbance, not failure" reframe is the theoretical justification for why `principles/20`'s cadence ladder demotes a missed commitment instead of deleting it — 20 already did the right thing mechanically; 22 explains why it was right.
- **06 + 09 + 10 + 13 + 17 + 18 + 19 + 20** (all B): unchanged from the prior version — the feedback/review cluster, now 8 principles.
- **21 + 18** (E, via `guided_by`) and **21 + 01 + 02** (validating cross-check): unchanged from the prior version.
- Everything from the original analysis (01+02, 05+07+14+15, 03+04, 12+13, 04+19) is unchanged — see the original clusters list below for the full set.

<details>
<summary>Original clusters (01–19), unchanged</summary>

- **01 + 02** (both A): time-boxing and time-blocking are the same partitioning move at two grain sizes.
- **05 + 07 + 14 + 15** (all D): rituals, habit stacking, self-talk, and Morgan's devotional strategy all anchor a disposition-trigger to an existing process boundary — implementable as one routine, not four.
- **06 + 09 + 18** (B+E): weekly review, role balance, and the Vision Builder hierarchy form one "governance of the plan" cluster.
- **03 + 04** (shared A, opposite C-value): deep work and shallow-work batching are the matched high/low quality-precondition pair the rest of the calendar assumes.
- **10 + 17** (G): the only two principles using explicit process chaining.
- **12 + 13** (E+C): Koe's Vision/Path/Priority and Grove's MBO/TRM are the same goal-hierarchy-plus-quality-gate pattern at personal vs. managerial scale.
- **04 + 19** (F): shallow-work batching and the strategy matrix's "Batch" quadrant are the same mechanism, one generic, one with a sharper classifier.
- **16 stands alone** (H): the vault's one deliberate check against over-individualizing every failure.

</details>

---

## 2. Nutzwertanalyse

### Criteria and weights (unchanged)

| Criterion | Weight | What it measures |
|---|---|---|
| **Performance (P)** | 35% | Real output/results improvement if practiced consistently |
| **Focus (F)** | 25% | Direct contribution to protecting or improving attention/concentration quality |
| **Ease of Adaptation (A)** | 20% | How readily a person can behaviorally adopt it |
| **Ease of Implementation (I)** | 20% | How cheaply it fits the existing markdown/calendar/Obsidian system |

**New caveat this version surfaces:** these four criteria assume the thing being scored is a *practice* — something you do on a recurring basis. Two principles (17, and especially 21) are not practices; they're **architecture** — one-time or occasional investments in the system itself, not habits. Scoring them on the same four criteria as, say, a morning ritual, structurally under-rates them, because "Ease of Adaptation" barely applies to a principle nobody is meant to *practice* daily. Their scores are reported below for completeness and comparability, but see the separate "Foundational / architecture" note rather than reading their low rank as "not worth doing."

### Scoring table (22 principles)

| # | Principle | P | F | A | I | **Nutzwert** |
|---|---|---|---|---|---|---|
| 03 | Deep Work Philosophies | 5 | 5 | 3 | 3 | **4.20** |
| 01 | Parkinson's Law & Time Boxing | 4 | 3 | 5 | 5 | **4.15** |
| 02 | Time Blocking & Calendar Theming | 4 | 4 | 4 | 4 | **4.00** |
| 05 | Rituals — Morning & Shutdown | 3 | 4 | 4 | 5 | **3.85** |
| 12 | Focus, Vision & the Good Life (Koe) | 4 | 5 | 3 | 3 | **3.85** |
| 07 | Habit Stacking & Implementation Intentions | 3 | 3 | 5 | 5 | **3.80** |
| 19 | Strategy Matrix — Impact × Speed | 4 | 3 | 4 | 4 | **3.75** |
| 04 | Shallow Work, Batching & Buffers | 3 | 4 | 4 | 4 | **3.65** |
| 08 | Energy Management & Circadian Scheduling | 4 | 4 | 3 | 3 | **3.60** |
| 14 | Self-Image & Psychology of Winning (Waitley) | 3 | 3 | 4 | 5 | **3.60** |
| 06 | Weekly & Quarterly Review | 4 | 3 | 3 | 4 | **3.55** |
| 17 | Calendar as Task Orchestration | 5 | 3 | 2 | 2 | **3.30** |
| 10 | Build-Measure-Learn & Validated Learning | 5 | 2 | 2 | 3 | **3.25** |
| 13 | Managerial Leverage & Output (Grove) | 5 | 2 | 2 | 3 | **3.25** |
| 15 | Redeeming the Time (Morgan) | 2 | 3 | 4 | 5 | **3.25** |
| 09 | Role Balance & Lead Measures | 4 | 2 | 3 | 3 | **3.10** |
| 16 | Internet Addiction as Social Configuration (Friedman) | 3 | 5 | 2 | 2 | **3.10** |
| 18 | Vision Builder — Decomposition Hierarchy | 4 | 2 | 3 | 3 | **3.10** |
| 20 | The Cadence Ladder and the Scheduling Queue | 4 | 2 | 3 | 3 | **3.10** |
| 22 | Hierarchical Control Theory (Powers) | 4 | 2 | 2 | 3 | **2.90** |
| 11 | Facilitation Principles for Meetings | 3 | 2 | 3 | 3 | **2.75** |
| 21 | Time as a Fractal Tree (BFO process recursion) | 3 | 2 | 2 | 2 | **2.35** |

Principle 22 scores lower than its conceptual weight would suggest for the same reason 21 does, just to a lesser degree: Performance is genuinely high (P4 — a real reframe of the whole system, not a minor tip), but Ease of Adaptation is low (A2) because organizing around "controlled perceptions" instead of tasks is a real unlearning exercise, not a checklist item, and Ease of Implementation is moderate (I3) because it reuses `guided_by`/cadence fields already introduced by 20/21 rather than needing new tooling from scratch.

### Value/Ease quadrant

Value = average(P, F); Ease = average(A, I). Classified by Ease ≥ 4.0 first, then split by Value:

- **Quick wins** (low friction, worth doing regardless): 01, 02, 04, 05, 07, 14, 19
- **Nice-to-have** (low friction, lower value): 15
- **Strategic bets** (high value, higher friction): 03, 08, 12, 16, 17
- **Balanced / ongoing governance** (moderate both): 06, 09, 10, 13, 18, 20, **22** *(new — Value 3.0, Ease 2.5)*
- **Reconsider / context-gated** (lower value, higher friction, only worth it if the precondition applies): 11
- **Foundational / architecture** (scoring framework doesn't really apply — see caveat above): 21 *(Value 2.5, Ease 2.0 — mechanically "Reconsider," but for a different reason than 11: not context-gated, just not a recurring practice)*

---

## 3. Structural centrality — what the system actually depends on

The Nutzwertanalyse answers "which principle is the best standalone practice." It's a different question from "which principle is the rest of the system actually built on top of." For that, count how many times each principle is cross-referenced *inside the body text of the other 21 principle files* (not the index, not this analysis — those would trivially reference all 22 once each and add no signal). This is a plain count, not a judgment call:

| Rank | # | Principle | Times cited by other principles |
|---|---|---|---|
| 1 | 06 | Weekly & Quarterly Review | **23** |
| 2 | 09 | Role Balance & Lead Measures | **11** |
| 3 | 05 | Rituals — Morning & Shutdown | 8 |
| 4 | 08 | Energy Management & Circadian Scheduling | 7 |
| 5 | 01 | Parkinson's Law & Time Boxing | 6 |
| 6= | 03, 04 | Deep Work; Shallow Batching | 5 each |
| 8 | 12 | Focus, Vision & the Good Life (Koe) | 4 |
| 9= | 10, 17 | Build-Measure-Learn; Calendar Orchestration | 3 each |
| 11= | 02, 07, 18, 20 | Time Blocking; Habit Stacking; Vision Builder; Cadence Ladder | 2 each |
| 15= | 19, 21 | Strategy Matrix; Fractal Tree | 1 each |
| 17= | 11, 13, 14, 15, 16, 22 | Meetings; Grove; Waitley; Morgan; Friedman; HCT | 0 each |

**06 is not close.** The next-highest count (09, at 11) is less than half of 06's. Almost every principle in this vault — 03, 04, 05, 07, 08, 09, 10, 12, 13, 14, 15, 17, 18, 19, 20, 21 — explicitly routes some part of its own feedback loop through the weekly/quarterly review. Remove 06 and roughly three-quarters of the other principles lose the mechanism that keeps them from silently drifting.

The zero-citation group (11, 13, 14, 15, 16, 22) is informative too: these are the vault's context-gated principles (11, 13 — only actionable if you run meetings or manage people), its faith/personal-development entries that stand somewhat apart in tone (14, 15), its deliberate outlier (16), and the newest addition (22, not yet cited simply because nothing has been revised to cite it — expect this to change as other principles get touched again).

---

## 4. The three most important principles

Two independent lenses, and they don't pick the same three principles — which is itself the finding worth stating plainly before answering.

- **By Nutzwertanalyse (standalone value):** 03 (Deep Work, 4.20), 01 (Time Boxing, 4.15), 02 (Time Blocking, 4.00).
- **By structural centrality (what the system depends on):** 06 (Review, 23 citations), 09 (Role Balance, 11), 05 (Rituals, 8).

Zero overlap between the two top-threes. That's not a contradiction — they measure different things. The Nutzwert top-3 is "if you could only *practice* three things, these return the most." The centrality top-3 is "if you deleted three notes, these would break the most other notes."

**01 and 02 are close to redundant with each other** — the original cluster analysis (Part 1) already noted they're the same partitioning mechanism (A) at two grain sizes, so counting both toward "the top 3" mostly double-counts one idea. That redundancy is the deciding factor in resolving the two rankings into one final answer:

1. **`principles/03` — Deep Work Philosophies.** The single highest standalone-value practice in the vault (Nutzwert 4.20) — the thing that most directly converts protected time into real output, and the reason the whole system bothers protecting time at all.
2. **`principles/01` — Parkinson's Law & Time Boxing.** The load-bearing primitive: binding a process to a hard temporal boundary is the one move nearly every other scheduling principle (blocking, batching, rituals, deep work itself) assumes already exists. It wins the tie with 02 because 02 is largely 01 applied at a coarser grain, not a separate idea.
3. **`principles/06` — Weekly & Quarterly Review.** Not in the Nutzwert top-3 (3.55, mid-table) but the system's actual structural hub by a wide margin (23 citations, more than double the next-highest). Everything else in this vault — including 01 and 03 — degrades into a one-time setup rather than a living system without this principle's feedback loop running underneath it.

Read together: **01 is the foundation, 03 is the highest-return use of that foundation, and 06 is the loop that keeps both of them (and everything else) honest over time.** `principles/09` (Role Balance) is the strongest fourth — it's what stops the whole system from optimizing purely for output at the expense of the rest of a life — but three is three; if forced to add a fourth, that's the one.
