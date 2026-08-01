import pytest

from engine.lifecycle import InvalidTransition, transition
from engine.models import LifecycleState


@pytest.mark.parametrize(
    "current,target",
    [
        (LifecycleState.SCHEDULED, LifecycleState.READY),
        (LifecycleState.READY, LifecycleState.ACTIVE),
        (LifecycleState.ACTIVE, LifecycleState.PAUSED),
        (LifecycleState.PAUSED, LifecycleState.ACTIVE),
        (LifecycleState.ACTIVE, LifecycleState.COMPLETED),
        (LifecycleState.PAUSED, LifecycleState.COMPLETED),
        (LifecycleState.COMPLETED, LifecycleState.ARCHIVED),
    ],
)
def test_legal_transitions_succeed(current, target):
    assert transition(current, target) == target


@pytest.mark.parametrize(
    "current,target",
    [
        (LifecycleState.SCHEDULED, LifecycleState.ACTIVE),
        (LifecycleState.SCHEDULED, LifecycleState.COMPLETED),
        (LifecycleState.READY, LifecycleState.COMPLETED),
        (LifecycleState.COMPLETED, LifecycleState.ACTIVE),
        (LifecycleState.ARCHIVED, LifecycleState.SCHEDULED),
        (LifecycleState.ARCHIVED, LifecycleState.ACTIVE),
    ],
)
def test_illegal_transitions_raise(current, target):
    with pytest.raises(InvalidTransition):
        transition(current, target)
