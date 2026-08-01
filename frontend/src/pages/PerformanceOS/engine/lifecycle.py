from __future__ import annotations

from engine.models import LifecycleState

S = LifecycleState

ALLOWED_TRANSITIONS: dict[LifecycleState, frozenset[LifecycleState]] = {
    S.SCHEDULED: frozenset({S.READY}),
    S.READY: frozenset({S.ACTIVE}),
    S.ACTIVE: frozenset({S.PAUSED, S.COMPLETED}),
    S.PAUSED: frozenset({S.ACTIVE, S.COMPLETED}),
    S.COMPLETED: frozenset({S.ARCHIVED}),
    S.ARCHIVED: frozenset(),
}


class InvalidTransition(Exception):
    pass


def transition(current: LifecycleState, target: LifecycleState) -> LifecycleState:
    if target not in ALLOWED_TRANSITIONS[current]:
        raise InvalidTransition(f"{current.value} -> {target.value} is not a legal transition")
    return target
