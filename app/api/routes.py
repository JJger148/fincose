"""API Routes for FinClose OS."""

from datetime import datetime
from typing import Any

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

from app.agents.close_manager import close_manager_agent
from app.agents.reconciliation import reconciliation_agent
from app.agents.variance_analysis import variance_analysis_agent
from app.agents.audit_evidence import audit_evidence_agent
from app.calendar.service import calendar_service
from app.calendar.models import CalendarItemType, CloseStatus
from app.workflow.templates import initialize_templates
from app.workflow.engine import workflow_engine
from app.governance.monitor import agent_monitor, ActivityType
from app.governance.audit import governance_audit, GovernanceEventType

# Initialize workflow templates
initialize_templates()

router = APIRouter()


# ============ Health & Status ============

class HealthResponse(BaseModel):
    status: str
    version: str
    timestamp: datetime


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    return HealthResponse(
        status="healthy",
        version="0.1.0",
        timestamp=datetime.utcnow(),
    )


# ============ Close Calendar ============

class CloseProgressResponse(BaseModel):
    fiscal_period: str
    fiscal_year: int
    fiscal_month: int
    completion_percentage: float
    total_items: int
    completed_items: int
    in_progress_items: int
    overdue_items: int
    on_track: bool
    at_risk_items: list[dict]
    items_by_type: dict[str, Any]
    items_by_owner: dict[str, Any]


@router.get("/close/progress/{fiscal_year}/{fiscal_month}", response_model=CloseProgressResponse)
async def get_close_progress(fiscal_year: int, fiscal_month: int):
    """Get close progress for a fiscal period."""
    progress = calendar_service.get_close_progress(fiscal_year, fiscal_month)
    return CloseProgressResponse(**progress.model_dump())


class CalendarItemCreate(BaseModel):
    item_type: CalendarItemType
    process_type: str
    label: str
    fiscal_period: str
    fiscal_year: int
    fiscal_month: int
    performed_by_role: str
    start_time: datetime
    due_time: datetime
    reviewed_by_role: str | None = None
    required_outputs: list[str] = Field(default_factory=list)
    required_controls: list[str] = Field(default_factory=list)
    assigned_agent: str | None = None
    priority: int = 1


@router.post("/calendar/items")
async def create_calendar_item(item: CalendarItemCreate):
    """Create a new calendar item."""
    created = calendar_service.create_calendar_item(**item.model_dump())
    return created


@router.get("/calendar/items/{fiscal_year}/{fiscal_month}")
async def get_calendar_items(
    fiscal_year: int,
    fiscal_month: int,
    item_type: CalendarItemType | None = None,
    status: CloseStatus | None = None,
):
    """Get calendar items for a fiscal period."""
    items = calendar_service.get_items_for_period(
        fiscal_year, fiscal_month, item_type, status
    )
    return {"items": [i.model_dump() for i in items]}


@router.patch("/calendar/items/{item_id}/status")
async def update_item_status(
    item_id: str,
    status: CloseStatus,
    completion_percentage: float | None = None,
):
    """Update calendar item status."""
    updated = calendar_service.update_item_status(
        item_id, status, completion_percentage
    )
    if not updated:
        raise HTTPException(status_code=404, detail="Item not found")
    return updated


# ============ AI Agents ============

class AgentExecuteRequest(BaseModel):
    agent_id: str
    context: dict[str, Any]


class AgentResultResponse(BaseModel):
    id: str
    agent_id: str
    agent_type: str
    success: bool
    message: str | None
    confidence: float
    actions_taken: list[str]
    human_approval_required: bool
    output: dict[str, Any]


