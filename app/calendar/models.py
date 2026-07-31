"""Semantic Calendar Models.

Each calendar item references ontology objects and represents a planned
process occurrence with temporal boundaries.
"""

from datetime import datetime
from enum import Enum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field


class CalendarItemType(str, Enum):
    """Types of calendar items."""

    PERIOD_CLOSE = "period_close"
    RECONCILIATION = "reconciliation"
    JOURNAL_ENTRY = "journal_entry"
    VARIANCE_REVIEW = "variance_review"
    REPORTING = "reporting"
    AUDIT_SUPPORT = "audit_support"
    APPROVAL = "approval"
    CUSTOM = "custom"


class CloseStatus(str, Enum):
    """Status of close activities."""

    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    BLOCKED = "blocked"
    OVERDUE = "overdue"
    SKIPPED = "skipped"


class CalendarItem(BaseModel):
    """A semantic calendar item.

    Each item represents a planned process occurrence with:
    - process_type: semantic meaning of the activity
    - performed_by_role: role responsible for execution
    - reviewed_by_role: role responsible for review
    - temporal boundaries: start_time, due_time
    - outputs: required information artifacts
    - controls: required control activities
    - assigned_agent: AI agent assisting or executing
    """

    id: str = Field(default_factory=lambda: str(uuid4()))
    item_type: CalendarItemType
    process_type: str  # e.g., "Bank Reconciliation"
    label: str
    description: str | None = None

    # Period reference
    fiscal_period: str  # e.g., "July 2026"
    fiscal_year: int
    fiscal_month: int

    # Ownership
    performed_by_role: str  # e.g., "Treasury Accountant"
    performed_by_id: str | None = None
    reviewed_by_role: str | None = None  # e.g., "Controller"
    reviewed_by_id: str | None = None

    # Temporal boundaries
    start_time: datetime
    due_time: datetime
    completed_time: datetime | None = None
    estimated_hours: float | None = None

    # Status
    status: CloseStatus = CloseStatus.NOT_STARTED
    completion_percentage: float = 0.0

    # Ontology references
    ontology_objects: list[str] = Field(default_factory=list)  # e.g., ["Bank Account", "GL Account"]
    process_id: str | None = None  # Reference to Process entity

    # Required outputs
    required_outputs: list[str] = Field(default_factory=list)  # e.g., ["Bank Reconciliation Report"]

    # Required controls
    required_controls: list[str] = Field(default_factory=list)  # e.g., ["Independent Review"]

    # AI Agent assignment
    assigned_agent: str | None = None  # e.g., "Bank_Reconciliation_Agent"

    # Dependencies
    depends_on: list[str] = Field(default_factory=list)  # IDs of dependent calendar items

    # Risk indicators
    is_at_risk: bool = False
    risk_reason: str | None = None
    escalation_level: int = 0

    # Metadata
    priority: int = 1  # 1-5, 1 is highest
    tags: list[str] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)

    # Timestamps
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    def is_overdue(self) -> bool:
        """Check if the item is overdue."""
        if self.status == CloseStatus.COMPLETED:
            return False
        return datetime.utcnow() > self.due_time

    def is_blocked(self) -> bool:
        """Check if the item is blocked by dependencies."""
        return self.status == CloseStatus.BLOCKED

    def days_remaining(self) -> int:
        """Calculate days remaining until due."""
        delta = self.due_time - datetime.utcnow()
        return delta.days

    def hours_remaining(self) -> float:
        """Calculate hours remaining until due."""
        delta = self.due_time - datetime.utcnow()
        return delta.total_seconds() / 3600


class CalendarDependency(BaseModel):
    """Dependency between calendar items."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    source_item_id: str
    target_item_id: str
    dependency_type: str = "finish_to_start"  # finish_to_start, start_to_start, finish_to_finish
    lag_days: int = 0  # Additional days after dependency completes
    is_mandatory: bool = True
    description: str | None = None
    created_at: datetime = Field(default_factory=datetime.utcnow)


class CloseProgress(BaseModel):
    """Aggregated close progress for a fiscal period."""

    fiscal_period: str
    fiscal_year: int
    fiscal_month: int

    total_items: int = 0
    completed_items: int = 0
    in_progress_items: int = 0
    blocked_items: int = 0
    overdue_items: int = 0

    completion_percentage: float = 0.0

    # Timeline
    planned_end: datetime | None = None
    estimated_end: datetime | None = None
    on_track: bool = True

    # Risk summary
    at_risk_items: list[dict] = Field(default_factory=list)
    critical_path_items: list[str] = Field(default_factory=list)

    # Status by category
    items_by_type: dict[str, dict] = Field(default_factory=dict)
    items_by_owner: dict[str, dict] = Field(default_factory=dict)

    # Agent activity
    agent_activity: dict[str, Any] = Field(default_factory=dict)

    # Recommendations
    recommendations: list[str] = Field(default_factory=list)
