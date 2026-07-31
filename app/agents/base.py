"""Base Agent Class for Finance Operations."""

from abc import ABC, abstractmethod
from datetime import datetime
from enum import Enum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field


class AgentCapability(str, Enum):
    """Capabilities that agents can have."""

    READ_GL = "read_gl"
    PREPARE_RECONCILIATION = "prepare_reconciliation"
    ANALYZE_VARIANCE = "analyze_variance"
    COLLECT_EVIDENCE = "collect_evidence"
    GENERATE_REPORT = "generate_report"
    MONITOR_CLOSE = "monitor_close"
    COMMUNICATE_STATUS = "communicate_status"
    IDENTIFY_RISKS = "identify_risks"
    SUGGEST_ACTIONS = "suggest_actions"


class AgentStatus(str, Enum):
    """Status of an agent."""

    IDLE = "idle"
    WORKING = "working"
    WAITING_APPROVAL = "waiting_approval"
    COMPLETED = "completed"
    FAILED = "failed"


class AgentResult(BaseModel):
    """Result of an agent execution."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    agent_id: str
    agent_type: str
    task_id: str | None = None
    status: AgentStatus

    # Results
    success: bool
    output: dict[str, Any] = Field(default_factory=dict)
    message: str | None = None

    # Confidence
    confidence: float = 0.0

    # Actions taken
    actions_taken: list[str] = Field(default_factory=list)

    # Ontology objects used
    ontology_objects_used: list[str] = Field(default_factory=list)

    # Human approval
    human_approval_required: bool = False
    approval_status: str | None = None

    # Timing
    started_at: datetime | None = None
    completed_at: datetime | None = None
    execution_time_seconds: float = 0.0

    # Errors
    error: str | None = None

    def __init__(self, **data):
        super().__init__(**data)
        if self.started_at and self.completed_at:
            self.execution_time_seconds = (self.completed_at - self.started_at).total_seconds()


class BaseFinanceAgent(ABC):
    """Base class for all finance AI agents.

    Each agent must have:
    - Defined role
    - Ontology permissions
    - Allowed actions
    - Required approvals
    - Audit logging
    """

    def __init__(
        self,
        agent_id: str,
        name: str,
        description: str,
        capabilities: list[AgentCapability],
    ):
        self.agent_id = agent_id
        self.name = name
        self.description = description
        self.capabilities = capabilities
        self.status = AgentStatus.IDLE
        self._execution_history: list[AgentResult] = []

    @abstractmethod
    async def execute(self, context: dict[str, Any]) -> AgentResult:
        """Execute the agent's primary task."""
        pass

    def get_capabilities(self) -> list[AgentCapability]:
        """Get agent capabilities."""
        return self.capabilities

    def has_capability(self, capability: AgentCapability) -> bool:
        """Check if agent has a specific capability."""
        return capability in self.capabilities

    def get_execution_history(self) -> list[AgentResult]:
        """Get agent execution history."""
        return self._execution_history

    def record_execution(self, result: AgentResult) -> None:
        """Record an execution result."""
        self._execution_history.append(result)
        if len(self._execution_history) > 100:
            self._execution_history = self._execution_history[-100:]

    async def prepare_for_execution(
        self,
        context: dict[str, Any],
    ) -> dict[str, Any]:
        """Prepare context for execution, including validation."""
        validated_context = context.copy()

        # Validate required fields
        required_fields = self.get_required_context_fields()
        for field in required_fields:
            if field not in validated_context:
                validated_context[field] = None

        return validated_context

    @abstractmethod
    def get_required_context_fields(self) -> list[str]:
        """Get list of required context fields for execution."""
        pass

    @abstractmethod
    def get_ontology_permissions(self) -> list[str]:
        """Get list of ontology objects this agent can access."""
        pass

    def log_action(
        self,
        action: str,
        details: dict[str, Any] | None = None,
    ) -> None:
        """Log an agent action for audit purposes."""
        from app.core.audit import audit_logger

        audit_logger.log_agent_action(
            agent_id=self.agent_id,
            process=self.name,
            ontology_objects=self.get_ontology_permissions(),
            actions_taken=[action],
            confidence=0.0,
            metadata=details or {},
        )

    def to_dict(self) -> dict[str, Any]:
        """Convert agent to dictionary."""
        return {
            "agent_id": self.agent_id,
            "name": self.name,
            "description": self.description,
            "capabilities": [c.value for c in self.capabilities],
            "status": self.status.value,
            "ontology_permissions": self.get_ontology_permissions(),
        }
