---
title: Frontmatter Schema Reference
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-02
tags: [ontology, schema, obsidian]
---

# Frontmatter Schema Reference

Every `.md` file in this vault (principle notes, templates, calendar entries) starts with the same YAML block. This is what makes the vault queryable from Obsidian's **Dataview** plugin, exportable to `.ics`, and (optionally) indexable by a tool like `mdaifs`.

## Fields

| Field | Required | Values | BFO grounding |
|---|---|---|---|
| `title` | yes | free text | — (label of the information artifact) |
| `bfo_type` | yes | `process` \| `temporal_region` \| `disposition` \| `role` \| `function` \| `quality` \| `site` \| `information_artifact` | which of the seven buckets this file's *subject* belongs to (`function` is scoped to a tool/AI system's designed capability — e.g. summarize, classify, draft — never to what a human does; use `process_class` for that) |
| `process_class` | if `bfo_type: process` | `deep_work` \| `admin` \| `ritual` \| `recovery` \| `social` \| `learning` \| `transition` | subtype of `process` — maps to a calendar color/category |
| `role` | recommended for processes | one of the roles you define in `principles/09-role-balance-lead-measures.md` | the `role` (realizable entity) this process realizes |
| `energy_required` | recommended for processes | `low` \| `medium` \| `high` | the `quality` precondition needed to execute the process well |
| `duration_minutes` | for scheduled items | integer | size of the `temporal_region` the process is boxed into |
| `recurrence` | for scheduled items | `daily` \| `weekdays` \| `weekly:<day>` \| `none` | whether the process is a one-off or a `ritual` |
| `inputs` | optional, for processes | array of paths/URIs to other files or artifacts | `information_artifact` instances this process reads — assembled into the block's expanded view (the "Process Capsule"), never inferred silently |
| `outputs` | optional, for processes | array of paths/URIs | `information_artifact` instances this process produces — the write-back that lets a later process reference this one's results |
| `depends_on` | optional, for processes | array of other calendar entries' identifiers | marks this process as a temporal part of a larger multi-day process (e.g. `validate` depends on `receive-invoice`) — chains via the same `hasOutput`/`hasInput` relations already used elsewhere, not a new relation type |
| `uid` | yes, for `calendar/events/<uid>.md` | string, immutable, assigned once at creation | RFC 5545 UID — identity anchor for recurrence, exceptions, and (when shared) cross-channel correlation. Never derived from content — renaming the file's title must not change it |
| `sequence` | yes, for `calendar/events/<uid>.md` | integer, starts at 0 | RFC 5545 SEQUENCE — increments only when a *shared* event is mutated after negotiation. Solo events (`channel: internal`) stay at 0 |
| `dtstart` | yes, for `calendar/events/<uid>.md` | ISO 8601 UTC instant of the first occurrence | Paired with `tzid`; local wall-clock time is authoritative for recurrence — the engine derives each occurrence's UTC instant from `local_start` + `tzid`, so DST shifts the UTC instant, never the intended local time |
| `tzid` | yes, for `calendar/events/<uid>.md` | IANA zone name | See `dtstart` |
| `rrule` | for recurring events | bounded RFC 5545 subset: `FREQ=DAILY\|WEEKLY\|MONTHLY;BYDAY=...;INTERVAL=...;COUNT=...\|UNTIL=...` | Supersedes the older `recurrence` enum for anything under `calendar/events/` — expressive enough for nth-weekday and multi-day-per-week patterns the old enum couldn't state |
| `channel` | yes, for `calendar/events/<uid>.md` | `ics` \| `email` \| `internal` | Which channel this event's negotiation runs over. `internal` for solo events — no negotiation surface, no attendees, `sequence` never increments |
| `status` | yes | `draft` \| `active` \| `archived` | lifecycle of the information artifact itself |
| `created` | yes | `YYYY-MM-DD` | — |
| `last-reviewed` | recommended | `YYYY-MM-DD` | staleness check, same convention as `mdaifs`'s freshness field |
| `tags` | optional | array of strings | Obsidian tag graph |

## Example: a deep-work block

```yaml
---
title: Draft chapter — deep work
bfo_type: process
process_class: deep_work
role: writer
energy_required: high
duration_minutes: 90
recurrence: weekdays
status: active
created: 2026-07-02
last-reviewed: 2026-07-02
tags: [writing, deep-work]
---
```

## Example: a concept/principle note

```yaml
---
title: Parkinson's Law and Time Boxing
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-02
tags: [time-boxing, principle]
---
```

## Compatibility with `mdaifs`

[`mdaifs`](https://github.com/KardungLa/mdaifs) expects `title`, `owner`, `type`, `status`, `created` as required fields, with `type` drawn from an enum (`process/template/policy/decision/minutes/result/concept`) and optional `department`, `last-reviewed`, `tags`. This vault's schema is a superset built for personal use rather than an org — if you want to run `mdaifs` (BM25/semantic search, knowledge-graph queries, freshness reports) directly against this folder, add two fields to each file:

```yaml
owner: self
type: concept   # or template/result, depending on the file
```

`mdaifs`'s graph builder will then pick up `tags`, `status`, and links between files automatically — nothing else needs to change, since `bfo_type`/`process_class`/`role` are simply extra fields it will ignore.

## Compatibility with a plain calendar UI

Fields relevant to scheduling (`duration_minutes`, `recurrence`, `process_class`, `title`) are exactly the fields `calendar/export/ideal_week_to_ics.py` reads to generate a standard `.ics` file — any calendar app (Google Calendar, Apple Calendar, Outlook) can import or subscribe to that file. `process_class` becomes the event `CATEGORY`, which most calendar UIs let you color-code, recreating the "calendar theming" pattern visually even outside Obsidian. See `calendar/event-types.md` for the suggested color legend.
