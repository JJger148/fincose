"""Close Manager Agent - Virtual Controller Assistant."""

from datetime import datetime
from typing import Any

from app.agents.base import (
    BaseFinanceAgent,
    AgentCapability,
    AgentResult,
    AgentStatus,
)
from app.calendar.service import calendar_service
from app.calendar.models import CloseStatus


class CloseManagerAgent(BaseFinanceAgent):
    """Virtual assistant for the Controller.

    Responsibilities:
    - Monitor close progress
    - Identify delays
    - Summarize risks
    - Communicate status

    This agent answers questions like:
    - "What is the status of July close?"
    - "Why is close delayed?"
    - "What actions are recommended?"
    """

    def __init__(self):
        super().__init__(
            agent_id="Close_Manager_Agent",
            name="Close Manager Agent",
            description="Virtual assistant for Controller to monitor close progress and identify risks",
            capabilities=[
                AgentCapability.MONITOR_CLOSE,
                AgentCapability.IDENTIFY_RISKS,
                AgentCapability.COMMUNICATE_STATUS,
                AgentCapability.SUGGEST_ACTIONS,
            ],
        )

    def get_required_context_fields(self) -> list[str]:
        return ["fiscal_year", "fiscal_month"]

    def get_ontology_permissions(self) -> list[str]:
        return [
            "Month End Close Process",
            "Fiscal Period",
            "Close Window",
            "Task Deadline",
            "Accountant Role",
            "Controller Role",
            "Approval Record",
        ]

    async def execute(self, context: dict[str, Any]) -> AgentResult:
        """Execute close monitoring task."""
        result = AgentResult(
            agent_id=self.agent_id,
            agent_type=self.__class__.__name__,
            status=AgentStatus.WORKING,
            started_at=datetime.utcnow(),
        )

        try:
            fiscal_year = context.get("fiscal_year", datetime.now().year)
            fiscal_month = context.get("fiscal_month", datetime.now().month)
            query = context.get("query", "status")

            self.log_action("Processing close status query", context)

            # Get close progress
            progress = calendar_service.get_close_progress(fiscal_year, fiscal_month)

            if query == "status":
                output = self._generate_status_report(progress)
            elif query == "risks":
                output = self._generate_risk_report(progress)
            elif query == "recommendations":
                output = self._generate_recommendations(progress)
            elif query == "full":
                output = self._generate_full_report(progress)
            else:
                output = self._generate_status_report(progress)

            result.success = True
            result.output = output
            result.message = "Close status report generated"
            result.confidence = 0.95
            result.actions_taken = ["Monitored close progress", "Generated status report"]

        except Exception as e:
            result.success = False
            result.error = str(e)
            result.status = AgentStatus.FAILED

        result.completed_at = datetime.utcnow()
        self.record_execution(result)
        return result

    def _generate_status_report(self, progress) -> dict[str, Any]:
        """Generate status report."""
        return {
            "report_type": "close_status",
            "fiscal_period": progress.fiscal_period,
            "completion_percentage": progress.completion_percentage,
            "status_summary": {
                "total_items": progress.total_items,
                "completed": progress.completed_items,
                "in_progress": progress.in_progress_items,
                "blocked": progress.blocked_items,
                "overdue": progress.overdue_items,
            },
            "on_track": progress.on_track,
            "estimated_completion": progress.estimated_end,
        }

    def _generate_risk_report(self, progress) -> dict[str, Any]:
        """Generate risk report."""
        risks = []

        # Check overdue items
        if progress.overdue_items > 0:
            risks.append({
                "risk_type": "overdue_items",
                "severity": "high",
                "description": f"{progress.overdue_items} items are overdue",
                "items": progress.at_risk_items,
            })

        # Check blocked items
        if progress.blocked_items > 0:
            risks.append({
                "risk_type": "blocked_items",
                "severity": "medium",
                "description": f"{progress.blocked_items} items are blocked by dependencies",
            })

        # Check completion pace
        if progress.completion_percentage < 50 and progress.at_risk_items:
            risks.append({
                "risk_type": "pace_concern",
                "severity": "medium",
                "description": "Close is behind pace with risk items outstanding",
            })

        return {
            "report_type": "risk_analysis",
            "fiscal_period": progress.fiscal_period,
            "risk_count": len(risks),
            "risks": risks,
            "recommendations": self._get_risk_recommendations(risks),
        }

    def _generate_recommendations(self, progress) -> dict[str, Any]:
        """Generate recommended actions."""
        recommendations = []

        # Check overdue items
        if progress.overdue_items > 0:
            recommendations.append({
                "priority": "high",
                "action": "Escalate overdue items to responsible owners",
                "rationale": f"{progress.overdue_items} items are past their due date",
            })

        # Check by owner
        for owner, stats in progress.items_by_owner.items():
            if stats["in_progress"] > 3:
                recommendations.append({
                    "priority": "medium",
                    "action": f"Review workload with {owner}",
                    "rationale": f"{owner} has {stats['in_progress']} items in progress",
                })

        # Check by type
        for item_type, stats in progress.items_by_type.items():
            if stats["total"] > 0 and stats["completed"] == 0:
                recommendations.append({
                    "priority": "high",
                    "action": f"Start {item_type} tasks immediately",
                    "rationale": "No tasks of this type have been completed",
                })

        return {
            "report_type": "recommendations",
            "fiscal_period": progress.fiscal_period,
            "recommendation_count": len(recommendations),
            "recommendations": recommendations,
        }

    def _generate_full_report(self, progress) -> dict[str, Any]:
        """Generate comprehensive close report."""
        return {
            "report_type": "full_close_report",
            "fiscal_period": progress.fiscal_period,
            "generated_at": datetime.utcnow().isoformat(),
            "status": self._generate_status_report(progress),
            "risks": self._generate_risk_report(progress),
            "recommendations": self._generate_recommendations(progress),
            "items_by_type": progress.items_by_type,
            "items_by_owner": progress.items_by_owner,
        }

    def _get_risk_recommendations(self, risks: list[dict]) -> list[str]:
        """Get recommendations based on risks."""
        recs = []
        for risk in risks:
            if risk["risk_type"] == "overdue_items":
                recs.append("Immediately escalate overdue items to Controller")
                recs.append("Assign additional resources if possible")
            elif risk["risk_type"] == "blocked_items":
                recs.append("Review and resolve blocking dependencies")
            elif risk["risk_type"] == "pace_concern":
                recs.append("Consider extending close window or reducing scope")
        return recs


# Global instance
close_manager_agent = CloseManagerAgent()
