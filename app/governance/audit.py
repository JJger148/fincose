"""Agent Governance Audit - Full Traceability for AI Actions."""

from datetime import datetime
from enum import Enum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field


class GovernanceEventType(str, Enum):
    """Types of governance events."""

    AGENT_SPAWNED = "agent_spawned"
    AGENT_TASK_STARTED = "agent_task_started"
    AGENT_TASK_COMPLETED = "agent_task_completed"
    AGENT_TASK_FAILED = "agent_task_failed"
    AGENT_APPROVAL_REQUESTED = "agent_approval_requested"
    AGENT_APPROVAL_GRANTED = "agent_approval_granted"
    AGENT_APPROVAL_DENIED = "agent_approval_denied"
    AGENT_DATA_ACCESS = "agent_data_access"
    AGENT_DECISION = "agent_decision"
    PERMISSION_CHECK = "permission_check"
    POLICY_VIOLATION = "policy_violation"
    GUARDRAIL_TRIGGERED = "guardrail_triggered"


class GovernanceEvent(BaseModel):
    """A governance event for audit trail."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    event_type: GovernanceEventType

    # Actor
    agent_id: str | None = None
    agent_type: str | None = None
    user_id: str | None = None

    # Context
    task_id: str | None = None
    workflow_id: str | None = None

    # Details
    ontology_objects: list[str] = Field(default_factory=list)
    actions_attempted: list[str] = Field(default_factory=list)
    actions_taken: list[str] = Field(default_factory=list)
    actions_denied: list[str] = Field(default_factory=list)

    # Decision
    decision: str | None = None
    confidence: float | None = None
    reasoning: str | None = None

    # Approval
    human_approval_required: bool = False
    approval_status: str | None = None
    approved_by: str | None = None
    approved_at: datetime | None = None
    approval_comments: str | None = None

    # Risk and compliance
    risk_level: str = "low"  # low, medium, high, critical
    compliance_flags: list[str] = Field(default_factory=list)

    # Result
    success: bool = True
    error: str | None = None

    # Trace
    trace_id: str | None = None
    span_id: str | None = None

    # Metadata
    metadata: dict[str, Any] = Field(default_factory=dict)


class AgentPolicy(BaseModel):
    """Policy governing agent behavior."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    name: str
    description: str | None = None

    # Scope
    agent_types: list[str] = Field(default_factory=list)  # Empty = all agents
    capabilities: list[str] = Field(default_factory=list)

    # Permissions
    allowed_ontology_objects: list[str] = Field(default_factory=list)
    denied_ontology_objects: list[str] = Field(default_factory=list)
    allowed_actions: list[str] = Field(default_factory=list)
    denied_actions: list[str] = Field(default_factory=list)

    # Approval requirements
    require_approval_above_amount: float | None = None
    require_approval_for_types: list[str] = Field(default_factory=list)
    approval_role: str | None = None

    # Risk thresholds
    max_risk_score: float = 0.8
    max_confidence_threshold: float = 0.5  # Lower = need more human oversight

    # Guardrails
    guardrails: list[str] = Field(default_factory=list)

    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class AgentGovernanceAudit:
    """Comprehensive governance audit for AI agents.

    Every agent action must produce:
    - Who (agent_id, user_id)
    - What (actions_taken)
    - When (timestamp)
    - Why (reasoning, decision)
    - Using which data (ontology_objects, data_sources)
    - Using which ontology concepts
    - Approved by whom (approval records)
    """

    def __init__(self):
        self._events: list[GovernanceEvent] = []
        self._policies: dict[str, AgentPolicy] = {}
        self._initialize_default_policies()

    def _initialize_default_policies(self) -> None:
        """Initialize default governance policies."""
        # Finance Agent Policy
        finance_policy = AgentPolicy(
            name="Finance Agent Policy",
            description="Standard policy for finance AI agents",
            agent_types=["ReconciliationAgent", "VarianceAnalysisAgent", "AuditEvidenceAgent"],
            allowed_ontology_objects=[
                "Account",
                "Account Reconciliation Process",
                "Variance Analysis Process",
                "Journal Entry",
                "Reconciliation Report",
            ],
            denied_ontology_objects=[
                "Accounting Policy",
                "User",
                "System Configuration",
            ],
            allowed_actions=[
                "read",
                "analyze",
                "prepare_reconciliation",
                "generate_report",
                "collect_evidence",
            ],
            denied_actions=[
                "write",
                "post",
                "approve",
                "delete",
                "modify_policy",
            ],
            require_approval_for_types=["journal_entry", "adjustment", "write_off"],
            approval_role="Controller",
            max_risk_score=0.7,
            max_confidence_threshold=0.6,
            guardrails=[
                "segregation_of_duties",
                "materiality_threshold",
                "dual_approval",
            ],
        )
        self._policies[finance_policy.id] = finance_policy

        # Close Manager Policy
        close_manager_policy = AgentPolicy(
            name="Close Manager Policy",
            description="Policy for close manager agent",
            agent_types=["CloseManagerAgent"],
            allowed_ontology_objects=[
                "Month End Close Process",
                "Fiscal Period",
                "Close Window",
                "Task Deadline",
                "Approval Record",
            ],
            allowed_actions=[
                "read",
                "monitor",
                "report",
                "identify_risks",
                "suggest_actions",
            ],
            denied_actions=[
                "write",
                "approve",
                "post",
                "modify",
            ],
            max_risk_score=0.5,
            guardrails=["no_write_access", "read_only_reporting"],
        )
        self._policies[close_manager_policy.id] = close_manager_policy

    def record_event(
        self,
        event_type: GovernanceEventType,
        agent_id: str | None = None,
        agent_type: str | None = None,
        user_id: str | None = None,
        task_id: str | None = None,
        workflow_id: str | None = None,
        ontology_objects: list[str] | None = None,
        actions_taken: list[str] | None = None,
        confidence: float | None = None,
        human_approval_required: bool = False,
        reasoning: str | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> GovernanceEvent:
        """Record a governance event."""
        event = GovernanceEvent(
            event_type=event_type,
            agent_id=agent_id,
            agent_type=agent_type,
            user_id=user_id,
            task_id=task_id,
            workflow_id=workflow_id,
            ontology_objects=ontology_objects or [],
            actions_taken=actions_taken or [],
            confidence=confidence,
            human_approval_required=human_approval_required,
            reasoning=reasoning,
            metadata=metadata or {},
        )

        self._events.append(event)

        # Keep last 50000 events
        if len(self._events) > 50000:
            self._events = self._events[-50000:]

        return event

    def check_policy_compliance(
        self,
        agent_type: str,
        actions: list[str],
        ontology_objects: list[str],
    ) -> tuple[bool, list[str]]:
        """Check if agent actions comply with policies."""
        violations = []

        for policy in self._policies.values():
            if not policy.is_active:
                continue

            if policy.agent_types and agent_type not in policy.agent_types:
                continue

            # Check denied actions
            for action in actions:
                if action in policy.denied_actions:
                    violations.append(f"Action '{action}' denied by policy '{policy.name}'")

            # Check denied ontology objects
            for obj in ontology_objects:
                if obj in policy.denied_ontology_objects:
                    violations.append(f"Access to '{obj}' denied by policy '{policy.name}'")

        is_compliant = len(violations) == 0
        return is_compliant, violations

    def requires_approval(
        self,
        agent_type: str,
        action_type: str,
        amount: float | None = None,
    ) -> bool:
        """Check if an action requires human approval."""
        for policy in self._policies.values():
            if not policy.is_active:
                continue

            if policy.agent_types and agent_type not in policy.agent_types:
                continue

            if action_type in policy.require_approval_for_types:
                return True

            if amount and policy.require_approval_above_amount:
                if abs(amount) >= policy.require_approval_above_amount:
                    return True

        return False

    def get_governance_report(
        self,
        agent_id: str | None = None,
        start_time: datetime | None = None,
        end_time: datetime | None = None,
    ) -> dict[str, Any]:
        """Generate a governance report."""
        events = self._events

        if agent_id:
            events = [e for e in events if e.agent_id == agent_id]
        if start_time:
            events = [e for e in events if e.timestamp >= start_time]
        if end_time:
            events = [e for e in events if e.timestamp <= end_time]

        # Aggregate statistics
        total_events = len(events)
        approval_requests = sum(1 for e in events if e.event_type == GovernanceEventType.AGENT_APPROVAL_REQUESTED)
        approvals_granted = sum(1 for e in events if e.event_type == GovernanceEventType.AGENT_APPROVAL_GRANTED)
        approvals_denied = sum(1 for e in events if e.event_type == GovernanceEventType.AGENT_APPROVAL_DENIED)
        policy_violations = sum(1 for e in events if e.event_type == GovernanceEventType.POLICY_VIOLATION)

        events_by_type: dict[str, int] = {}
        for event in events:
            key = event.event_type.value
            events_by_type[key] = events_by_type.get(key, 0) + 1

        return {
            "report_period": {
                "start": start_time.isoformat() if start_time else None,
                "end": end_time.isoformat() if end_time else None,
            },
            "summary": {
                "total_events": total_events,
                "approval_requests": approval_requests,
                "approvals_granted": approvals_granted,
                "approvals_denied": approvals_denied,
                "approval_rate": approvals_granted / approval_requests if approval_requests > 0 else 0,
                "policy_violations": policy_violations,
            },
            "events_by_type": events_by_type,
            "recent_events": [e.model_dump() for e in events[-20:]],
        }

    def explain_agent_action(
        self,
        task_id: str,
    ) -> dict[str, Any]:
        """Generate explanation for an agent action."""
        events = [e for e in self._events if e.task_id == task_id]

        if not events:
            return {"error": "No events found for task"}

        timeline = []
        for event in events:
            timeline.append({
                "timestamp": event.timestamp.isoformat(),
                "event": event.event_type.value,
                "actions": event.actions_taken,
                "confidence": event.confidence,
                "approval_status": event.approval_status,
            })

        first_event = events[0]
        last_event = events[-1]

        return {
            "task_id": task_id,
            "agent_id": first_event.agent_id,
            "agent_type": first_event.agent_type,
            "start_time": first_event.timestamp.isoformat(),
            "end_time": last_event.timestamp.isoformat(),
            "duration_seconds": (last_event.timestamp - first_event.timestamp).total_seconds(),
            "timeline": timeline,
            "total_actions": len(first_event.actions_taken),
            "ontology_objects_used": first_event.ontology_objects,
            "final_state": last_event.event_type.value,
            "human_approval_required": any(e.human_approval_required for e in events),
            "was_approved": last_event.approval_status == "approved" if last_event.approval_status else None,
        }


# Global governance audit instance
governance_audit = AgentGovernanceAudit()
