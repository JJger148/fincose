from pathlib import Path

from engine.frontmatter import parse_frontmatter

FIXTURE = """---
title: Morning Ritual
bfo_type: process
process_class: ritual
uid: morning-ritual
sequence: 0
dtstart: 2026-07-06T04:00:00Z
tzid: Europe/Amsterdam
rrule: FREQ=WEEKLY;BYDAY=MO,TU,WE,TH,FR
duration_minutes: 30
channel: internal
status: active
created: 2026-07-05
tags: [ritual, morning]
---

# Morning Ritual

Hydration, brief movement, top priorities.
"""


def test_parse_frontmatter_returns_fields_and_body(tmp_path: Path):
    event_file = tmp_path / "morning-ritual.md"
    event_file.write_text(FIXTURE)

    frontmatter, body = parse_frontmatter(event_file)

    assert frontmatter["uid"] == "morning-ritual"
    assert frontmatter["process_class"] == "ritual"
    assert frontmatter["rrule"] == "FREQ=WEEKLY;BYDAY=MO,TU,WE,TH,FR"
    assert frontmatter["tzid"] == "Europe/Amsterdam"
    assert frontmatter["duration_minutes"] == 30
    assert "Hydration, brief movement, top priorities." in body
