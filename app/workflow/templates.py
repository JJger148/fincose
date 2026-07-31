"""Pre-defined Workflow Templates."""

from app.workflow.models import WorkflowTemplate
from app.workflow.engine import workflow_engine

# Type aliases for clarity
MonthlyCloseTemplate = WorkflowTemplate
VarianceAnalysisTemplate = WorkflowTemplate
ReconciliationTemplate = WorkflowTemplate


def create_monthly_close_template() -> "MonthlyCloseTemplate":
    """Create the standard monthly close workflow template."""
    template = WorkflowTemplate(
        name="Monthly Financial Close",
        description="Standard monthly financial close workflow",
        version="1.0",
        tasks=[
            {
                "id": "period_close",
                "name": "Close Accounting Period",
                "description": "Lock the accounting period to prevent further entries",
                "assignee_role": "System",
                "agent_id": "System_Agent",
                "priority": "critical",
                "tags": ["system", "automation"],
            },
            {
                "id": "ap_cutoff",
                "name": "AP Cutoff",
                "description": "Process outstanding invoices and apply payment runs",
                "assignee_role": "AP Accountant",
                "priority": "high",
                "tags": ["ap", "cutoff"],
            },
            {
                "id": "ar_cutoff",
                "name": "AR Cutoff",
                "description": "Process outstanding invoices and credit memos",
                "assignee_role": "AR Accountant",
                "priority": "high",
                "tags": ["ar", "cutoff"],
            },
            {
                "id": "cash_reconciliation",
                "name": "Cash Reconciliation",
                "description": "Reconcile all bank accounts and cash accounts",
                "assignee_role": "Treasury Accountant",
                "agent_id": "Reconciliation_Agent",
                "priority": "high",
                "tags": ["reconciliation", "cash"],
                "depends_on": ["ap_cutoff", "ar_cutoff"],
            },
            {
                "id": "intercompany_reconciliation",
                "name": "Intercompany Reconciliation",
                "description": "Match and eliminate intercompany balances",
                "assignee_role": "Accountant",
                "agent_id": "Reconciliation_Agent",
                "priority": "normal",
                "tags": ["reconciliation", "intercompany"],
                "depends_on": ["cash_reconciliation"],
            },
            {
                "id": "accrual_review",
                "name": "Accrual Review",
                "description": "Review and adjust accruals",
                "assignee_role": "Accountant",
                "priority": "normal",
                "tags": ["accruals", "review"],
                "depends_on": ["intercompany_reconciliation"],
            },
            {
                "id": "journal_review",
                "name": "Journal Entry Review",
                "description": "Review and approve all manual journal entries",
                "assignee_role": "Accounting Manager",
                "requires_approval": True,
                "approval_role": "Controller",
                "priority": "high",
                "tags": ["journal", "review"],
                "depends_on": ["accrual_review"],
            },
            {
                "id": "variance_analysis",
                "name": "Variance Analysis",
                "description": "Analyze significant variances vs budget/forecast",
                "assignee_role": "Financial Analyst",
                "agent_id": "Variance_Agent",
                "priority": "normal",
                "tags": ["variance", "analysis"],
                "depends_on": ["journal_review"],
            },
            {
                "id": "management_review",
                "name": "Management Review",
                "description": "Controller review of financials",
                "assignee_role": "Controller",
                "priority": "high",
                "tags": ["review", "approval"],
                "depends_on": ["variance_analysis"],
            },
            {
                "id": "close_certification",
                "name": "Close Certification",
                "description": "Certify the close is complete",
                "assignee_role": "Controller",
                "requires_approval": True,
                "approval_role": "CFO",
                "priority": "critical",
                "tags": ["certification", "close"],
                "depends_on": ["management_review"],
            },
        ],
        dependencies=[
            {"source": "ap_cutoff", "target": "cash_reconciliation"},
            {"source": "ar_cutoff", "target": "cash_reconciliation"},
            {"source": "cash_reconciliation", "target": "intercompany_reconciliation"},
            {"source": "intercompany_reconciliation", "target": "accrual_review"},
            {"source": "accrual_review", "target": "journal_review"},
            {"source": "journal_review", "target": "variance_analysis"},
            {"source": "variance_analysis", "target": "management_review"},
            {"source": "management_review", "target": "close_certification"},
        ],
        default_timeout_hours=24,
    )

    return workflow_engine.register_template(template)


