---
title: Internet Addiction as Social Configuration, Not Personal Pathology
bfo_type: information_artifact
type: concept
status: active
created: 2026-07-05
tags: [attention, platforms, emaline-friedman, principle]
---

## Summary

Emaline Friedman's *Internet Addiction: A Critical Psychology of Users* argues against treating compulsive digital engagement as an individual pathology to be diagnosed and willpower-fixed. Using Deleuze and Guattari's schizoanalysis, she reframes "internet addiction" as a social configuration produced jointly by the user and the platform's engineered "extraction machine" — the infinite scroll, notification design, and variable-reward mechanics that are built, deliberately, to capture attention and harvest data. Her call is to *politicize rather than pathologize*: distinguish the genuinely self-creative, identity-building uses of social platforms from the extractive uses engineered into the same interface, and recognize that some of the fix is structural (platform design, political economy), not purely a matter of personal discipline. This is the one principle in this index that functions as a corrective to the others rather than a scheduling technique — it questions the premise that every attention problem is solvable by better individual habits.

## BFO classification

This principle is unusual in this vault because it argues that a conventional analysis collapses two distinct buckets into one. A compulsive-checking **process** (bucket 4) is standardly explained by a **disposition** (bucket 3b) in the user alone — the individualizing move Friedman objects to. Her correction: the same process is co-produced by a **function** (bucket 3c) engineered into the platform — and this vault's own schema already scopes `function` specifically to "a tool/AI system's designed capability... never to what a human does" (see `ontology/frontmatter-schema.md`), which is exactly the bucket an app's infinite-scroll or notification design belongs in. The platform itself is a **site** (bucket 5) — an immaterial entity you inhabit, engineered rather than neutral. Treating "internet addiction" as pure disposition, with no Function or Site in the analysis, is the category error this principle exists to flag.

## The pattern

1. **Before treating a digital-engagement problem as a personal willpower failure, ask whether it's a designed Function of the tool.** Variable-ratio rewards and infinite scroll are engineered to produce exactly the compulsive process you're experiencing — misattributing an engineered capture mechanism to personal weakness sets willpower-only fixes up to fail.
2. **Distinguish self-creative use from extractive use.** The same hours on a platform can be genuine identity work, connection, or expression, or can be engagement engineered purely to harvest attention and data — the appropriate response differs by which one you're actually doing.
3. **Change the Site/Function pairing, not just your own discipline.** Notifications off, friction added (remove infinite scroll, grayscale, blockers), or leave platforms whose Function structurally opposes your stated Vision (`principles/12`) — these are environment-level fixes, not habit-level ones.
4. **Treat repeated "failed" digital-detox attempts as evidence about the system's engineering, not only about your character.** A habit-stacking failure (`principles/07`) against an engineered extraction Function is a different problem than an ordinary habit-stacking failure.
5. **Where individual fixes hit a ceiling, the response is legitimately collective or political**, not only personal — not every attention problem reduces to a better morning ritual.

## Calendar implementation

- Any block whose `site` is a high-extraction platform during `process_class: deep_work` or `ritual` should be blocked at the tool/OS level, not just left off the calendar — a scheduled block isn't self-enforcing against a competing engineered Function running on the same device.
- Batch unavoidable platform time into an explicit `process_class: admin` block with a hard boundary, the same discipline `principles/04` already applies to shallow work — rather than letting it leak continuously across the day.
- When the weekly review (`principles/06`) finds a low-quality period, check whether the cause was a platform's Function pulling attention back, not only personal fatigue (`energy_required`) — these have different fixes.

## Obsidian usage

```dataview
TABLE sum(duration_minutes) AS "Minutes"
FROM "calendar"
WHERE contains(tags, "extraction-site")
GROUP BY site
```

Tag deliberate, self-creative platform use separately (e.g. `self-creative-use`) from unstructured/extractive use so the weekly review can see the split, not just total screen time.

## Sources

- Routledge, [Internet Addiction: A Critical Psychology of Users](https://www.routledge.com/Internet-Addiction-A-Critical-Psychology-of-Users/Friedman/p/book/9780367172954)
- Taylor & Francis, [Internet Addiction — Emaline Friedman](https://www.taylorfrancis.com/books/mono/10.4324/9780429056055/internet-addiction-emaline-friedman)
- Amazon, [Internet Addiction (Concepts for Critical Psychology)](https://www.amazon.com/Internet-Addiction-Concepts-Critical-Psychology/dp/036717295X) (chapter listing: Introduction; A Brief Take on "Internet Addiction" in Psychology; Schizoanalysis, Technology, and Sociality; Users and Technologies of Self; Extraction Machine of Social Media; Data Collection and the Relation to Capital)
