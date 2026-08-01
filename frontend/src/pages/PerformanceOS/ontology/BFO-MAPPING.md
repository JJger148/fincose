---
title: BFO Mapping — The Ontology Behind This System
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-02
tags: [ontology, bfo, foundations]
---

# BFO Mapping

## Why an upper ontology for a personal calendar?

Every productivity system secretly relies on a handful of categories: "task," "event," "habit," "goal," "energy." Most tools leave those categories fuzzy, which is exactly why a to‑do list, a calendar, and a journal drift out of sync — "task" means something different in each app.

[Basic Formal Ontology (BFO 2020)](https://github.com/BFO-ontology/BFO-2020) is the ISO/IEC 21838‑2 top‑level ontology used across hundreds of biomedical, industrial, and (per the [ARCO](https://github.com/Amosk21/ARCO) project) regulatory-classification ontologies to keep exactly this kind of category confusion out of a domain model. It draws one foundational line — **continuant vs. occurrent** — and everything else falls out of it:

- **Continuant** — a thing that persists through time and is *wholly present* at any moment it exists (you, a notebook, a habit, a role).
- **Occurrent** — a thing that happens, unfolds, or spans time and is only ever *partially* present at a moment (a meeting, a deep‑work session, a week).

A calendar is, structurally, a machine for scheduling **occurrents** (processes) into **temporal regions** (time-boxes), performed by **continuants** (you, in a role, exercising a disposition). Once that's made explicit, "time boxing," "time blocking," "habit stacking," and "rituals" stop being separate hacks and become five or six BFO patterns applied consistently. That consistency is what lets the same markdown power an Obsidian vault, a set of `.md` templates, and an actual `.ics` calendar import without the categories silently diverging.

This document follows the **seven-bucket modeling discipline** used by ARCO (material entities, qualities, realizable entities, processes, immaterial entities, temporal regions, information artifacts) — every concept in this vault is required to declare which bucket it lives in.

## The BFO 2020 hierarchy (for reference)

```mermaid
graph RL
	B(continuant)-->A(entity)
	D(specifically dependent continuant)-->B(continuant)
	E(generically dependent continuant)-->B(continuant)
	F(independent continuant)-->B(continuant)
	G(material entity)-->F(independent continuant)
	H(immaterial entity)-->F(independent continuant)
	I(quality)-->D(specifically dependent continuant)
	J(realizable entity)-->D(specifically dependent continuant)
	L(role)-->J(realizable entity)
	M(disposition)-->J(realizable entity)
	N(function)-->J(realizable entity)
	O(site)-->H(immaterial entity)
	C(occurrent)-->A(entity)
	AA(process)-->C(occurrent)
	AB(process boundary)-->C(occurrent)
	AC(temporal region)-->C(occurrent)
	AI(one-dimensional temporal region)-->AC(temporal region)
	AH(temporal interval)-->AI(one-dimensional temporal region)
```

Source: [BFO-2020 README](https://github.com/BFO-ontology/BFO-2020), simplified to the branches this vault actually uses.

## The seven buckets, applied to a life-operating-system

| # | BFO Bucket | What it means here | Examples in this vault |
|---|---|---|---|
| 1 | **Material entity** (independent continuant) | The physical bearer of everything else — you, your body, your tools. Any **Person** distinct from the vault owner (a collaborator, contact, meeting participant) and any **AI Agent** (the running instance that occupies a role in a process) are ontologically identical in kind to `self` — independent continuants, known with varying completeness. Incompleteness of information is not a distinct ontological category. | `self`, notebook, laptop, a collaborator, an AI Agent instance |
| 2 | **Quality** (specifically dependent continuant) | A value that inheres in you *right now* and changes over time without changing what you are. | energy level, cortisol state, focus level, mood |
| 3 | **Realizable entity → Role** | Something you *occupy*, assigned externally, not essential to who you are. | `founder`, `parent`, `athlete`, `writer` — see `principles/09` |
| 3b | **Realizable entity → Disposition** | A standing tendency that gets *realized* by a process when triggered, and can be gained or lost without redesigning the bearer. | "capacity for 90 minutes of sustained focus," a habit |
| 3c | **Realizable entity → Function** | A capability fixed by the bearer's *designed* structure — scoped in this vault to tools and AI systems only, never to what a human does (that stays `process_class`). Distinct from Disposition: a function doesn't wax and wane, it's what the thing was built for. | an AI's designed capability to summarize, classify, or draft; a script's designed capability to calculate |
| 4 | **Process** (occurrent) | The actual thing happening — what a calendar event *is*, ontologically. | a deep-work session, a meeting, a workout, a ritual |
| 5 | **Immaterial entity → Site** | A place a process happens in. | home office, gym, the commute |
| 6 | **Temporal region** | The bounded stretch of time itself — the "box" in time‑boxing. | a 90‑minute interval, a day, a week |
| 7 | **Information artifact** (generically dependent continuant) | A document *about* a process — plannable, copyable, editable. This is what a markdown file or calendar entry actually *is*. | this note, a daily plan, a calendar `.ics` VEVENT |

**The single rule that resolves most modeling confusion:** *a calendar entry is never the process itself.* The entry is an **information artifact** that *prescribes* a **process**, to occur within a **temporal region**, at a **site**, performed by you (**material entity**) while occupying a **role** and realizing a **disposition**. Confusing the plan with the event it describes is the same category error BFO exists to prevent (compare ARCO's separation of "capability" from "documented intended use" — the physical thing vs. the claim about it).

## Core mappings: productivity concepts → BFO

### Time boxing → binding a Process to a Temporal Region with a hard boundary
"Time boxing" is nothing more than the BFO relation between a `process` and a `one-dimensional temporal region`, closed at both ends by a `process boundary`. Parkinson's Law is the empirical observation that an unbounded process (no assigned temporal region) tends to expand to fill whatever region eventually gets assigned to it. See `principles/01`.

### Time blocking → partitioning a larger Temporal Region into non-overlapping child regions
A day is a `temporal interval`. Time blocking mereologically divides that interval into contiguous sub-intervals ("blocks"), each pre-assigned a `process` type before the day starts. "Calendar theming" (Monday = admin, Tuesday = deep work) is doing the same partition one level up, at the `week` interval. See `principles/02`.

### Deep work vs. shallow work → two Process subtypes with different Quality preconditions
Both are `process` subtypes. Deep work is a process that **requires** a high-`quality` state (focus, low cortisol reactivity) to execute well and **produces** a change in a `disposition` (skill). Shallow work has a low quality precondition and produces no disposition change — it's why it batches well and deep work doesn't. See `principles/03` and `04`.

### Rituals → invariant-structure recurring Processes, anchored at Process Boundaries
A ritual is a `process` whose internal sequence of sub-processes is fixed by convention rather than by decision each time — which is exactly what makes it cheap (no willpower/decision cost). Morning rituals anchor to the `process boundary` of waking; shutdown rituals anchor to the `process boundary` of the workday's end. See `principles/05`.

### Habit stacking → chaining a new Disposition's trigger to an existing Process's boundary
A `disposition` is only realized when triggered. Habit stacking attaches the trigger for a new disposition to the `process boundary` (the ending) of an already-automatic process, borrowing its reliability. See `principles/07`.

### Weekly/quarterly review → a periodic Process that regenerates the Information Artifacts
The review is a `process` whose product is not physical but a new/updated `information artifact` (next week's plan) — the recurring re-synchronization between your `role` portfolio, your `disposition` set, and what actually got scheduled. See `principles/06`.

### Energy management → scheduling Processes against your Quality curve
Because `quality` (energy, cortisol, alertness) has a predictable daily shape (see `principles/08`), the scheduling problem is a matching problem: assign high-precondition processes (deep work) to high-quality temporal regions, and low-precondition processes (admin) to low-quality regions.

### Roles and lead measures → keeping every Realizable Entity in the Role bucket represented in the Process schedule
Every recurring `role` you hold (founder, parent, athlete, friend) needs at least one `process` per period that realizes it, or the role atrophies unnoticed because nothing failed loudly. See `principles/09`.

### AI Agents → Material entities distinct from their own Information Artifact substrate
An AI system is two different BFO things at once, and conflating them is a category error: the model/weights/prompts/config are an **information artifact** (same class as any note in this vault — a representation, not the thing itself), while the *running instance* that actually participates in a process and occupies a Role (e.g. "reviewer," "drafter") is a **material entity**, exactly as `self` is the material entity that occupies roles, not `self`'s notes about itself. Only the material-entity instance can bear a Role — an information artifact cannot, any more than a book's text can be "the reviewer." Model an AI Agent with its own file convention (`calendar/agents/<agent-id>.md`), parallel to but distinct from `calendar/people/<person-id>.md`: an AI Agent doesn't have a mailbox, doesn't have RFC 5545 free/busy, and shouldn't be resolved by the same negotiation-channel logic a human contact is.

### Process Capsule → a rendering of an Information Artifact, never a new bucket
A "Process Capsule" — the expanded view you see when opening a calendar block, showing its participants, inputs, running sub-processes, and outputs — is not a new kind of thing. It's the calendar entry's own **information artifact**, rendered in an expanded view assembled from relations (`hasParticipant`, `hasInput`, `hasOutput`, `usesTool`, `performedBy`) that already point at instances of the other six buckets. One artifact, two views: collapsed row, expanded capsule. The capsule **references** a Person, an AI Agent, an input document, an output document — it never *contains* them, because Material entities, Information artifacts, and Qualities cannot be bundled into one mereological whole without violating BFO's same-category parthood discipline. Whether the capsule *shows itself* as a uniform expanded card is a UI decision, not an ontology one — the underlying relations are uniform across every `process_class`; the calm, protected, or dense rendering of them is not (rituals and deep work should rarely, if ever, surface the capsule's structure directly; admin and social blocks often should).

### Cross-day process chains → temporal parts of one larger Process, already covered
A multi-day workflow (e.g. receive an invoice Monday, validate Tuesday, approve Wednesday, pay Thursday) is not a new ontological pattern — it's a single larger `process` whose sub-processes are temporal parts occurring on different days, chained by the same `hasOutput`/`hasInput` relations already used elsewhere in this vault, with each sub-process standing in a `precedes` relation to the next. This is the identical machinery already anchoring rituals at process boundaries, run at a coarser granularity. No new relation type is needed — only a `depends_on` reference between calendar entries (see `ontology/frontmatter-schema.md`) so the calendar can render the chain.

## Frontmatter schema

Every note and calendar entry in this vault carries the same YAML frontmatter spine, so Obsidian (via Dataview/queries), a plain calendar UI (via the `.ics` export), and any BFO-aware or `mdaifs`-style tool reading the raw files agree on what a file *is*. Full field reference: `ontology/frontmatter-schema.md`.

```yaml
---
title: <string>
bfo_type: process | temporal_region | disposition | role | function | quality | site | information_artifact
process_class: deep_work | admin | ritual | recovery | social | learning | transition   # only if bfo_type: process
role: founder | parent | athlete | writer | ...                                          # which Role this process realizes
energy_required: low | medium | high                                                     # Quality precondition
duration_minutes: <int>
recurrence: daily | weekdays | weekly:mon | none
status: draft | active | archived
created: YYYY-MM-DD
last-reviewed: YYYY-MM-DD
tags: [...]
---
```

## On the reference repositories

- **[BFO-2020](https://github.com/BFO-ontology/BFO-2020)** supplies the class hierarchy and vocabulary used throughout this vault (`continuant`, `occurrent`, `process`, `disposition`, `role`, `temporal region`, `site`). No OWL reasoning is required to use this vault day-to-day — the ontology is used the way ARCO uses it: as a discipline for keeping categories honest, not as a runtime dependency.
- **[ARCO](https://github.com/Amosk21/ARCO)** demonstrates the "seven-bucket" modeling discipline this document follows, and the core rule of keeping *reality* (processes, dispositions) separate from *documentation about reality* (information artifacts) — directly applicable to "the plan is not the event."
- **[mdaifs](https://github.com/KardungLa/mdaifs)** is an optional tool: it treats a folder of markdown + YAML frontmatter as a searchable, graph-queryable filesystem (BM25/semantic search, `owner`/`type`/`status` schema, freshness checks). This vault's frontmatter is compatible enough that you can point `mdaifs` at it if you want search/graph queries beyond what Obsidian's Dataview gives you (see `ontology/frontmatter-schema.md` for the compatibility notes).
- **[markdown-dom](https://github.com/brandoncarl/markdown-dom)** defines a DOM-like model of markdown (Sections owning content, addressed by header path) intended for precise, agent-driven editing. Every file in this vault is written with a clean, single-purpose H2 structure specifically so that MDOM-style `find`/`edit` operations (human or AI-agent driven) can target a section without ambiguity — see the "Writing convention" note in the root `README.md`.
