---
title: Ideal Week
bfo_type: information_artifact
type: template
status: active
created: 2026-07-02
last-reviewed: 2026-07-02
tags: [calendar, ideal-week, source-of-truth]
---

# Ideal Week

This is the **single source of truth** for the recurring weekly template (`principles/02`, `principles/06`). Don't edit individual calendar entries by hand — edit this table, then regenerate the `.ics` file with `calendar/export/ideal_week_to_ics.py`. The daily/weekly Obsidian notes reference this file rather than duplicating it.

Sample week below implements the researched patterns: a themed day per weekday (`principles/02`), one protected deep-work window in the empirically-common peak-cortisol late-morning/pre-noon range with buffers around it (`principles/01`, `principles/03`, `principles/04`, `principles/08`), morning and shutdown rituals every workday (`principles/05`), batched admin (`principles/04`), a weekly review/plan block (`principles/06`), and deliberate recovery and role coverage across the week (`principles/08`, `principles/09`). **Treat every time and role as a placeholder — replace with your own actual peak-energy window and role list before generating the `.ics`.**

## Legend

`process_class` values and colors: see `calendar/event-types.md`. `role` values used below: `self`, `founder`, `writer`, `athlete`, `family`, `friend` — replace with your own roles from `principles/09`.

## Schedule

