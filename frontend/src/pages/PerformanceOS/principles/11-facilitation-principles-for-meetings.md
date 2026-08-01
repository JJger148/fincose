---
title: Facilitation Principles for Meetings That Matter
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-05
tags: [meetings, facilitation, principle]
---

## Summary

Weisbord and Janoff's reframe in *Don't Just Do Something, Stand There!* is that a facilitator's job is not to fix people's behavior but to change the conditions under which they interact, then get out of the way — get the whole system in the room, state one bounded task, hold the time boundary, and let people be responsible for their own participation. Anxiety and projection during real work are treated as normal by-products to tolerate, not resistance to manage away; the discipline is doing *less*, more precisely, so others can do more.

## BFO classification

A meeting is a **process** (bucket 4), `process_class: social`, that realizes a relational **role** (bucket 3) — facilitator, participant, decision-maker. The "container" (a single bounded task inside a bounded time) is a **temporal region** (bucket 6) with a hard boundary — the same time-boxing pattern as `principles/01`, applied at the scale of one meeting instead of a workday. "Get the whole system in the room" is a precondition on which **material entities** (bucket 1) participate: the process is not well-formed, and its output isn't trustworthy, unless the right people are actually present.

## The pattern

1. **Get the whole system in the room.** Invite decision-makers and doers together, not sequentially — sequential briefings lose exactly the information a facilitator most needs surfaced.
2. **State the task and hold it.** Prepare thoroughly beforehand; once the meeting starts, your role shifts from controlling content to facilitating the container.
3. **Explore the whole elephant before acting on any part.** Use go-rounds so every perspective is heard before anyone jumps to a solution.
4. **Let people be responsible** for their own participation and outcomes — don't assume bad motives or impose discipline no one asked for.
5. **Find genuine common ground** rather than forcing consensus; spend time where real agreement already exists instead of manufacturing it.
6. **Make friends with anxiety and expect projection.** Discomfort during real change is productive, not a signal something has gone wrong.
7. **Be a dependable authority.** Hold the time boundary consistently, and only commit to what you will actually follow through on — say "no" often enough that "yes" still means something.

## Calendar implementation

- `process_class: social`, with an explicit `duration_minutes` acting as a hard container (see `principles/01`) — the meeting ends at the boundary regardless of whether the agenda "feels" finished.
- `role` names who the meeting serves relationally (team, partner, founder-peers).
- Set `inputs` to the pre-read/agenda and `outputs` to the decisions/notes — this turns the meeting into a traceable information artifact instead of a black box.

## Obsidian usage

```dataview
TABLE duration_minutes, outputs
FROM "calendar"
WHERE process_class = "social" AND !outputs
```

Rows with no `outputs` are containers that opened but never closed — meetings that happened without anything decided or recorded.

## Sources

- Mindtools, [Don't Just Do Something, Stand There!](https://www.mindtools.com/aio6hzc/dont-just-do-something-stand-there/)
- Ten Principles for Leading Meetings That Matter, [PDF summary](https://www.tonnievanderzouwen.nl/wp-content/uploads/2013/09/Ten-principles-for-leading-meetings-that-matter.pdf)
