---
title: Build-Measure-Learn and Validated Learning
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-05
tags: [lean-startup, validated-learning, principle]
---

## Summary

Eric Ries's core claim in *The Lean Startup* is that turning an idea into a product is a scientific process, not a craft one: form a falsifiable hypothesis about what people want, build the smallest possible test of it, measure against one pre-declared metric, and decide — explicitly, on a schedule — whether to pivot or persevere. "Innovation accounting" exists because revenue and market share arrive too late to steer by; the thing to track instead is validated learning, and the discipline is refusing vanity metrics (signups, pageviews) that always go up and never tell you what to do next.

## BFO classification

Build, Measure, and Learn are three **process** (bucket 4) sub-steps chained as temporal parts of one larger process via `hasOutput`/`hasInput` — the exact "cross-day process chain" pattern already described in `ontology/BFO-MAPPING.md`, just applied to a product-development loop instead of an invoice workflow. The hypothesis is an **information artifact** (bucket 7): a falsifiable claim, written down before the Build step starts, so the Learn step has something concrete to confirm or overturn rather than a retroactively-rationalized story. The pivot/persevere decision updates the founder **role**'s (bucket 3) working belief — the disposition-level assumption the whole Path (see `principles/12`) is currently built on.

## The pattern

1. **Write the riskiest assumption as a falsifiable hypothesis** before building anything — if you can't say what would prove it wrong, it isn't testable yet.
2. **Build the smallest test that could falsify the hypothesis.** Resist scope creep; an MVP that does more than test the one hypothesis is waste, not thoroughness.
3. **Pick one actionable metric per experiment, declared in advance.** Ignore vanity metrics that trend upward regardless of whether anything is working.
4. **Close every loop with a written decision: pivot or persevere.** An experiment that ends in "let's keep an eye on it" hasn't actually closed.
5. **Run a Five Whys after failures** to find the process-level root cause rather than stopping at the first plausible explanation or a person to blame.
6. **Shrink loop time relentlessly.** A faster, smaller loop beats a slower, more "complete" one — speed of learning is the actual unit of progress.

## Calendar implementation

- Chain three blocks — `process_class: deep_work` (Build), `process_class: admin` (Measure), `process_class: learning` (Learn/decide) — linked with `depends_on` so the calendar renders the whole loop as one traceable cycle (see `ontology/frontmatter-schema.md`).
- `role: founder` (or whichever role owns the experiment); set `outputs` on the Build block to the MVP artifact and `inputs` on the Measure block to that same artifact.
- Review pivot/persevere decisions at the `principles/06` cadence — this is exactly the kind of lag-measure checkpoint that review already exists to force.

## Obsidian usage

```dataview
TABLE decision, dtstart AS "Closed"
FROM "calendar"
WHERE contains(tags, "validated-learning") AND decision
SORT dtstart DESC
```

A loop with no `decision` field set after its Learn step is a loop that hasn't actually closed — the query surfaces those directly.

## Sources

- The Lean Startup, [Principles](https://theleanstartup.com/principles)
- Florian Wahl, [My Key Takeaways from Eric Ries' The Lean Startup](https://medium.com/@flwahl/my-key-takeaways-from-eric-ries-the-lean-startup-ea7d5b41c11c)
