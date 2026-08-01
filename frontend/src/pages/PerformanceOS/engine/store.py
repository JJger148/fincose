from __future__ import annotations

from dataclasses import replace
from datetime import date, datetime, time
from pathlib import Path
from zoneinfo import ZoneInfo

from engine.frontmatter import parse_frontmatter
from engine.models import EventInstance, RecurrenceRule
from engine.recurrence import expand


def _local_start_time(frontmatter: dict) -> time:
    """Derive the recurring rule's local wall-clock start time from dtstart + tzid.

    PyYAML resolves ISO-8601-looking scalars to `datetime` automatically, so
    `dtstart` may already be a tz-aware datetime rather than a string.
    """
    dtstart = frontmatter["dtstart"]
    dtstart_utc = dtstart if isinstance(dtstart, datetime) else datetime.fromisoformat(dtstart.replace("Z", "+00:00"))
    zone = ZoneInfo(frontmatter["tzid"])
    return dtstart_utc.astimezone(zone).time()


def materialize(events_dir: str | Path, window_start: date, window_end: date) -> list[EventInstance]:
    """Read every calendar/events/<uid>.md file and expand it into concrete instances
    within [window_start, window_end], tagged with the event's identity fields.
    """
    instances: list[EventInstance] = []
    for path in sorted(Path(events_dir).glob("*.md")):
        frontmatter, _ = parse_frontmatter(path)
        rule = RecurrenceRule(
            rrule=frontmatter["rrule"],
            local_start=_local_start_time(frontmatter),
            duration_minutes=frontmatter["duration_minutes"],
            tzid=frontmatter["tzid"],
        )
        for instance in expand(rule, window_start, window_end):
            instances.append(
                replace(
                    instance,
                    uid=frontmatter["uid"],
                    title=frontmatter["title"],
                    process_class=frontmatter.get("process_class", ""),
                )
            )
    return sorted(instances, key=lambda inst: inst.utc_start)
