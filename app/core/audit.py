"""Audit trail system for tracking all actions."""

from datetime import datetime
from enum import Enum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field


class AuditEventType(str, Enum):
    """Types of auditable events."""

    USER_LOGIN = "user_login"
    USER_LOGOUT = "user_logout"
    ENTITY_CREATED = "entity_created"
    ENTITY_UPDATED = "entity_updated"
    ENTITY_DELETED = "entity_deleted"
    PROCESS_STARTED = "process_started"
    PROCESS_COMPLETED = "process_completed"
    PROCESS_FAILED = "process_failed"
    APPROVAL_GRANTED = "approval_granted"
    APPROVAL_REJECTED = "approval_rejected"
    AGENT_ACTION = "agent_action"
    AGENT_APPROVAL_REQUIRED = "agent_approval_required"
    DATA_ACCESSED = "data_accessed"
    DATA_MODIFIED = "data_modified"
    POLICY_CHANGED = "policy_changed"


class AuditEvent(BaseModel):
    """Represents an auditable event."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    event_type: AuditEventType
    actor_id: str
    actor_role: str
    actor_type: str = "human"  # human, ai_agent, system
    action: str
    resource_type: str | None = None
    resource_id: str | None = None
    ontology_objects: list[str] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)
    ip_address: str | None = None
    user_agent: str | None = None
    approval_status: str | None = None
    approved_by: str | None = None
    approved_at: datetime | None = None
    confidence: float | None = None
    explanation: str | None = None


class AuditLogger:
    """Service for logging audit events."""

    def __init__(self):
        self._events: list[AuditEvent] = []

    def log(
        self,
        event_type: AuditEventType,
        actor_id: str,
        actor_role: str,
        action: str,
        actor_type: str = "human",
        resource_type: str | None = None,
        resource_id: str | None = None,
        ontology_objects: list[str] | None = None,
        metadata: dict[str, Any] | None = None,
        confidence: float | None = None,
        explanation: str | None = None,
    ) -> AuditEvent:
        """Log an audit event."""
        event = AuditEvent(
            event_type=event_type,
            actor_id=actor_id,
            actor_role=actor_role,
            actor_type=actor_type,
            action=action,
            resource_type=resource_type,
            resource_id=resource_id,
            ontology_objects=ontology_objects or [],
            metadata=metadata or {},
            confidence=confidence,
            explanation=explanation,
        )
        self._events.append(event)
        return event

    def log_agent_action(
        self,
        agent_id: str,
        process: str,
        ontology_objects: list[str],
        actions_taken: list[str],
        confidence: float = 0.0,
        human_approval_required: bool = False,
        metadata: dict[str, Any] | None = None,
    ) -> AuditEvent:
        """Log an AI agent action."""
        event_type = (
            AuditEventType.AGENT_APPROVAL_REQUIRED
            if human_approval_required
            else AuditEventType.AGENT_ACTION
        )
        return self.log(
            event_type=event_type,
            actor_id=agent_id,
            actor_role="ai_agent",
            action=f"{process}: {'; '.join(actions_taken)}",
            actor_type="ai_agent",
            resource_type="agent_process",
            ontology_objects=ontology_objects,
            metadata={
                "process": process,
                "actions_taken": actions_taken,
                "human_approval_required": human_approval_required,
                **(metadata or {}),
            },
            confidence=confidence,
        )

    def get_events(
        self,
        actor_id: str | None = None,
        event_type: AuditEventType | None = None,
        resource_type: str | None = None,
        resource_id: str | None = None,
        start_time: datetime | None = None,
        end_time: datetime | None = None,
    ) -> list[AuditEvent]:
        """Query audit events with filters."""
        results = self._events

        if actor_id:
            results = [e for e in results if e.actor_id == actor_id]
        if event_type:
            results = [e for e in results if e.event_type == event_type]
        if resource_type:
            results = [e for e in results if e.resource_type == resource_type]
        if resource_id:
            results = [e for e in results if e.resource_id == resource_id]
        if start_time:
            results = [e for e in results if e.timestamp >= start_time]
        if end_time:
            results = [e for e in results if e.timestamp <= end_time]

        return results


audit_logger = AuditLogger()
