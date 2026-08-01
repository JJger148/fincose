from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, time
from enum import Enum


class LifecycleState(Enum):
    SCHEDULED = "scheduled"
    READY = "ready"
    ACTIVE = "active"
    PAUSED = "paused"
    COMPLETED = "completed"
    ARCHIVED = "archived"


@dataclass(frozen=True)
class RecurrenceRule:
    rrule: str
    local_start: time
    duration_minutes: int
    tzid: str


@dataclass(frozen=True)
class EventInstance:
    local_start: datetime
    local_end: datetime
    utc_start: datetime
    utc_end: datetime
    tzid: str
    lifecycle_state: LifecycleState = LifecycleState.SCHEDULED
    uid: str = ""
    title: str = ""
    process_class: str = ""
