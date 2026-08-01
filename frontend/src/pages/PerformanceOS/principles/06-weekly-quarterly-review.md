---
title: Weekly and Quarterly Review
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-02
tags: [review, planning, principle]
---

## Summary

A weekly template is not a schedule for one specific week — it's a reusable guideline for what an ideal week normally looks like, reviewed and adjusted quarterly rather than rebuilt daily. Reducing planning to "does this week match the template, and where does it need to deviate" is what makes weekly planning cheap enough to sustain. A cadence of accountability — reviewing what produced a good week versus a bad one — is what turns a static template into a system that improves.

## BFO classification

The review is a **process** (bucket 4) whose primary product is not physical output but an updated **information artifact** (bucket 7): next week's plan, or a revised `calendar/ideal-week.md`. It is also the mechanism that keeps the **role** portfolio (bucket 3) honest — the review is where you check whether every role you hold actually got a process scheduled against it during the period, not just the roles that made noise.

## The pattern — weekly

1. **Plan the week before it starts**, working backward from what's already fixed (hard blocks) to find open time.
2. **Compare against the template, don't rebuild from scratch.** The template absorbs 90% of the decision load; the weekly review only needs to handle this week's exceptions.
3. **Build exception-handling routines** for predictable disruptions (a recurring meeting that runs long, a mastermind every two weeks) rather than re-deciding around them each time they occur.
4. **Score the week against lead measures**, not just outcomes — e.g. hours in deep work, ritual consistency — since lead measures are what you actually control day to day.
5. **Log what caused deviation**, briefly, so patterns become visible over months rather than being re-discovered each week.

## The pattern — quarterly

1. **Revisit the template itself**, not just the week's content — does the theming (which day is deep-work day, which is admin day) still match current workload and life circumstances?
2. **Check role coverage** across the quarter: which roles got consistently realized, which were consistently squeezed out?
3. **Retire or add rituals** based on what's actually sticking versus what's aspirational.
4. **Update `calendar/ideal-week.md` and regenerate the `.ics` file** — the quarterly review is the point where the source-of-truth document, not just this week's calendar, changes.

## Calendar implementation

- `process_class: ritual`, `recurrence: weekly:<day>` for the weekly review (e.g. Friday afternoon or Sunday evening); `recurrence: none` with a manually-scheduled quarterly recurrence for the deeper review.
- The weekly review block should sit immediately before the coming week's planning block — reviewing last week and planning next week in one sitting closes the loop in a single process rather than two disconnected ones.

## Obsidian usage

`templates/weekly-template.md` and `templates/quarterly-review-template.md` both include a short prompt set; log answers directly into the daily/weekly note rather than a separate document, so Dataview can roll up consistency over time:

```dataview
TABLE deep_work_minutes, ritual_completion
FROM "calendar"
WHERE process_class = "ritual" AND contains(tags, "weekly-review")
SORT created DESC
LIMIT 12
```

## Sources

- The Deep Life (Cal Newport), [Ep. 316: Weekly Templates](https://www.thedeeplife.com/podcasts/episodes/ep-316-weekly-templates/)
- Michael Sliwinski, [How I Plan My Week — Cal Newport's Weekly Template](https://michael.team/week/)
- Dan Silvestre, [Deep Work by Cal Newport: Summary and Notes](https://dansilvestre.com/summaries/deep-work-summary/) (cadence of accountability, scoreboard)
