from datetime import date, time

from engine.store import materialize

EVENTS_DIR = "calendar/events"


def test_materialize_real_events_for_one_week():
    instances = materialize(EVENTS_DIR, window_start=date(2026, 7, 6), window_end=date(2026, 7, 12))

    by_uid = {}
    for inst in instances:
        by_uid.setdefault(inst.uid, []).append(inst)

    # Mon-Fri
    assert len(by_uid["morning-ritual"]) == 5
    # Mon-Thu
    assert len(by_uid["shutdown-ritual-weekday"]) == 4
    # Fri only
    assert len(by_uid["shutdown-ritual-friday"]) == 1
    assert len(by_uid["weekly-review"]) == 1
    assert len(by_uid["light-morning-ritual-saturday"]) == 1
    assert len(by_uid["light-morning-ritual-sunday"]) == 1
    # Sat + Sun
    assert len(by_uid["light-evening-reflection-weekend"]) == 2
    assert len(by_uid["sunday-weekly-prep"]) == 1

    morning = by_uid["morning-ritual"][0]
    assert morning.local_start.time() == time(6, 0)
    assert morning.title == "Morning Ritual"
    assert morning.process_class == "ritual"
    assert str(morning.tzid) == "Europe/Amsterdam"


def test_materialize_orders_instances_chronologically():
    instances = materialize(EVENTS_DIR, window_start=date(2026, 7, 6), window_end=date(2026, 7, 12))
    utc_starts = [inst.utc_start for inst in instances]
    assert utc_starts == sorted(utc_starts)
