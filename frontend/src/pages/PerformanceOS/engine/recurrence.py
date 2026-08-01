from __future__ import annotations

from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

from dateutil.rrule import rrulestr

from engine.models import EventInstance, RecurrenceRule

UTC = ZoneInfo("UTC")


def expand(rule: RecurrenceRule, window_start: date, window_end: date) -> list[EventInstance]:
    """Expand a recurrence rule into concrete instances within [window_start, window_end].

    Local wall-clock time is authoritative (confirmed decision): the rrule is
    evaluated against naive local datetimes, then localized to `rule.tzid` per
    instance, so a DST transition shifts the UTC instant rather than the
    intended local wall-clock time.
    """
    zone = ZoneInfo(rule.tzid)
    anchor = datetime.combine(window_start, rule.local_start)
    until = datetime.combine(window_end, time(23, 59, 59))

    naive_occurrences = rrulestr(rule.rrule, dtstart=anchor).between(anchor, until, inc=True)

    instances = []
    for naive_dt in naive_occurrences:
        local_start = naive_dt.replace(tzinfo=zone)
        local_end = local_start + timedelta(minutes=rule.duration_minutes)
        instances.append(
            EventInstance(
                local_start=local_start,
                local_end=local_end,
                utc_start=local_start.astimezone(UTC),
                utc_end=local_end.astimezone(UTC),
                tzid=rule.tzid,
            )
        )
    return instances
