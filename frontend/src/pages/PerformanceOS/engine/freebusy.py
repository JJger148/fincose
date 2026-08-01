from __future__ import annotations

from engine.models import EventInstance


def overlaps(a: EventInstance, b: EventInstance) -> bool:
    """True if two event instances share any overlapping time, compared in UTC."""
    return a.utc_start < b.utc_end and b.utc_start < a.utc_end
