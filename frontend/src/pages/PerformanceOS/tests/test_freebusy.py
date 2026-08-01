from datetime import datetime, timezone

from engine.freebusy import overlaps
from engine.models import EventInstance


def _instance(start_hour: int, end_hour: int) -> EventInstance:
    start = datetime(2026, 7, 6, start_hour, 0, tzinfo=timezone.utc)
    end = datetime(2026, 7, 6, end_hour, 0, tzinfo=timezone.utc)
    return EventInstance(local_start=start, local_end=end, utc_start=start, utc_end=end, tzid="UTC")


def test_overlapping_instances_detected():
    a = _instance(9, 11)
    b = _instance(10, 12)
    assert overlaps(a, b)
    assert overlaps(b, a)


def test_adjacent_instances_do_not_overlap():
    a = _instance(9, 10)
    b = _instance(10, 11)
    assert not overlaps(a, b)


def test_disjoint_instances_do_not_overlap():
    a = _instance(9, 10)
    b = _instance(14, 15)
    assert not overlaps(a, b)