@router.post("/agents/execute", response_model=AgentResultResponse)
async def execute_agent(request: AgentExecuteRequest):
    """Execute an AI agent task."""
    agent_map = {
        "Close_Manager_Agent": close_manager_agent,
        "Reconciliation_Agent": reconciliation_agent,
        "Variance_Agent": variance_analysis_agent,
        "Audit_Evidence_Agent": audit_evidence_agent,
    }

    agent = agent_map.get(request.agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")

    # Record governance event
    governance_audit.record_event(
        event_type=GovernanceEventType.AGENT_TASK_STARTED,
        agent_id=request.agent_id,
        agent_type=agent.__class__.__name__,
        metadata={"context": request.context},
    )

    # Execute agent
    result = await agent.execute(request.context)

    # Record completion
    agent_monitor.record_task_completed(
        agent_id=request.agent_id,
        agent_type=agent.__class__.__name__,
        task_id=result.id,
        task_name=request.context.get("query", "agent_task"),
        actions=result.actions_taken,
        ontology_objects=result.ontology_objects_used,
        confidence=result.confidence,
        human_approval_required=result.human_approval_required,
        execution_time_ms=int(result.execution_time_seconds * 1000) if result.execution_time_seconds else None,
    )

    governance_audit.record_event(
        event_type=(
            GovernanceEventType.AGENT_TASK_COMPLETED
            if result.success
            else GovernanceEventType.AGENT_TASK_FAILED
        ),
        agent_id=request.agent_id,
        agent_type=agent.__class__.__name__,
        actions_taken=result.actions_taken,
        confidence=result.confidence,
        human_approval_required=result.human_approval_required,
        metadata={"success": result.success, "output": result.output},
    )

    return AgentResultResponse(
        id=result.id,
        agent_id=result.agent_id,
        agent_type=result.agent_type,
        success=result.success,
        message=result.message,
        confidence=result.confidence,
        actions_taken=result.actions_taken,
        human_approval_required=result.human_approval_required,
        output=result.output,
    )


@router.get("/agents")
async def list_agents():
    """List all available agents."""
    agents = [
        close_manager_agent.to_dict(),
        reconciliation_agent.to_dict(),
        variance_analysis_agent.to_dict(),
        audit_evidence_agent.to_dict(),
    ]
    return {"agents": agents}


@router.get("/agents/{agent_id}/activities")
async def get_agent_activities(
    agent_id: str,
    limit: int = Query(default=50, le=500),
):
    """Get agent activity history."""
    activities = agent_monitor.get_agent_activities(agent_id, limit=limit)
    return {"activities": [a.model_dump() for a in activities]}


@router.get("/agents/{agent_id}/metrics")
async def get_agent_metrics(agent_id: str):
    """Get agent performance metrics."""
    metrics = agent_monitor.get_agent_metrics(agent_id)
    return metrics


# ============ Workflows ============

@router.get("/workflows/templates")
async def list_workflow_templates():
    """List available workflow templates."""
    templates = list(workflow_engine._templates.values())
    return {"templates": [{"id": t.id, "name": t.name, "description": t.description} for t in templates]}


class WorkflowStartRequest(BaseModel):
    template_id: str
    name: str
    context: dict[str, Any]
    created_by: str | None = None


@router.post("/workflows/instances")
async def start_workflow(request: WorkflowStartRequest):
    """Start a new workflow instance."""
    instance = workflow_engine.create_instance(
        template_id=request.template_id,
        name=request.name,
        context=request.context,
        created_by=request.created_by,
    )
    if not instance:
        raise HTTPException(status_code=404, detail="Template not found")
    return instance


@router.get("/workflows/instances/{instance_id}")
async def get_workflow_instance(instance_id: str):
    """Get workflow instance details."""
    instance = workflow_engine.get_instance(instance_id)
    if not instance:
        raise HTTPException(status_code=404, detail="Instance not found")
    return instance


@router.get("/workflows/tasks/ready")
async def get_ready_tasks(role: str | None = None):
    """Get ready tasks for assignment."""
    tasks = workflow_engine.get_ready_tasks(role=role)
    return {"tasks": [t.model_dump() for t in tasks]}


# ============ Governance & Audit ============

@router.get("/governance/report")
async def get_governance_report(
    agent_id: str | None = None,
    start_time: datetime | None = None,
    end_time: datetime | None = None,
):
    """Get governance report."""
    report = governance_audit.get_governance_report(
        agent_id=agent_id,
        start_time=start_time,
        end_time=end_time,
    )
    return report


@router.get("/governance/approvals/pending")
async def get_pending_approvals():
    """Get pending approval requests."""
    approvals = agent_monitor.get_pending_approvals()
    return {"approvals": [a.model_dump() for a in approvals]}


@router.post("/governance/approvals/{activity_id}/approve")
async def approve_activity(activity_id: str, approved_by: str):
    """Approve a pending activity."""
    result = agent_monitor.approve_activity(activity_id, approved_by)
    if not result:
        raise HTTPException(status_code=404, detail="Activity not found")

    governance_audit.record_event(
        event_type=GovernanceEventType.AGENT_APPROVAL_GRANTED,
        agent_id=result.agent_id,
        metadata={"approved_by": approved_by, "activity_id": activity_id},
    )

    return {"status": "approved", "activity_id": activity_id}


@router.post("/governance/approvals/{activity_id}/deny")
async def deny_activity(activity_id: str, denied_by: str, reason: str | None = None):
    """Deny a pending activity."""
    result = agent_monitor.deny_activity(activity_id, denied_by, reason)
    if not result:
        raise HTTPException(status_code=404, detail="Activity not found")

    governance_audit.record_event(
        event_type=GovernanceEventType.AGENT_APPROVAL_DENIED,
        agent_id=result.agent_id,
        metadata={"denied_by": denied_by, "activity_id": activity_id, "reason": reason},
    )

    return {"status": "denied", "activity_id": activity_id}


# ============ Dashboard ============

class DashboardResponse(BaseModel):
    close_progress: dict[str, Any]
    pending_approvals: list[dict]
    at_risk_items: list[dict]
    agent_activity: dict[str, Any]
    upcoming_deadlines: list[dict]


@router.get("/dashboard/{fiscal_year}/{fiscal_month}", response_model=DashboardResponse)
async def get_dashboard(fiscal_year: int, fiscal_month: int):
    """Get Controller dashboard data."""
    # Get close progress
    progress = calendar_service.get_close_progress(fiscal_year, fiscal_month)

    # Get pending approvals
    pending = agent_monitor.get_pending_approvals()

    # Get at-risk items
    at_risk = progress.at_risk_items

    # Get agent activity summary
    agent_activity = {}
    for agent_id in ["Close_Manager_Agent", "Reconciliation_Agent", "Variance_Agent"]:
        metrics = agent_monitor.get_agent_metrics(agent_id)
        agent_activity[agent_id] = {
            "total_executions": metrics.total_executions,
            "success_rate": metrics.successful_executions / metrics.total_executions
                if metrics.total_executions > 0 else 0,
            "avg_confidence": metrics.avg_confidence,
        }

    # Get upcoming deadlines (next 7 days)
    items = calendar_service.get_items_for_period(fiscal_year, fiscal_month)
    upcoming = [
        {"id": i.id, "label": i.label, "due_time": i.due_time.isoformat(), "status": i.status}
        for i in items
        if i.status != CloseStatus.COMPLETED and i.days_remaining() <= 7
    ]

    return DashboardResponse(
        close_progress=progress.model_dump(),
        pending_approvals=[a.model_dump() for a in pending],
        at_risk_items=at_risk,
        agent_activity=agent_activity,
        upcoming_deadlines=upcoming,
    )


# ============ Questions / Explanations ============

class QuestionRequest(BaseModel):
    question: str
    fiscal_year: int | None = None
    fiscal_month: int | None = None


class QuestionResponse(BaseModel):
    question: str
    answer: str
    sources: list[str]
    confidence: float


@router.post("/questions", response_model=QuestionResponse)
async def ask_question(request: QuestionRequest):
    """Answer finance questions using AI."""
    # This would integrate with an LLM for actual Q&A
    # For now, return a structured response

    fiscal_year = request.fiscal_year or datetime.utcnow().year
    fiscal_month = request.fiscal_month or datetime.utcnow().month

    question_lower = request.question.lower()

    if "status" in question_lower and "close" in question_lower:
        progress = calendar_service.get_close_progress(fiscal_year, fiscal_month)
        answer = f"Close completion: {progress.completion_percentage:.1f}%"
        if progress.overdue_items > 0:
            answer += f" {progress.overdue_items} items are overdue."
        sources = ["Calendar System", "Close Progress Data"]
        confidence = 0.95
    elif "risk" in question_lower or "delay" in question_lower:
        progress = calendar_service.get_close_progress(fiscal_year, fiscal_month)
        if progress.at_risk_items:
            answer = "Current risks:\n"
            for risk in progress.at_risk_items[:3]:
                answer += f"- {risk.get('label', 'Unknown')}: {risk.get('risk_reason', 'At risk')}\n"
        else:
            answer = "No significant risks identified."
        sources = ["Risk Analysis", "Calendar System"]
        confidence = 0.85
    else:
        answer = "I can help answer questions about close status, risks, deadlines, and agent activity. Please try asking about specific topics."
        sources = ["System Documentation"]
        confidence = 0.5

    return QuestionResponse(
        question=request.question,
        answer=answer,
        sources=sources,
        confidence=confidence,
    )