def create_variance_analysis_template() -> "VarianceAnalysisTemplate":
    """Create a variance analysis workflow template."""
    template = WorkflowTemplate(
        name="Variance Analysis",
        description="Workflow for analyzing account variances",
        version="1.0",
        tasks=[
            {
                "id": "data_collection",
                "name": "Collect Variance Data",
                "description": "Gather current and prior period data",
                "assignee_role": "Financial Analyst",
                "agent_id": "Data_Agent",
                "priority": "normal",
                "tags": ["data", "collection"],
            },
            {
                "id": "driver_analysis",
                "name": "Driver Analysis",
                "description": "Identify and quantify variance drivers",
                "assignee_role": "Financial Analyst",
                "agent_id": "Variance_Agent",
                "priority": "normal",
                "tags": ["analysis", "drivers"],
                "depends_on": ["data_collection"],
            },
            {
                "id": "explanation_draft",
                "name": "Draft Explanation",
                "description": "Draft narrative explanation of variances",
                "assignee_role": "Financial Analyst",
                "agent_id": "Variance_Agent",
                "priority": "normal",
                "tags": ["documentation"],
                "depends_on": ["driver_analysis"],
            },
            {
                "id": "manager_review",
                "name": "Manager Review",
                "description": "Review variance explanations",
                "assignee_role": "Accounting Manager",
                "priority": "normal",
                "tags": ["review"],
                "depends_on": ["explanation_draft"],
            },
        ],
        default_timeout_hours=48,
    )

    return workflow_engine.register_template(template)


def create_reconciliation_template() -> "ReconciliationTemplate":
    """Create a reconciliation workflow template."""
    template = WorkflowTemplate(
        name="Account Reconciliation",
        description="Workflow for reconciling accounts",
        version="1.0",
        tasks=[
            {
                "id": "balance_retrieval",
                "name": "Retrieve Balances",
                "description": "Get balances from source systems",
                "assignee_role": "System",
                "agent_id": "Reconciliation_Agent",
                "priority": "high",
                "tags": ["automation", "data"],
            },
            {
                "id": "match_transactions",
                "name": "Match Transactions",
                "description": "Match transactions between sources",
                "assignee_role": "System",
                "agent_id": "Reconciliation_Agent",
                "priority": "high",
                "tags": ["automation", "matching"],
                "depends_on": ["balance_retrieval"],
            },
            {
                "id": "exception_review",
                "name": "Review Exceptions",
                "description": "Review unmatched items",
                "assignee_role": "Accountant",
                "priority": "high",
                "tags": ["review", "exceptions"],
                "depends_on": ["match_transactions"],
            },
            {
                "id": "adjustments",
                "name": "Record Adjustments",
                "description": "Record required adjustments",
                "assignee_role": "Accountant",
                "requires_approval": True,
                "approval_role": "Accounting Manager",
                "priority": "normal",
                "tags": ["adjustments"],
                "depends_on": ["exception_review"],
            },
            {
                "id": "sign_off",
                "name": "Sign-off",
                "description": "Approve reconciliation",
                "assignee_role": "Accounting Manager",
                "requires_approval": True,
                "approval_role": "Controller",
                "priority": "high",
                "tags": ["approval", "sign-off"],
                "depends_on": ["adjustments"],
            },
        ],
        default_timeout_hours=24,
    )

    return workflow_engine.register_template(template)


def initialize_templates() -> None:
    """Initialize all workflow templates."""
    create_monthly_close_template()
    create_variance_analysis_template()
    create_reconciliation_template()
