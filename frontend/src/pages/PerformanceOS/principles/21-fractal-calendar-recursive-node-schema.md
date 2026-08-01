---
title: Time as a Fractal Tree — Recursive Process Composition Within a BFO Frame
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-05
tags: [fractal, data-model, ux, bfo, principle]
---

## Summary

A user-authored design synthesis — this note revises and corrects an earlier draft of itself. The corrected core claim: **a fractal calendar is not an ontology; it's a recursive visualization of temporal entities**, and Basic Formal Ontology (BFO 2020) already supplies the semantic backbone it needs, natively, with no distortion required. BFO already treats **occurrents** (processes) as recursively composed of sub-processes with temporal parts — Life Process ⊃ Career Process ⊃ Startup Process ⊃ Sprint Process ⊃ Daily Process ⊃ Coding Session — so "zooming" through scale is just walking BFO's existing part-of relation among occurrents, not inventing a new structure. What's genuinely fractal is specifically the *process* hierarchy. Independent continuants (the company, the person — things that persist through and participate in many processes), generically dependent continuants (goals, plans, documents — information that can be represented, copied, and can *guide* a process without being part of its process tree), qualities (motivation, energy — things that inhere in a person and change continuously), and temporal regions (a Tuesday, a Quarter — where a process occurs, not a process itself) each keep their own distinct BFO category and relate to the process tree through named relations (`realizes`, `consumes`, `produces`, `part_of`, `occurs_during`, `guided_by`) rather than becoming additional nodes woven into one undifferentiated tree.

This corrects the previous version of this principle, which proposed one uniform node schema spanning temporal regions, plans, and processes alike, disambiguated only by a `bfo_type` field. That was too loose. The sharper model: recursion belongs specifically to occurrents; everything else participates in that recursive process tree by relation, not by joining it as a peer node.

## BFO classification

| BFO category | Example | Relation to the process tree |
|---|---|---|
| **Independent continuant** (bucket 1) | "Build AI Company," a Person, a Role-holder | Participates in many processes across the tree; persists through all of them |
| **Generically dependent continuant** (bucket 7-adjacent — information) | A Goal ("Release MVP"), a Plan ("Quarter Plan"), a Document | **Guides** a process (`guided_by`) — is not itself a parent process, does not sit in the tree |
| **Specifically dependent continuant → Quality** (bucket 2) | Motivation = high, an energy state | Inheres in the continuant executing the process; a precondition on the process, not a node in its tree |
| **Occurrent → Process** (bucket 4) | Life Process, Career Process, Sprint Process, Coding Session | **Recursively composed** of sub-processes via native BFO mereology — this is the actual fractal structure |
| **Temporal region** (bucket 6) | A Quarter, a Tuesday | Where a process **occurs during** — an anchor, not a tree node |

The vault's existing rule — "a calendar entry is never the process itself" (`ontology/BFO-MAPPING.md`) — is exactly why the earlier draft's single uniform schema was a step too far: it risked treating a Quarter (temporal region) and a Goal (generically dependent continuant) as if they were peers of a Sprint Process (occurrent) just because all three were rendered the same way. The correction: the schema can stay uniform *as a note format*, but the relations a given node participates in must stay typed and distinct.

Reviews get the same correction. `principles/06` already classifies a review correctly — "the review is a process whose primary product is not physical output but an updated information artifact" — so this principle doesn't need to fix that; it only extends the same discipline down to every scale. At any scale, a cycle produces four genuinely distinct artifacts, not one "notes" blob: **reality** (what happened, traced by the process's own record), **plan** (what was intended — a `guided_by` reference, not a copy of it), **forecast** (prediction for the next cycle), and **evaluation** (the reflection produced by the review process). Most software conflates all four into one freeform note field; BFO's discipline is precisely that they're different kinds of thing.

## The pattern

