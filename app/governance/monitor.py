"""Agent Monitoring and Observability.

This module provides observability for AI agents including:
- Activity tracking
- Performance metrics
- Governance compliance
- Audit logging
"""

from datetime import datetime, timedelta
from enum import Enum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field


class ActivityType(str, Enum):
    """Types of agent activities."""

    TASK_STARTED = "task_started"
    TASK_COMPLETED = "task_completed"
    TASK_FAILED = "task_failed"
    APPROVAL_REQUESTED = "approval_requested"
    APPROVAL_GRANTED = "approval_granted"
    APPROVAL_DENIED = "approval_denied"
    DATA_ACCESSED = "data_accessed"
    DECISION_MADE = "decision_made"
    ERROR_ENCOUNTERED = "error_encountered"


class AgentActivity(BaseModel):
    """Record of an agent activity for monitoring."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    agent_id: str
    agent_type: str
    activity_type: ActivityType
    timestamp: datetime = Field(default_factory=datetime.utcnow)

    # Task context
    task_id: str | None = None
    task_name: str | None = None

    # What the agent did
    actions: list[str] = Field(default_factory=list)
    decision: str | None = None

    # Data accessed
    ontology_objects: list[str] = Field(default_factory=list)
    data_sources: list[str] = Field(default_factory=list)

    # Confidence and risk
    confidence: float = 0.0
    risk_score: float = 0.0

    # Approval requirements
    human_approval_required: bool = False
    approval_status: str | None = None
    approved_by: str | None = None

    # Metadata
    metadata: dict[str, Any] = Field(default_factory=dict)
    execution_time_ms: int | None = None

    # Trace
    trace_id: str | None = None
    parent_span_id: str | None = None


class AgentMetrics(BaseModel):
    """Metrics for an agent."""

    agent_id: str
    period_start: datetime
    period_end: datetime

    # Volume metrics
    total_executions: int = 0
    successful_executions: int = 0
    failed_executions: int = 0

    # Timing metrics
    avg_execution_time_ms: float = 0.0
    min_execution_time_ms: float = 0.0
    max_execution_time_ms: float = 0.0

    # Quality metrics
    avg_confidence: float = 0.0
    avg_risk_score: float = 0.0

    # Approval metrics
    total_approval_requests: int = 0
    approvals_granted: int = 0
    approvals_denied: int = 0

    # Activity breakdown
    activities_by_type: dict[str, int] = Field(default_factory=dict)


class AgentMonitor:
    """Service for monitoring and observing agent activities.

    This is the Monid-style observability layer for AI agents.
    Every agent action creates a trace with:
    - Agent ID
    - Process
    - Ontology objects used
    - Actions taken
    - Confidence
    - Human approval required
    """

    def __init__(self):
        self._activities: list[AgentActivity] = []
        self._agent_metrics: dict[str, AgentMetrics] = {}

    def record_activity(
        self,
        agent_id: str,
        agent_type: str,
        activity_type: ActivityType,
        actions: list[str] | None = None,
        task_id: str | None = None,
        task_name: str | None = None,
        ontology_objects: list[str] | None = None,
        confidence: float = 0.0,
        human_approval_required: bool = False,
        metadata: dict[str, Any] | None = None,
        execution_time_ms: int | None = None,
    ) -> AgentActivity:
        """Record an agent activity."""
        activity = AgentActivity(
            agent_id=agent_id,
            agent_type=agent_type,
            activity_type=activity_type,
            task_id=task_id,
            task_name=task_name,
            actions=actions or [],
            ontology_objects=ontology_objects or [],
            confidence=confidence,
            human_approval_required=human_approval_required,
            metadata=metadata or {},
            execution_time_ms=execution_time_ms,
        )

        self._activities.append(activity)

        # Keep last 10000 activities
        if len(self._activities) > 10000:
            self._activities = self._activities[-10000:]

        return activity

    def record_task_started(
        self,
        agent_id: str,
        agent_type: str,
        task_id: str,
        task_name: str,
    ) -> AgentActivity:
        """Record a task start."""
        return self.record_activity(
            agent_id=agent_id,
            agent_type=agent_type,
            activity_type=ActivityType.TASK_STARTED,
            task_id=task_id,
            task_name=task_name,
        )

    def record_task_completed(
        self,
        agent_id: str,
        agent_type: str,
        task_id: str,
        task_name: str,
        actions: list[str],
        ontology_objects: list[str],
        confidence: float,
        human_approval_required: bool = False,
        execution_time_ms: int | None = None,
    ) -> AgentActivity:
        """Record a task completion."""
        return self.record_activity(
            agent_id=agent_id,
            agent_type=agent_type,
            activity_type=ActivityType.TASK_COMPLETED,
            task_id=task_id,
            task_name=task_name,
            actions=actions,
            ontology_objects=ontology_objects,
            confidence=confidence,
            human_approval_required=human_approval_required,
            execution_time_ms=execution_time_ms,
        )

    def record_approval_request(
        self,
        agent_id: str,
        agent_type: str,
        task_id: str,
        task_name: str,
        actions: list[str],
        ontology_objects: list[str],
        confidence: float,
    ) -> AgentActivity:
        """Record an approval request."""
        return self.record_activity(
            agent_id=agent_id,
            agent_type=agent_type,
            activity_type=ActivityType.APPROVAL_REQUESTED,
            task_id=task_id,
            task_name=task_name,
            actions=actions,
            ontology_objects=ontology_objects,
            confidence=confidence,
            human_approval_required=True,
        )

    def record_data_access(
        self,
        agent_id: str,
        agent_type: str,
        ontology_objects: list[str],
        data_sources: list[str],
    ) -> AgentActivity:
        """Record data access by agent."""
        return self.record_activity(
            agent_id=agent_id,
            agent_type=agent_type,
            activity_type=ActivityType.DATA_ACCESSED,
            ontology_objects=ontology_objects,
            data_sources=data_sources,
        )

    def get_agent_activities(
        self,
        agent_id: str | None = None,
        activity_type: ActivityType | None = None,
        start_time: datetime | None = None,
        end_time: datetime | None = None,
        limit: int = 100,
    ) -> list[AgentActivity]:
        """Query agent activities."""
        results = self._activities

        if agent_id:
            results = [a for a in results if a.agent_id == agent_id]
        if activity_type:
            results = [a for a in results if a.activity_type == activity_type]
        if start_time:
            results = [a for a in results if a.timestamp >= start_time]
        if end_time:
            results = [a for a in results if a.timestamp <= end_time]

        return results[-limit:]

    def get_agent_metrics(
        self,
        agent_id: str,
        period_start: datetime | None = None,
        period_end: datetime | None = None,
    ) -> AgentMetrics:
        """Calculate metrics for an agent over a period."""
        activities = self.get_agent_activities(
            agent_id=agent_id,
            start_time=period_start,
            end_time=period_end,
            limit=10000,
        )

        if not activities:
            return AgentMetrics(
                agent_id=agent_id,
                period_start=period_start or datetime.utcnow() - timedelta(days=1),
                period_end=period_end or datetime.utcnow(),
            )

        completed = [a for a in activities if a.activity_type == ActivityType.TASK_COMPLETED]
        failed = [a for a in activities if a.activity_type == ActivityType.TASK_FAILED]
        approval_requests = [a for a in activities if a.activity_type == ActivityType.APPROVAL_REQUESTED]
        approvals_granted = [a for a in activities if a.activity_type == ActivityType.APPROVAL_GRANTED]

        execution_times = [a.execution_time_ms for a in completed if a.execution_time_ms]
        confidences = [a.confidence for a in completed if a.confidence > 0]

        activities_by_type: dict[str, int] = {}
        for activity in activities:
            key = activity.activity_type.value
            activities_by_type[key] = activities_by_type.get(key, 0) + 1

        return AgentMetrics(
            agent_id=agent_id,
            period_start=period_start or activities[-1].timestamp,
            period_end=period_end or activities[0].timestamp,
            total_executions=len(completed) + len(failed),
            successful_executions=len(completed),
            failed_executions=len(failed),
            avg_execution_time_ms=sum(execution_times) / len(execution_times) if execution_times else 0,
            min_execution_time_ms=min(execution_times) if execution_times else 0,
            max_execution_time_ms=max(execution_times) if execution_times else 0,
            avg_confidence=sum(confidences) / len(confidences) if confidences else 0,
            total_approval_requests=len(approval_requests),
            approvals_granted=len(approvals_granted),
            activities_by_type=activities_by_type,
        )

    def get_pending_approvals(
        self,
        limit: int = 50,
    ) -> list[AgentActivity]:
        """Get all pending approval requests."""
        pending = [
            a for a in self._activities
            if a.activity_type == ActivityType.APPROVAL_REQUESTED
            and a.approval_status is None
        ]
        return pending[-limit:]

    def approve_activity(
        self,
        activity_id: str,
        approved_by: str,
    ) -> AgentActivity | None:
        """Approve a pending activity."""
        for activity in self._activities:
            if activity.id == activity_id and activity.approval_status is None:
                activity.approval_status = "approved"
                activity.approved_by = approved_by
                return activity
        return None

    def deny_activity(
        self,
        activity_id: str,
        denied_by: str,
        reason: str | None = None,
    ) -> AgentActivity | None:
        """Deny a pending activity."""
        for activity in self._activities:
            if activity.id == activity_id and activity.approval_status is None:
                activity.approval_status = "denied"
                activity.approved_by = denied_by
                activity.metadata["denial_reason"] = reason
                return activity
        return None


# Global monitor instance
agent_monitor = AgentMonitor()
