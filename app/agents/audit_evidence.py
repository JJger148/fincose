"""Audit Evidence Agent - Automated Evidence Collection and Validation."""

from datetime import datetime
from typing import Any

from app.agents.base import (
    BaseFinanceAgent,
    AgentCapability,
    AgentResult,
    AgentStatus,
)


class AuditEvidenceAgent(BaseFinanceAgent):
    """Automated audit evidence collection agent.

    Responsibilities:
    - Collect supporting documentation
    - Verify evidence completeness
    - Prepare audit packages
    - Check controls execution

    This agent ensures all required evidence is collected
    and properly documented for audit readiness.
    """

    def __init__(self):
        super().__init__(
            agent_id="Audit_Evidence_Agent",
            name="Audit Evidence Agent",
            description="Automated audit evidence collection and validation",
            capabilities=[
                AgentCapability.COLLECT_EVIDENCE,
                AgentCapability.READ_GL,
                AgentCapability.GENERATE_REPORT,
            ],
        )

    def get_required_context_fields(self) -> list[str]:
        return ["audit_type", "period", "scope"]

    def get_ontology_permissions(self) -> list[str]:
        return [
            "Audit Support Process",
            "Audit Evidence",
            "Approval Record",
            "Close Checklist",
            "Reconciliation Report",
            "Journal Entry",
        ]

    async def execute(self, context: dict[str, Any]) -> AgentResult:
        """Execute audit evidence collection task."""
        result = AgentResult(
            agent_id=self.agent_id,
            agent_type=self.__class__.__name__,
            status=AgentStatus.WORKING,
            started_at=datetime.utcnow(),
        )

        try:
            audit_type = context.get("audit_type", "internal")
            period = context.get("period", "July 2026")
            scope = context.get("scope", ["reconciliations", "journals", "approvals"])

            self.log_action("Starting evidence collection", {
                "audit_type": audit_type,
                "period": period,
            })

            # Step 1: Identify required evidence
            required_evidence = self._identify_required_evidence(scope, period)
            result.actions_taken.append(f"Identified {len(required_evidence)} required evidence items")

            # Step 2: Collect evidence
            collected_evidence = await self._collect_evidence(required_evidence)
            result.actions_taken.append(f"Collected {len(collected_evidence)} evidence items")

            # Step 3: Validate completeness
            validation = self._validate_evidence(collected_evidence)
            result.actions_taken.append("Validated evidence completeness")

            # Step 4: Check controls
            controls_check = await self._check_controls(period, scope)
            result.actions_taken.append(f"Checked {len(controls_check)} controls")

            # Step 5: Generate audit package
            package = self._generate_audit_package(
                audit_type, period, collected_evidence, validation, controls_check
            )

            result.success = True
            result.output = package
            result.message = f"Evidence collection complete. {validation['complete_count']}/{validation['total_count']} items complete."
            result.confidence = validation['completeness_rate']
            result.ontology_objects_used = [
                "Audit Evidence",
                "Audit Support Process",
                "Close Checklist",
            ]

            if validation['completeness_rate'] < 0.90:
                result.human_approval_required = True

        except Exception as e:
            result.success = False
            result.error = str(e)
            result.status = AgentStatus.FAILED

        result.completed_at = datetime.utcnow()
        self.record_execution(result)
        return result

    def _identify_required_evidence(
        self,
        scope: list[str],
        period: str,
    ) -> list[dict[str, Any]]:
        """Identify required evidence based on scope."""
        required = []

        if "reconciliations" in scope:
            required.extend([
                {"type": "reconciliation", "item": "Cash Reconciliation", "required_fields": ["document", "reviewer_approval", "timestamp", "owner"]},
                {"type": "reconciliation", "item": "Accrual Reconciliation", "required_fields": ["document", "reviewer_approval", "timestamp", "owner"]},
            ])

        if "journals" in scope:
            required.extend([
                {"type": "journal", "item": "Manual Journal Entries", "required_fields": ["approval_record", "supporting_documentation"]},
                {"type": "journal", "item": "Recurring Accruals", "required_fields": ["policy_reference", "approval"]},
            ])

        if "approvals" in scope:
            required.extend([
                {"type": "approval", "item": "Controller Approval", "required_fields": ["signed_approval", "timestamp"]},
                {"type": "approval", "item": "CFO Certification", "required_fields": ["signed_certification", "timestamp"]},
            ])

        if "close" in scope:
            required.append({
                "type": "close_checklist",
                "item": "Month-End Close Checklist",
                "required_fields": ["completed_checklist", "signatures"]
            })

        return required

    async def _collect_evidence(
        self,
        required: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        """Collect evidence items."""
        collected = []

        for req in required:
            # Simulated evidence collection
            evidence = {
                "type": req["type"],
                "item": req["item"],
                "required_fields": req["required_fields"],
                "collected_fields": {},
                "status": "incomplete",
                "collected_at": datetime.utcnow().isoformat(),
            }

            # Simulate field collection
            for field in req["required_fields"]:
                # In production, would retrieve actual evidence
                evidence["collected_fields"][field] = {
                    "present": True,
                    "verified": True,
                    "value": f"[{field} value]" if field != "document" else None,
                }

            # Check completeness
            all_present = all(
                evidence["collected_fields"].get(f, {}).get("present", False)
                for f in req["required_fields"]
            )
            evidence["status"] = "complete" if all_present else "incomplete"

            collected.append(evidence)

        return collected

    def _validate_evidence(
        self,
        collected: list[dict[str, Any]],
    ) -> dict[str, Any]:
        """Validate evidence completeness."""
        total_count = len(collected)
        complete_count = sum(1 for e in collected if e["status"] == "complete")
        incomplete_count = total_count - complete_count

        incomplete_items = [
            {"item": e["item"], "type": e["type"]}
            for e in collected
            if e["status"] == "incomplete"
        ]

        return {
            "total_count": total_count,
            "complete_count": complete_count,
            "incomplete_count": incomplete_count,
            "completeness_rate": complete_count / total_count if total_count > 0 else 0,
            "incomplete_items": incomplete_items,
            "validation_timestamp": datetime.utcnow().isoformat(),
        }

    async def _check_controls(
        self,
        period: str,
        scope: list[str],
    ) -> list[dict[str, Any]]:
        """Check if required controls were executed."""
        controls = []

        # Define standard controls
        standard_controls = [
            {"name": "Independent Review", "category": "reconciliation", "required": True},
            {"name": "Segregation of Duties", "category": "journal", "required": True},
            {"name": "Manager Approval", "category": "approval", "required": True},
            {"name": "Supporting Documentation", "category": "documentation", "required": True},
            {"name": "Cutoff Testing", "category": "period", "required": True},
        ]

        for control in standard_controls:
            if any(scope_item in control["category"] for scope_item in scope):
                # Simulated control check
                controls.append({
                    "control_name": control["name"],
                    "control_category": control["category"],
                    "status": "performed",
                    "evidence_available": True,
                    "exceptions": [],
                    "last_tested": datetime.utcnow().isoformat(),
                })

        return controls

    def _generate_audit_package(
        self,
        audit_type: str,
        period: str,
        evidence: list[dict],
        validation: dict,
        controls: list[dict],
    ) -> dict[str, Any]:
        """Generate comprehensive audit package."""
        return {
            "package_id": f"AUDIT-{period}-{audit_type.upper()}",
            "audit_type": audit_type,
            "period": period,
            "generated_at": datetime.utcnow().isoformat(),
            "evidence_summary": {
                "total_items": validation["total_count"],
                "complete_items": validation["complete_count"],
                "incomplete_items": validation["incomplete_count"],
                "completeness_rate": validation["completeness_rate"],
            },
            "evidence_items": evidence,
            "controls_summary": {
                "total_controls": len(controls),
                "performed_count": sum(1 for c in controls if c["status"] == "performed"),
                "exceptions_count": sum(len(c.get("exceptions", [])) for c in controls),
            },
            "controls": controls,
            "status": "ready_for_auditor" if validation["completeness_rate"] >= 0.90 else "incomplete",
            "required_actions": [
                {"action": "Complete missing evidence", "priority": "high"}
            ] if validation["incomplete_count"] > 0 else [],
        }


# Global instance
audit_evidence_agent = AuditEvidenceAgent()
