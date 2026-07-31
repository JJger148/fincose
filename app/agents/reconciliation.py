"""Reconciliation Agent - Automated Account Reconciliation."""

from datetime import datetime
from typing import Any
import re

from app.agents.base import (
    BaseFinanceAgent,
    AgentCapability,
    AgentResult,
    AgentStatus,
)
from app.core.security import AgentPermissions, Permission


class ReconciliationAgent(BaseFinanceAgent):
    """Automated reconciliation agent.

    Responsibilities:
    - Retrieve balances from multiple sources
    - Compare and match transactions
    - Identify unmatched items
    - Prepare reconciliation package
    - Flag exceptions above materiality

    This agent performs the actual reconciliation work,
    leaving human review for exceptions and approval.
    """

    def __init__(self):
        super().__init__(
            agent_id="Reconciliation_Agent",
            name="Reconciliation Agent",
            description="Automated account reconciliation with exception flagging",
            capabilities=[
                AgentCapability.READ_GL,
                AgentCapability.PREPARE_RECONCILIATION,
                AgentCapability.COLLECT_EVIDENCE,
            ],
        )

    def get_required_context_fields(self) -> list[str]:
        return ["account_id", "period", "source_system"]

    def get_ontology_permissions(self) -> list[str]:
        return [
            "Account Reconciliation Process",
            "Account",
            "Bank Account",
            "Reconciliation Report",
            "Evidence",
            "Approval Record",
        ]

    async def execute(self, context: dict[str, Any]) -> AgentResult:
        """Execute reconciliation task."""
        result = AgentResult(
            agent_id=self.agent_id,
            agent_type=self.__class__.__name__,
            status=AgentStatus.WORKING,
            started_at=datetime.utcnow(),
        )

        try:
            # Validate permissions
            if not AgentPermissions.can_execute(Permission.PREPARE_RECONCILIATION):
                result.success = False
                result.error = "Agent does not have permission to prepare reconciliations"
                result.status = AgentStatus.FAILED
                result.completed_at = datetime.utcnow()
                return result

            account_id = context.get("account_id")
            period = context.get("period")
            source_system = context.get("source_system", "ERP")
            materiality = context.get("materiality", 1000.0)

            self.log_action("Starting reconciliation", {
                "account_id": account_id,
                "period": period,
            })

            # Step 1: Retrieve balances
            balances = await self._retrieve_balances(account_id, source_system)
            result.actions_taken.append("Retrieved balances from source systems")

            # Step 2: Get transactions
            transactions = await self._get_transactions(account_id, period)
            result.actions_taken.append(f"Retrieved {len(transactions)} transactions")

            # Step 3: Match transactions
            matched, unmatched = self._match_transactions(transactions)
            result.actions_taken.append(f"Matched {len(matched)} transactions")

            # Step 4: Identify exceptions
            exceptions = self._identify_exceptions(unmatched, materiality)
            result.actions_taken.append(f"Identified {len(exceptions)} exceptions")

            # Step 5: Generate reconciliation package
            reconciliation_package = self._generate_package(
                account_id, period, balances, matched, unmatched, exceptions
            )

            # Check if human approval is needed
            human_approval_required = len(exceptions) > 0 or any(
                abs(ex["amount"]) > materiality for ex in exceptions
            )

            result.success = True
            result.output = reconciliation_package
            result.message = f"Reconciliation complete. {len(matched)} matched, {len(exceptions)} exceptions."
            result.confidence = self._calculate_confidence(len(matched), len(exceptions))
            result.human_approval_required = human_approval_required
            result.ontology_objects_used = [
                "Account",
                f"Account_{account_id}",
                "Reconciliation Report",
            ]

            if human_approval_required:
                result.status = AgentStatus.WAITING_APPROVAL

        except Exception as e:
            result.success = False
            result.error = str(e)
            result.status = AgentStatus.FAILED

        result.completed_at = datetime.utcnow()
        self.record_execution(result)
        return result

    async def _retrieve_balances(
        self,
        account_id: str,
        source_system: str,
    ) -> dict[str, float]:
        """Retrieve account balances from source system."""
        # Simulated - in production, this would call ERP API
        return {
            "gl_balance": 125000.00,
            "subledger_balance": 124500.00,
            "bank_balance": 124500.00,
            "variance": 500.00,
        }

    async def _get_transactions(
        self,
        account_id: str,
        period: str,
    ) -> list[dict[str, Any]]:
        """Get transactions for the period."""
        # Simulated - in production, this would call ERP API
        return [
            {"id": "TXN001", "date": "2026-07-15", "description": "Payment received", "amount": 5000.00, "status": "cleared"},
            {"id": "TXN002", "date": "2026-07-16", "description": "Wire transfer", "amount": -3000.00, "status": "cleared"},
            {"id": "TXN003", "date": "2026-07-20", "description": "Bank fee", "amount": -50.00, "status": "cleared"},
            {"id": "TXN004", "date": "2026-07-25", "description": "Customer payment", "amount": 2000.00, "status": "pending"},
            {"id": "TXN005", "date": "2026-07-28", "description": "Interest payment", "amount": -450.00, "status": "cleared"},
        ]

    def _match_transactions(
        self,
        transactions: list[dict[str, Any]],
    ) -> tuple[list[dict], list[dict]]:
        """Match transactions between sources."""
        matched = []
        unmatched = []

        for txn in transactions:
            if txn.get("status") == "cleared":
                matched.append(txn)
            else:
                unmatched.append(txn)

        return matched, unmatched

    def _identify_exceptions(
        self,
        unmatched: list[dict[str, Any]],
        materiality: float,
    ) -> list[dict[str, Any]]:
        """Identify exceptions above materiality."""
        exceptions = []

        for txn in unmatched:
            amount = abs(txn.get("amount", 0))
            if amount > materiality:
                exceptions.append({
                    "type": "unmatched_transaction",
                    "transaction_id": txn.get("id"),
                    "description": txn.get("description"),
                    "amount": txn.get("amount"),
                    "date": txn.get("date"),
                    "above_materiality": True,
                    "age_days": self._calculate_age_days(txn.get("date")),
                })

        return exceptions

    def _calculate_age_days(self, date_str: str) -> int:
        """Calculate age of transaction in days."""
        if not date_str:
            return 0
        # Simplified - would use actual date arithmetic
        return 5

    def _generate_package(
        self,
        account_id: str,
        period: str,
        balances: dict[str, float],
        matched: list[dict],
        unmatched: list[dict],
        exceptions: list[dict],
    ) -> dict[str, Any]:
        """Generate reconciliation package."""
        return {
            "account_id": account_id,
            "period": period,
            "reconciliation_date": datetime.utcnow().isoformat(),
            "balances": balances,
            "matching_summary": {
                "total_transactions": len(matched) + len(unmatched),
                "matched_count": len(matched),
                "unmatched_count": len(unmatched),
                "match_rate": len(matched) / (len(matched) + len(unmatched)) * 100
                    if (len(matched) + len(unmatched)) > 0 else 0,
            },
            "matched_transactions": matched,
            "unmatched_items": unmatched,
            "exceptions": exceptions,
            "status": "ready_for_review" if not exceptions else "exceptions_found",
            "required_controls": ["Independent Review", "Manager Approval"],
        }

    def _calculate_confidence(self, matched: int, exceptions: int) -> float:
        """Calculate confidence in reconciliation."""
        if matched == 0:
            return 0.0
        base_confidence = min(0.95, 0.80 + (matched * 0.01))
        if exceptions > 0:
            base_confidence -= min(0.20, exceptions * 0.05)
        return max(0.0, base_confidence)


# Global instance
reconciliation_agent = ReconciliationAgent()
