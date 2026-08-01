from datetime import date, time

from engine.models import RecurrenceRule
from engine.recurrence import expand


def test_ritual_recurrence_preserves_local_wall_clock_across_dst_transition():
    """
    Local wall-clock time is authoritative for a recurring event; the UTC
    instant is derived at expansion time (confirmed decision: DST anchoring
    is local-time-first, with UTC conversion only for collaboration/shared
    events). A 06:00 ritual must stay 06:00 local through a DST transition,
    not silently drift to 05:00 or 07:00.
    """
    rule = RecurrenceRule(
        rrule="FREQ=WEEKLY;BYDAY=MO,WE,FR",
        local_start=time(6, 0),
        duration_minutes=30,
        tzid="America/New_York",
    )

    instances = expand(rule, window_start=date(2026, 3, 2), window_end=date(2026, 3, 13))

    assert len(instances) > 0
    for inst in instances:
        assert inst.local_start.time() == time(6, 0)
        assert str(inst.tzid) == "America/New_York"

    # 2026-03-08 is the US spring-forward DST transition: the local zone's
    # UTC offset changes (EST -05:00 -> EDT -04:00) even though local wall
    # clock time stays 06:00, so the UTC instant must shift by one hour.
    before = next(i for i in instances if i.local_start.date() < date(2026, 3, 8))
    after = next(i for i in instances if i.local_start.date() > date(2026, 3, 8))
    assert before.local_start.utcoffset() != after.local_start.utcoffset()
    assert before.utc_start.hour != after.utc_start.hour
