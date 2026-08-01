#!/usr/bin/env python3
"""
ideal_week_to_ics.py — turn calendar/ideal-week.md into a real .ics calendar file.

This is the bridge between the markdown source of truth (Obsidian-readable) and
"his calendar UI" (any app that can import or subscribe to an .ics file: Google
Calendar, Apple Calendar, Outlook, etc.). It reads the markdown table produced by
`calendar/ideal-week.md`, and re-emits it as recurring weekly VEVENTs.

No third-party dependencies — standard library only, so it runs anywhere Python 3
does, with no install step.

USAGE
-----
    python ideal_week_to_ics.py <path-to-ideal-week.md> --start-monday YYYY-MM-DD [-o OUTPUT.ics] [--split]

    <path-to-ideal-week.md>   Path to the markdown file containing the weekly table.
    --start-monday            Any Monday date (YYYY-MM-DD) the recurrence should
                               anchor to. The RRULE makes the schedule repeat weekly
                               forever after that date, so this just needs to be the
                               Monday of "week one" — usually the coming Monday.
    -o / --output              Output .ics path. Defaults to ideal-week.ics next to
                               the input file.
    --split                    Instead of one combined .ics, write one .ics file per
                               process_class (e.g. ideal-week-deep_work.ics), for
                               calendar UIs that only support per-calendar coloring
                               rather than per-category coloring. See
                               calendar/event-types.md.

EXAMPLE
-------
    python calendar/export/ideal_week_to_ics.py calendar/ideal-week.md \\
        --start-monday 2026-07-06 -o calendar/export/ideal-week.ics

MARKDOWN TABLE FORMAT EXPECTED
-------------------------------
    | Day | Start | End | Title | process_class | role | energy_required |
    |---|---|---|---|---|---|---|
    | Mon | 06:00 | 06:30 | Morning Ritual | ritual | self | medium |
    ...

`Day` must be one of Mon/Tue/Wed/Thu/Fri/Sat/Sun. `Start`/`End` are 24h HH:MM.
Any other columns in the table are ignored, so the schema in
ontology/frontmatter-schema.md can grow without breaking this script.
"""

from __future__ import annotations

import argparse
import re
import sys
import uuid
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

DAY_TO_OFFSET = {"Mon": 0, "Tue": 1, "Wed": 2, "Thu": 3, "Fri": 4, "Sat": 5, "Sun": 6}
DAY_TO_BYDAY = {"Mon": "MO", "Tue": "TU", "Wed": "WE", "Thu": "TH", "Fri": "FR", "Sat": "SA", "Sun": "SU"}


@dataclass
class Block:
    day: str
    start: str  # HH:MM
    end: str  # HH:MM
    title: str
    process_class: str
    role: str
    energy_required: str


def parse_table(md_path: Path) -> list[Block]:
    """Extract the schedule table from the markdown file. Ignores every other
    section (front matter, prose, notes) — it only looks for pipe-delimited rows
    whose first cell is a recognized day abbreviation."""
    blocks: list[Block] = []
    for line in md_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 7:
            continue
        day = cells[0]
        if day not in DAY_TO_OFFSET:
            continue  # header row, separator row, or unrelated table
        blocks.append(
            Block(
                day=day,
                start=cells[1],
                end=cells[2],
                title=cells[3],
                process_class=cells[4],
                role=cells[5],
                energy_required=cells[6],
            )
        )
    if not blocks:
        raise ValueError(
            f"No schedule rows found in {md_path}. Expected a table with columns: "
            "Day | Start | End | Title | process_class | role | energy_required"
        )
    return blocks


def escape_text(value: str) -> str:
    """RFC 5545 §3.3.11 text escaping."""
    return (
        value.replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\n", "\\n")
    )


def fold_line(line: str) -> str:
    """RFC 5545 §3.1 line folding at 75 octets, continuation lines prefixed with a space."""
    if len(line.encode("utf-8")) <= 75:
        return line
    out = []
    current = line
    first = True
    while current:
        limit = 75 if first else 74  # leading space on continuation lines counts
        chunk, current = current[:limit], current[limit:]
        out.append(chunk if first else " " + chunk)
        first = False
    return "\r\n".join(out)


def block_to_vevent(block: Block, start_monday: date) -> str:
    day_date = start_monday + timedelta(days=DAY_TO_OFFSET[block.day])
    dtstart = datetime.combine(day_date, datetime.strptime(block.start, "%H:%M").time())
    dtend = datetime.combine(day_date, datetime.strptime(block.end, "%H:%M").time())
    if dtend <= dtstart:
        raise ValueError(f"End time must be after start time for block: {block}")

    uid_seed = f"{block.day}-{block.start}-{block.title}"
    uid = f"{uuid.uuid5(uuid.NAMESPACE_URL, uid_seed)}@performance-os"

    description = f"role={block.role}; energy_required={block.energy_required}"

    lines = [
        "BEGIN:VEVENT",
        f"UID:{uid}",
        f"DTSTAMP:{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}",
        f"DTSTART:{dtstart.strftime('%Y%m%dT%H%M%S')}",
        f"DTEND:{dtend.strftime('%Y%m%dT%H%M%S')}",
        f"RRULE:FREQ=WEEKLY;BYDAY={DAY_TO_BYDAY[block.day]}",
        f"SUMMARY:{escape_text(block.title)}",
        f"CATEGORIES:{escape_text(block.process_class)}",
        f"DESCRIPTION:{escape_text(description)}",
        "END:VEVENT",
    ]
    return "\r\n".join(fold_line(l) for l in lines)


def build_calendar(blocks: list[Block], start_monday: date, calendar_name: str) -> str:
    header = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//performance-os//ideal-week-export//EN",
        "CALSCALE:GREGORIAN",
        f"X-WR-CALNAME:{escape_text(calendar_name)}",
    ]
    body = [block_to_vevent(b, start_monday) for b in blocks]
    footer = ["END:VCALENDAR"]
    return "\r\n".join(header + body + footer) + "\r\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("markdown_path", type=Path, help="Path to ideal-week.md")
    parser.add_argument(
        "--start-monday",
        required=True,
        help="Any Monday (YYYY-MM-DD) to anchor the weekly recurrence to",
    )
    parser.add_argument("-o", "--output", type=Path, default=None, help="Output .ics path")
    parser.add_argument(
        "--split",
        action="store_true",
        help="Write one .ics per process_class instead of one combined file",
    )
    args = parser.parse_args()

    try:
        start_monday = datetime.strptime(args.start_monday, "%Y-%m-%d").date()
    except ValueError:
        sys.exit("--start-monday must be YYYY-MM-DD")
    if start_monday.weekday() != 0:
        sys.exit(f"--start-monday {start_monday} is not a Monday (weekday={start_monday.strftime('%A')})")

    blocks = parse_table(args.markdown_path)
    output = args.output or args.markdown_path.with_name("ideal-week.ics")

    if args.split:
        classes = sorted({b.process_class for b in blocks})
        for cls in classes:
            subset = [b for b in blocks if b.process_class == cls]
            ics_text = build_calendar(subset, start_monday, calendar_name=f"Ideal Week — {cls}")
            out_path = output.with_name(f"{output.stem}-{cls}{output.suffix}")
            out_path.write_text(ics_text, encoding="utf-8")
            print(f"Wrote {len(subset)} events -> {out_path}")
    else:
        ics_text = build_calendar(blocks, start_monday, calendar_name="Ideal Week")
        output.write_text(ics_text, encoding="utf-8")
        print(f"Wrote {len(blocks)} events -> {output}")


if __name__ == "__main__":
    main()