1. **Recurse the process tree, not a generic node tree.** Model Life → Career → Company/Startup → Sprint → Day → Session as nested occurrents (`part_of`) — the same native BFO mereology that already lets a day contain sessions, extended consistently to every scale instead of stopping at day/week.
2. **Keep temporal regions as anchors, not tree nodes.** A Quarter or a Tuesday is where processes `occur_during`, not a peer in the process tree — don't give Year/Month/Week/Day their own `parent`-chain nodes; they stay exactly the `dtstart`/`duration_minutes` binding `principles/01` and `02` already use.
3. **Separate `part_of` from `guided_by`.** A Coding Session is `part_of` a Writing Day (occurrent-to-occurrent). The same Coding Session is `guided_by` a Quarter Plan or a Goal (process-to-plan) — a different relation, because a plan is a generically dependent continuant, not a parent process. Collapsing these two relations into one was the mistake in this principle's first draft.
4. **Give continuants, qualities, and plans their own distinct representation**, never folded into the process tree as extra leaves. "Build AI Company" (independent continuant), "Motivation: high" (quality), and "Release MVP" (generically dependent continuant/goal) are not occurrents and shouldn't sit in the same `parent` chain as Sprint → Day → Session.
5. **Keep reality, plan, forecast, and evaluation as four distinct fields per review cycle**, at every scale — extending what `principles/06` already does for the week down to a single Coding Session's own two-line plan/reflection.
6. **Encode calendar entries as typed relationships, not flat records**, specifically so a human or an AI agent can reason over them: `realizes` (role), `consumes`/`produces` (inputs/outputs), `part_of` (parent), `occurs_during` (temporal region), `guided_by` (plan). A flat `{event, start}` record can't answer "does this session have its prerequisite artifact yet" or "does this process actually serve the goal it claims to"; a typed relationship graph can.
7. **Let the UI navigate the ontology, not a synthetic "Events" list.** Clicking a temporal region should reveal the processes occurring during it, their participants, the plans guiding them, and the artifacts they consume/produce — not a bare list of appointment titles.

## Calendar implementation

- Two distinct relation fields, not one: **`parent`** (occurrent `part_of` occurrent — a Coding Session's `parent` is its Writing Day) and **`guided_by`** (occurrent `guided_by` a plan/goal note — a Coding Session's `guided_by` might be a Quarter Plan or a Goal from `principles/18`'s Vision Builder tree). This corrects the earlier draft's single `parent` field, which conflated the two.
- The Vision → Milestone → Goal → Task hierarchy (`principles/18`) stays a tree of **generically dependent continuants** (plans/goals) — it does not merge into the process tree. A Task in that tree is linked *from* the actual scheduled process (a calendar block) that realizes it via `guided_by`, rather than being the same node as that process.
- `role` continues to encode `realizes`; `inputs`/`outputs` continue to encode `consumes`/`produces` — both already exist in `ontology/frontmatter-schema.md`. This principle adds no new fields there; it only names the BFO relation each existing field already implements.
- Temporal regions (Year/Quarter/Month/Week/Day) need no recursive tree structure at all — `dtstart`, `duration_minutes`, `tzid`, `rrule` already fully capture `occurs_during`. This principle explicitly recommends *against* modeling them as recursive nodes, correcting the earlier draft's suggestion to do so.
- A review at any scale (Session, Day, Week, Quarter — extending `principles/06`) should log `reality`, `plan` (a `guided_by` reference), `forecast`, and `evaluation` as four distinct fields, not one note — this is what lets a later query ask "how often does reality diverge from plan at the Session scale vs. the Quarter scale," a diagnostic collapsed note-taking can't support.

## Obsidian usage

Every process guided by a given Goal, across every scale, regardless of its `parent` chain:

```dataview
LIST
FROM "calendar"
WHERE guided_by = [[Release MVP]]
```

Direct children in the process tree (part_of specifically, not guided_by):

```dataview
LIST
FROM "calendar"
WHERE parent = this.file.link
```

Reality-vs-plan divergence at any scale:

```dataview
TABLE reality, plan, evaluation
FROM "calendar"
WHERE guided_by AND reality
SORT dtstart DESC
```

## Sources

User-authored design synthesis (this session, 2026-07-05) — a revision of, and correction to, this principle's own first draft, not drawn from a published source. Builds explicitly on BFO 2020 itself (already the vault's foundational ontology, see `ontology/BFO-MAPPING.md`) as the semantic backbone, plus the same named inspirations from the earlier draft, cited for context: Google Maps (infinite semantic zoom), VS Code Explorer (recursive expand/collapse hierarchy), Figma (infinite canvas), Git (branching history of plans), Obsidian (linked graph — the same tool this vault already runs on), and TradingView (multi-scale time navigation and overlays).
