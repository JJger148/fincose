"""Variance Analysis Agent - Automated Variance Detection and Explanation."""

from datetime import datetime
from typing import Any

from app.agents.base import (
    BaseFinanceAgent,
    AgentCapability,
    AgentResult,
    AgentStatus,
)


class VarianceAnalysisAgent(BaseFinanceAgent):
    """Automated variance analysis agent.

    Responsibilities:
    - Analyze GL account changes
    - Identify variance drivers
    - Quantify impact of each driver
    - Generate explanations for sign-off

    This agent provides the analytical foundation for
    variance review, with human judgment for narrative.
    """

    def __init__(self):
        super().__init__(
            agent_id="Variance_Agent",
            name="Variance Analysis Agent",
            description="Automated variance analysis with driver identification",
            capabilities=[
                AgentCapability.READ_GL,
                AgentCapability.ANALYZE_VARIANCE,
                AgentCapability.GENERATE_REPORT,
            ],
        )

    def get_required_context_fields(self) -> list[str]:
        return ["account_id", "current_period", "prior_period"]

    def get_ontology_permissions(self) -> list[str]:
        return [
            "Variance Analysis Process",
            "Account",
            "Variance Explanation",
            "Financial Reporting Process",
        ]

    async def execute(self, context: dict[str, Any]) -> AgentResult:
        """Execute variance analysis task."""
        result = AgentResult(
            agent_id=self.agent_id,
            agent_type=self.__class__.__name__,
            status=AgentStatus.WORKING,
            started_at=datetime.utcnow(),
        )

        try:
            account_id = context.get("account_id")
            current_period = context.get("current_period", "July 2026")
            prior_period = context.get("prior_period", "June 2026")
            budget = context.get("budget", None)

            self.log_action("Starting variance analysis", {
                "account_id": account_id,
                "current_period": current_period,
                "prior_period": prior_period,
            })

            # Step 1: Retrieve GL data
            gl_data = await self._retrieve_gl_data(account_id, current_period, prior_period)
            result.actions_taken.append("Retrieved GL data")

            # Step 2: Calculate variances
            variances = self._calculate_variances(gl_data, budget)
            result.actions_taken.append(f"Calculated {len(variances)} variance items")

            # Step 3: Identify drivers
            drivers = await self._identify_drivers(gl_data, variances)
            result.actions_taken.append(f"Identified {len(drivers)} variance drivers")

            # Step 4: Generate explanation
            explanation = self._generate_explanation(account_id, variances, drivers)

            result.success = True
            result.output = {
                "account_id": account_id,
                "period": current_period,
                "analysis_date": datetime.utcnow().isoformat(),
                "gl_summary": gl_data,
                "variances": variances,
                "drivers": drivers,
                "explanation": explanation,
                "status": "ready_for_review",
            }
            result.message = f"Variance analysis complete. {len(drivers)} drivers identified."
            result.confidence = self._calculate_confidence(drivers)
            result.ontology_objects_used = [
                "Account",
                f"Account_{account_id}",
                "Variance Explanation",
            ]

        except Exception as e:
            result.success = False
            result.error = str(e)
            result.status = AgentStatus.FAILED

        result.completed_at = datetime.utcnow()
        self.record_execution(result)
        return result

    async def _retrieve_gl_data(
        self,
        account_id: str,
        current_period: str,
        prior_period: str,
    ) -> dict[str, Any]:
        """Retrieve GL data for variance analysis."""
        # Simulated - in production, this would call ERP API
        return {
            "account_id": account_id,
            "account_name": "Revenue - Product Sales",
            "current_period": {
                "period": current_period,
                "actual": 1850000.00,
                "budget": 1700000.00,
            },
            "prior_period": {
                "period": prior_period,
                "actual": 1680000.00,
            },
            "transactions": [
                {"date": "2026-07-01", "description": "Customer A - Contract", "amount": 450000},
                {"date": "2026-07-05", "description": "Customer B - Expansion", "amount": 320000},
                {"date": "2026-07-10", "description": "Customer C - New", "amount": 180000},
                {"date": "2026-07-15", "description": "Customer D - Renewal", "amount": 290000},
                {"date": "2026-07-20", "description": "Customer E - Upsell", "amount": 150000},
                {"date": "2026-07-25", "description": "Customer F - New", "amount": 200000},
                {"date": "2026-07-28", "description": "Adjustments", "amount": -95000},
            ],
        }

    def _calculate_variances(
        self,
        gl_data: dict[str, Any],
        budget: float | None,
    ) -> list[dict[str, Any]]:
        """Calculate variances vs prior period and budget."""
        current = gl_data["current_period"]
        prior = gl_data["prior_period"]

        vs_prior = current["actual"] - prior["actual"]
        vs_prior_pct = (vs_prior / prior["actual"] * 100) if prior["actual"] != 0 else 0

        variances = [
            {
                "type": "vs_prior_period",
                "label": f"Change vs {prior['period']}",
                "amount": vs_prior,
                "percentage": vs_prior_pct,
                "favorable": vs_prior > 0,
                "material": abs(vs_prior) > 50000,
            }
        ]

        if budget:
            vs_budget = current["actual"] - budget
            vs_budget_pct = (vs_budget / budget * 100) if budget != 0 else 0
            variances.append({
                "type": "vs_budget",
                "label": "Variance vs Budget",
                "amount": vs_budget,
                "percentage": vs_budget_pct,
                "favorable": vs_budget > 0,
                "material": abs(vs_budget) > 50000,
            })

        return variances

    async def _identify_drivers(
        self,
        gl_data: dict[str, Any],
        variances: list[dict],
    ) -> list[dict[str, Any]]:
        """Identify and quantify variance drivers."""
        drivers = []

        # Analyze transaction patterns
        transactions = gl_data.get("transactions", [])
        positive_txns = [t for t in transactions if t["amount"] > 0]
        negative_txns = [t for t in transactions if t["amount"] < 0]

        if positive_txns:
            total_positive = sum(t["amount"] for t in positive_txns)

            # Customer expansion driver
            expansion = sum(
                t["amount"] for t in positive_txns
                if "expansion" in t["description"].lower() or "upsell" in t["description"].lower()
            )
            if expansion > 0:
                drivers.append({
                    "name": "Customer Expansion / Upsell",
                    "amount": expansion,
                    "percentage": (expansion / total_positive * 100) if total_positive > 0 else 0,
                    "description": "Additional revenue from existing customer growth",
                })

            # New customer driver
            new_customer = sum(
                t["amount"] for t in positive_txns
                if "new" in t["description"].lower()
            )
            if new_customer > 0:
                drivers.append({
                    "name": "New Customer Revenue",
                    "amount": new_customer,
                    "percentage": (new_customer / total_positive * 100) if total_positive > 0 else 0,
                    "description": "Revenue from new customer acquisitions",
                })

            # Base/Renewal driver
            renewal = sum(
                t["amount"] for t in positive_txns
                if "renewal" in t["description"].lower() or "contract" in t["description"].lower()
            )
            if renewal > 0:
                drivers.append({
                    "name": "Base Contract Revenue",
                    "amount": renewal,
                    "percentage": (renewal / total_positive * 100) if total_positive > 0 else 0,
                    "description": "Revenue from contract renewals and base business",
                })

        # Adjustments/one-time items
        if negative_txns:
            total_negative = sum(t["amount"] for t in negative_txns)
            drivers.append({
                "name": "Adjustments / One-time Items",
                "amount": total_negative,
                "percentage": abs(total_negative / gl_data["current_period"]["actual"] * 100),
                "description": "Credits, adjustments, and one-time items",
            })

        return drivers

    def _generate_explanation(
        self,
        account_id: str,
        variances: list[dict],
        drivers: list[dict],
    ) -> dict[str, Any]:
        """Generate narrative explanation."""
        vs_prior = next((v for v in variances if v["type"] == "vs_prior_period"), None)

        narrative_parts = []
        if vs_prior:
            direction = "increased" if vs_prior["amount"] > 0 else "decreased"
            narrative_parts.append(
                f"Revenue {direction} by ${abs(vs_prior['amount']):,.0f} "
                f"({vs_prior['percentage']:.1f}%) compared to prior period."
            )

        if drivers:
            top_driver = max(drivers, key=lambda d: abs(d["amount"]))
            narrative_parts.append(
                f"The primary driver was {top_driver['name']} "
                f"contributing ${abs(top_driver['amount']):,.0f} "
                f"({top_driver['percentage']:.1f}% of change)."
            )

        return {
            "narrative": " ".join(narrative_parts),
            "drivers": drivers,
            "analytical_support": "Based on transaction-level analysis of GL entries",
            "confidence_factors": ["Complete transaction data", "Clear categorization"],
        }

    def _calculate_confidence(self, drivers: list[dict]) -> float:
        """Calculate confidence in variance analysis."""
        if not drivers:
            return 0.5

        # Higher confidence if we can explain most of the variance
        total_explained = sum(abs(d["amount"]) for d in drivers)
        coverage = min(1.0, total_explained / 200000)  # Assume 200K is full explanation
        return min(0.95, 0.75 + coverage * 0.15)


# Global instance
variance_analysis_agent = VarianceAnalysisAgent()
