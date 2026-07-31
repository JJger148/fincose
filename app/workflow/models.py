"""Workflow Engine Models."""

from datetime import datetime, timedelta
from enum import Enum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field


class TaskStatus(str, Enum):
    """Status of a workflow task."""

    PENDING = "pending"
    READY = "ready"
    IN_PROGRESS = "in_progress"
    WAITING_APPROVAL = "waiting_approval"
    COMPLETED = "completed"
    FAILED = "failed"
    SKIPPED = "skipped"
    CANCELLED = "cancelled"


class TaskPriority(str, Enum):
    """Priority levels for tasks."""

    CRITICAL = "critical"
    HIGH = "high"
    NORMAL = "normal"
    LOW = "low"


class WorkflowTemplate(BaseModel):
    """Template for a workflow process."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    name: str
    description: str | None = None
    version: str = "1.0"
    is_active: bool = True

    # Tasks in the workflow
    tasks: list[dict[str, Any]] = Field(default_factory=list)

    # Dependencies between tasks
    dependencies: list[dict[str, Any]] = Field(default_factory=list)

    # Default settings
    default_assignee: str | None = None
    default_timeout_hours: int = 24
    auto_complete: bool = False

    # Metadata
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    created_by: str | None = None


class WorkflowTask(BaseModel):
    """A task within a workflow instance."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    workflow_instance_id: str
    template_task_id: str
    name: str
    description: str | None = None

    # Assignment
    assignee_role: str | None = None
    assignee_id: str | None = None
    agent_id: str | None = None

    # Status
    status: TaskStatus = TaskStatus.PENDING
    progress: float = 0.0

    # Timing
    planned_start: datetime | None = None
    planned_end: datetime | None = None
    actual_start: datetime | None = None
    actual_end: datetime | None = None
    timeout_hours: int = 24

    # Dependencies
    depends_on: list[str] = Field(default_factory=list)
    blocked_by: list[str] = Field(default_factory=list)

    # Approval
    requires_approval: bool = False
    approval_role: str | None = None
    approved_by: str | None = None
    approved_at: datetime | None = None
    approval_comments: str | None = None

    # Results
    result: dict[str, Any] | None = None
    error: str | None = None

    # Priority
    priority: TaskPriority = TaskPriority.NORMAL

    # Tags
    tags: list[str] = Field(default_factory=list)

    # Timestamps
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    completed_at: datetime | None = None

    def is_overdue(self) -> bool:
        """Check if task is overdue."""
        if self.status in (TaskStatus.COMPLETED, TaskStatus.SKIPPED, TaskStatus.CANCELLED):
            return False
        if self.planned_end is None:
            return False
        return datetime.utcnow() > self.planned_end

    def hours_until_due(self) -> float | None:
        """Calculate hours until due."""
        if self.planned_end is None:
            return None
        delta = self.planned_end - datetime.utcnow()
        return delta.total_seconds() / 3600


class WorkflowInstance(BaseModel):
    """An instance of a workflow template for a specific context."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    template_id: str
    template_name: str
    name: str

    # Context (e.g., fiscal period)
    context: dict[str, Any] = Field(default_factory=dict)

    # Status
    status: TaskStatus = TaskStatus.PENDING
    progress: float = 0.0

    # Tasks
    tasks: list[WorkflowTask] = Field(default_factory=list)

    # Timing
    started_at: datetime | None = None
    completed_at: datetime | None = None
    target_completion: datetime | None = None

    # Escalation
    escalation_count: int = 0
    escalated_at: datetime | None = None

    # Metadata
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    created_by: str | None = None


class EscalationRule(BaseModel):
    """Rule for escalating overdue or blocked tasks."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    name: str
    description: str | None = None

    # Trigger conditions
    trigger_type: str  # overdue, blocked, failed, manual
    threshold_hours: int | None = None
    threshold_percentage: float | None = None

    # Actions
    action_type: str  # notify, escalate, reassign, cancel
    notify_roles: list[str] = Field(default_factory=list)
    notify_users: list[str] = Field(default_factory=list)
    escalation_role: str | None = None

    # Conditions
    task_tags: list[str] = Field(default_factory=list)
    priority_minimum: TaskPriority | None = None

    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)


class WorkflowEvent(BaseModel):
    """Event in a workflow execution."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    workflow_instance_id: str
    task_id: str | None = None
    event_type: str
    actor_id: str
    actor_type: str = "human"
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    data: dict[str, Any] = Field(default_factory=dict)


class WorkflowMetrics(BaseModel):
    """Metrics for workflow performance."""

    workflow_name: str
    period: str

    # Volume
    total_instances: int = 0
    completed_instances: int = 0
    failed_instances: int = 0

    # Timing
    avg_completion_hours: float = 0.0
    min_completion_hours: float = 0.0
    max_completion_hours: float = 0.0

    # Task metrics
    total_tasks: int = 0
    completed_tasks: int = 0
    overdue_tasks: int = 0

    # Agent activity
    agent_task_count: int = 0
    agent_task_completion_rate: float = 0.0
