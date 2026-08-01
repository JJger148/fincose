# Performance OS

A BFO-grounded, git-versioned, Obsidian-and-calendar-compatible system for turning researched high-performer principles (time boxing, time blocking, deep work, rituals, energy management) into an actual weekly schedule — one source of truth, two front ends: your Obsidian vault and your calendar app.

## Why this exists

Most productivity systems fall apart because "task," "event," "habit," and "goal" mean something slightly different in each tool you use, so your to-do list, calendar, and journal quietly drift out of sync. This vault fixes the category confusion at the root by grounding every note and every calendar entry in [**BFO 2020**](https://github.com/BFO-ontology/BFO-2020) (Basic Formal Ontology, ISO/IEC 21838‑2) — the same top-level ontology used across biomedical and industrial ontology engineering, applied here with the "seven-bucket" modeling discipline demonstrated by the [ARCO](https://github.com/Amosk21/ARCO) project. Read `ontology/BFO-MAPPING.md` first — it's the key that makes the rest of the repo make sense.

You don't need to know any ontology to use this day to day. You need the ontology exactly once, to trust that "a calendar event" always means the same thing everywhere it appears.

## Structure

```
performance-os/
├── ontology/
│   ├── BFO-MAPPING.md            ← start here: the conceptual foundation
│   └── frontmatter-schema.md     ← the YAML fields every file shares
├── principles/                   ← 9 researched, BFO-classified principles
│   ├── 00-index.md
│   ├── 01-parkinsons-law-and-timeboxing.md
│   ├── 02-time-blocking-and-calendar-theming.md
│   ├── 03-deep-work-philosophies.md
│   ├── 04-shallow-work-batching-buffers.md
│   ├── 05-rituals-morning-shutdown.md
│   ├── 06-weekly-quarterly-review.md
│   ├── 07-habit-stacking-implementation-intentions.md
│   ├── 08-energy-management-circadian.md
│   └── 09-role-balance-lead-measures.md
├── templates/                    ← Obsidian note templates
│   ├── daily-note-template.md
│   ├── weekly-template.md
│   └── quarterly-review-template.md
└── calendar/
    ├── ideal-week.md             ← the single source of truth for your recurring week
    ├── event-types.md            ← process_class taxonomy + color legend
    └── export/
        ├── ideal_week_to_ics.py  ← markdown → .ics converter (stdlib only)
        └── ideal-week.ics        ← example output, ready to import
```

## Quick start

### 1. In Obsidian

1. Open (or create) a vault at this folder — Obsidian reads any folder of markdown files directly, `.md` files and YAML frontmatter included.
2. Install the **Dataview** community plugin if you want the query examples in each principle note and template to render as live tables (optional — everything is still fully readable as plain markdown without it).
3. Point Obsidian's core **Daily notes** / **Templates** plugin (or the community **Templater** plugin, for the `{{date}}` placeholders) at `templates/daily-note-template.md`.
4. Start every day from that template; start every week from `templates/weekly-template.md`; run `templates/quarterly-review-template.md` four times a year.

### 2. In your calendar app

1. Edit `calendar/ideal-week.md` to reflect your own peak-energy window (`principles/08`), your own roles (`principles/09`), and your actual fixed commitments.
2. Regenerate the `.ics` file:
   ```bash
   python calendar/export/ideal_week_to_ics.py calendar/ideal-week.md --start-monday <a-monday-date> -o calendar/export/ideal-week.ics
   ```
3. Import `calendar/export/ideal-week.ics` into Google Calendar / Apple Calendar / Outlook (or host it somewhere and subscribe to the URL for auto-updates). Every event repeats weekly (`RRULE:FREQ=WEEKLY`) starting from the Monday you gave it.
4. Optionally run the same command with `--split` to get one `.ics` file per `process_class`, if your calendar app only supports coloring by whole calendar rather than by event category — see `calendar/event-types.md` for the suggested color legend.

### 3. Keep it under version control

```bash
git log --oneline          # see how the system was built, commit by commit
git remote add origin <your-own-repo-url>
git push -u origin main
```

From here, every edit — a principle you disagree with, a template you've adapted, a week you've re-themed — is a commit. Suggested habit: commit after every weekly review (`principles/06`) and every quarterly review, so the git history becomes a second, independent log of how your actual schedule evolved against the template.

## Writing convention (for future edits, human or AI-assisted)

Every note in this vault uses a clean, single-purpose header structure (one `##` per logical section, no nested surprises) specifically so that structural markdown tools — like the [markdown-dom](https://github.com/brandoncarl/markdown-dom) (MDOM) model of headers-as-owning-sections — can `find`/`edit` a specific section precisely, whether the tool is a human, a script, or an AI agent. If you ask an AI coding assistant to update "the Sources section of principle 03," it should be able to locate exactly that section and nothing else. Keep new notes to this same convention: YAML frontmatter → `#` title → `##` sections, no skipped levels.

## Optional: search and knowledge-graph queries beyond Obsidian

The frontmatter schema here is a superset of what [`mdaifs`](https://github.com/KardungLa/mdaifs) expects (add `owner: self` and reuse `type`/`status`/`created`/`tags` as-is — see `ontology/frontmatter-schema.md` for the two-field compatibility note), so if you outgrow Obsidian's Dataview and want BM25/semantic search or automatic knowledge-graph queries ("what's affected if I drop the `founder` role this quarter?") over the vault, you can point `mdaifs` at this folder without restructuring anything.

## Research basis

The nine principles in `principles/` are synthesized from current research and practitioner writing on time boxing, time blocking, Cal Newport's deep work and time-block-planning methodology, morning and shutdown rituals, habit stacking, cortisol/energy-curve scheduling, and goal lead-measures — each note cites its specific sources at the bottom. This isn't a single author's system; it's a synthesis, and the `ontology/` layer is what keeps a synthesis from many sources internally consistent.