| Day | Start | End | Title | process_class | role | energy_required |
|---|---|---|---|---|---|---|
| Mon | 06:00 | 06:30 | Morning Ritual | ritual | self | medium |
| Mon | 06:30 | 07:00 | Breakfast & Transition | transition | self | low |
| Mon | 07:00 | 09:00 | Deep Work — Priority Project | deep_work | founder | high |
| Mon | 09:00 | 09:15 | Buffer | transition | self | low |
| Mon | 09:15 | 10:00 | Admin Batch — Email & Quick Tasks | admin | founder | low |
| Mon | 10:00 | 12:00 | Weekly Planning & Founder Admin | admin | founder | medium |
| Mon | 12:00 | 13:00 | Lunch & Walk | recovery | self | low |
| Mon | 13:00 | 13:15 | Buffer | transition | self | low |
| Mon | 13:15 | 15:00 | Team Meetings | social | founder | medium |
| Mon | 15:00 | 15:15 | Buffer | transition | self | low |
| Mon | 15:15 | 16:30 | Admin Batch — Follow-ups | admin | founder | low |
| Mon | 16:30 | 17:00 | Shutdown Ritual | ritual | self | low |
| Mon | 18:00 | 19:00 | Family Time | social | family | low |
| Tue | 06:00 | 06:30 | Morning Ritual | ritual | self | medium |
| Tue | 06:30 | 07:00 | Breakfast & Transition | transition | self | low |
| Tue | 07:00 | 09:00 | Deep Work — Priority Project | deep_work | writer | high |
| Tue | 09:00 | 09:15 | Buffer | transition | self | low |
| Tue | 09:15 | 10:00 | Admin Batch — Email & Quick Tasks | admin | founder | low |
| Tue | 10:00 | 12:00 | Deep Work — Secondary Project | deep_work | writer | high |
| Tue | 12:00 | 13:00 | Lunch & Walk | recovery | self | low |
| Tue | 13:00 | 13:15 | Buffer | transition | self | low |
| Tue | 13:15 | 14:30 | Admin Batch — Calls | admin | founder | low |
| Tue | 14:30 | 16:30 | Deep Work — Skill Building | deep_work | writer | high |
| Tue | 16:30 | 17:00 | Shutdown Ritual | ritual | self | low |
| Tue | 18:00 | 19:00 | Exercise | recovery | athlete | medium |
| Wed | 06:00 | 06:30 | Morning Ritual | ritual | self | medium |
| Wed | 06:30 | 07:00 | Breakfast & Transition | transition | self | low |
| Wed | 07:00 | 09:00 | Deep Work — Priority Project | deep_work | founder | high |
| Wed | 09:00 | 09:15 | Buffer | transition | self | low |
| Wed | 09:15 | 12:00 | Meetings Block | social | founder | medium |
| Wed | 12:00 | 13:00 | Lunch & Walk | recovery | self | low |
| Wed | 13:00 | 13:15 | Buffer | transition | self | low |
| Wed | 13:15 | 16:00 | Meetings Block | social | founder | medium |
| Wed | 16:00 | 16:15 | Buffer | transition | self | low |
| Wed | 16:15 | 17:00 | Meeting Follow-up Admin | admin | founder | low |
| Wed | 17:00 | 17:30 | Shutdown Ritual | ritual | self | low |
| Wed | 18:30 | 19:30 | Friends / Social | social | friend | low |
| Thu | 06:00 | 06:30 | Morning Ritual | ritual | self | medium |
| Thu | 06:30 | 07:00 | Breakfast & Transition | transition | self | low |
| Thu | 07:00 | 09:00 | Deep Work — Priority Project | deep_work | writer | high |
| Thu | 09:00 | 09:15 | Buffer | transition | self | low |
| Thu | 09:15 | 10:00 | Admin Batch — Email & Quick Tasks | admin | founder | low |
| Thu | 10:00 | 12:00 | Learning Block — Reading & Study | learning | self | medium |
| Thu | 12:00 | 13:00 | Lunch & Walk | recovery | self | low |
| Thu | 13:00 | 13:15 | Buffer | transition | self | low |
| Thu | 13:15 | 15:00 | Learning Block — Applied Practice | learning | self | medium |
| Thu | 15:00 | 15:15 | Buffer | transition | self | low |
| Thu | 15:15 | 16:30 | Admin Batch — Follow-ups | admin | founder | low |
| Thu | 16:30 | 17:00 | Shutdown Ritual | ritual | self | low |
| Thu | 18:00 | 19:00 | Athlete Training | recovery | athlete | medium |
| Fri | 06:00 | 06:30 | Morning Ritual | ritual | self | medium |
| Fri | 06:30 | 07:00 | Breakfast & Transition | transition | self | low |
| Fri | 07:00 | 08:30 | Deep Work — Priority Project | deep_work | founder | high |
| Fri | 08:30 | 08:45 | Buffer | transition | self | low |
| Fri | 08:45 | 10:00 | Admin Batch — Email & Quick Tasks | admin | founder | low |
| Fri | 10:00 | 12:00 | Meetings Block | social | founder | medium |
| Fri | 12:00 | 13:00 | Lunch & Walk | recovery | self | low |
| Fri | 13:00 | 13:15 | Buffer | transition | self | low |
| Fri | 13:15 | 15:00 | Admin Batch — Loose Ends | admin | founder | low |
| Fri | 15:00 | 16:00 | Weekly Review & Plan Next Week | ritual | self | medium |
| Fri | 16:00 | 16:30 | Shutdown Ritual | ritual | self | low |
| Fri | 17:00 | 19:00 | Family / Social | social | family | low |
| Sat | 08:00 | 08:20 | Light Morning Ritual | ritual | self | low |
| Sat | 09:00 | 10:30 | Personal Project (optional deep work) | deep_work | writer | medium |
| Sat | 10:30 | 12:30 | Athlete Training / Outdoors | recovery | athlete | medium |
| Sat | 13:00 | 18:00 | Family & Social Time | social | family | low |
| Sat | 20:00 | 20:15 | Light Evening Reflection | ritual | self | low |
| Sun | 08:30 | 08:50 | Light Morning Ritual | ritual | self | low |
| Sun | 09:30 | 12:00 | Rest / Unstructured | recovery | self | low |
| Sun | 13:00 | 17:00 | Family & Social Time | social | family | low |
| Sun | 19:00 | 19:30 | Set Tomorrow's Top 3 & Light Weekly Prep | ritual | self | low |
| Sun | 20:00 | 20:15 | Light Evening Reflection | ritual | self | low |

## Notes on adapting this

- **Find your own peak window first** (`principles/08`) — the deep-work placement above (roughly 07:00–09:00 and, on Tuesday/Thursday, a second window) is a hypothesis based on the common late-morning cortisol peak, not a fixed rule.
- **Hard blocks vs. soft blocks** (`principles/02`) — anything externally fixed (a recurring team meeting, school pickup) should be entered here as-is and treated as immovable; everything else is a soft block and can be swapped week to week without touching the template.
- **Regenerate, don't hand-edit the calendar.** After changing this table, run:

  ```bash
  python calendar/export/ideal_week_to_ics.py calendar/ideal-week.md --start-monday 2026-07-06 -o calendar/export/ideal-week.ics
  ```
