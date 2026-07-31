"""BFO 2020 Ontology Models for Finance Operations.

This module implements the Basic Formal Ontology (BFO) 2020 as the semantic
model for finance operations. Every activity is represented as a planned
process occurrence performed by an agent or human role during a temporal
interval producing information artifacts subject to controls.
"""

from datetime import datetime
from enum import Enum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field


class BFOEntityType(str, Enum):
    """BFO 2020 entity types aligned with finance concepts."""

    MATERIAL_ENTITY = "material_entity"
    IMMATERIAL_ENTITY = "immaterial_entity"
    PROCESS = "process"
    ROLE = "role"
    INFORMATION_CONTENT_ENTITY = "information_content_entity"
    TEMPORAL_ENTITY = "temporal_entity"
    REALIZABLE_ENTITY = "realizable_entity"


class Entity(BaseModel):
    """Base class for all BFO entities."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    bfo_type: BFOEntityType
    label: str
    description: str | None = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    properties: dict[str, Any] = Field(default_factory=dict)


class MaterialEntity(Entity):
    """BFO Material Entity - physical or physically realizable entities."""

    bfo_type: BFOEntityType = BFOEntityType.MATERIAL_ENTITY


class LegalEntity(MaterialEntity):
    """A legal entity (company, corporation)."""

    label: str = "Legal Entity"
    jurisdiction: str | None = None
    registration_number: str | None = None
    entity_type: str | None = None  # corporation, llc, partnership, etc.


class BusinessUnit(MaterialEntity):
    """A business unit within a legal entity."""

    label: str = "Business Unit"
    parent_entity_id: str | None = None
    cost_center: str | None = None
    operating_currency: str = "USD"


class Account(MaterialEntity):
    """Chart of account element."""

    label: str = "Account"
    account_type: str  # asset, liability, equity, revenue, expense
    account_number: str
    description: str | None = None
    is_active: bool = True
    balance_type: str  # debit, credit
    consolidation_account: str | None = None
    tax_account: bool = False


class BankAccount(MaterialEntity):
    """A bank account."""

    label: str = "Bank Account"
    bank_name: str
    account_number: str
    routing_number: str | None = None
    iban: str | None = None
    currency: str = "USD"
    account_type: str = "checking"  # checking, savings, money_market


class Customer(MaterialEntity):
    """A customer entity."""

    label: str = "Customer"
    customer_code: str
    credit_limit: float | None = None
    payment_terms: str | None = None
    tax_id: str | None = None


class Vendor(MaterialEntity):
    """A vendor/supplier entity."""

    label: str = "Vendor"
    vendor_code: str
    payment_terms: str | None = None
    tax_id: str | None = None
    w9_received: bool = False


class Employee(MaterialEntity):
    """An employee entity."""

    label: str = "Employee"
    employee_id: str
    department: str | None = None
    job_title: str | None = None
    cost_center: str | None = None


class Role(BaseModel):
    """BFO Role - realizable entity representing responsibilities."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    label: str
    description: str | None = None
    role_type: str  # accountant, controller, reviewer, approver, auditor, agent
    is_active: bool = True
    assigned_to: str | None = None  # user_id or agent_id
    permissions: list[str] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Process(Entity):
    """BFO Process - temporal entities that unfold over time."""

    bfo_type: BFOEntityType = BFOEntityType.PROCESS
    process_type: str  # month_end_close, reconciliation, journal_review, etc.
    status: str = "planned"  # planned, in_progress, completed, failed, cancelled
    started_at: datetime | None = None
    completed_at: datetime | None = None
    performed_by: str | None = None
    fiscal_period_id: str | None = None
    dependencies: list[str] = Field(default_factory=list)
    outputs: list[str] = Field(default_factory=list)
    controls: list[str] = Field(default_factory=list)


class MonthEndCloseProcess(Process):
    """Month-end financial close process."""

    label: str = "Month End Close Process"
    process_type: str = "month_end_close"
    fiscal_year: int
    fiscal_month: int
    target_completion_date: datetime | None = None
    actual_completion_date: datetime | None = None
    close_stage: str = "open"  # open, in_progress, review, certified, closed


class AccountReconciliationProcess(Process):
    """Account reconciliation process."""

    label: str = "Account Reconciliation Process"
    process_type: str = "account_reconciliation"
    account_id: str
    reconciliation_method: str | None = None
    balance_source: str | None = None
    balance: float | None = None
    cleared_amount: float | None = None
    outstanding_items: list[dict] = Field(default_factory=list)
    reviewed_by: str | None = None
    review_completed_at: datetime | None = None


class JournalReviewProcess(Process):
    """Journal entry review process."""

    label: str = "Journal Review Process"
    process_type: str = "journal_review"
    journal_entry_id: str | None = None
    review_status: str = "pending"  # pending, approved, rejected, needs_modification
    reviewed_by: str | None = None
    review_comments: str | None = None


class VarianceAnalysisProcess(Process):
    """Variance analysis process."""

    label: str = "Variance Analysis Process"
    process_type: str = "variance_analysis"
    account_id: str | None = None
    prior_period: str | None = None
    current_period: str | None = None
    variance_amount: float | None = None
    variance_percentage: float | None = None
    explanation: str | None = None
    drivers: list[dict] = Field(default_factory=list)


class FinancialReportingProcess(Process):
    """Financial reporting process."""

    label: str = "Financial Reporting Process"
    process_type: str = "financial_reporting"
    report_type: str  # management_report, board_report, regulatory_report
    period_covered: str | None = None
    stakeholders: list[str] = Field(default_factory=list)


class AuditSupportProcess(Process):
    """Audit support process."""

    label: str = "Audit Support Process"
    process_type: str = "audit_support"
    audit_type: str  # internal, external, regulatory
    audit_period: str | None = None
    findings: list[dict] = Field(default_factory=list)


class InformationContentEntity(Entity):
    """BFO Information Content Entity - information-bearing entities."""

    bfo_type: BFOEntityType = BFOEntityType.INFORMATION_CONTENT_ENTITY
    content_type: str  # accounting_policy, checklist, journal_entry, report, approval_record


class AccountingPolicy(InformationContentEntity):
    """An accounting policy document."""

    label: str = "Accounting Policy"
    content_type: str = "accounting_policy"
    policy_code: str
    effective_date: datetime | None = None
    version: str = "1.0"
    applicable_entities: list[str] = Field(default_factory=list)


class CloseChecklist(InformationContentEntity):
    """A close checklist."""

    label: str = "Close Checklist"
    content_type: str = "close_checklist"
    fiscal_period: str
    items: list[dict] = Field(default_factory=list)
    completed_items: int = 0
    total_items: int = 0


class JournalEntry(InformationContentEntity):
    """A journal entry."""

    label: str = "Journal Entry"
    content_type: str = "journal_entry"
    entry_number: str
    entry_date: datetime
    description: str | None = None
    lines: list[dict] = Field(default_factory=list)
    total_debit: float = 0.0
    total_credit: float = 0.0
    status: str = "draft"  # draft, pending_review, approved, posted, reversed
    posted_by: str | None = None
    posted_at: datetime | None = None
    source_system: str | None = None
    source_id: str | None = None


class ReconciliationReport(InformationContentEntity):
    """A reconciliation report."""

    label: str = "Reconciliation Report"
    content_type: str = "reconciliation_report"
    account_id: str
    period: str
    beginning_balance: float = 0.0
    ending_balance: float = 0.0
    cleared_amount: float = 0.0
    outstanding_amount: float = 0.0
    exceptions: list[dict] = Field(default_factory=list)
    attachment_url: str | None = None


class VarianceExplanation(InformationContentEntity):
    """Variance explanation document."""

    label: str = "Variance Explanation"
    content_type: str = "variance_explanation"
    account_id: str
    period: str
    variance_amount: float
    variance_percentage: float
    drivers: list[dict] = Field(default_factory=list)
    narrative: str | None = None


class ApprovalRecord(InformationContentEntity):
    """An approval record."""

    label: str = "Approval Record"
    content_type: str = "approval_record"
    approval_type: str  # reconciliation, journal, report, policy
    resource_type: str  # reconciliation, journal_entry, report
    resource_id: str
    approver_role: str
    approver_id: str | None = None
    decision: str | None = None  # approved, rejected
    decision_date: datetime | None = None
    comments: str | None = None


class AuditEvidence(InformationContentEntity):
    """Audit evidence document."""

    label: str = "Audit Evidence"
    content_type: str = "audit_evidence"
    evidence_type: str  # confirmation, observation, documentation, computation
    source_system: str | None = None
    source_id: str | None = None
    period_covered: str | None = None
    preparer: str | None = None
    reviewer: str | None = None
    attachment_url: str | None = None


class TemporalEntity(Entity):
    """BFO Temporal Entity - entities that exist in time."""

    bfo_type: BFOEntityType = BFOEntityType.TEMPORAL_ENTITY
    start_time: datetime | None = None
    end_time: datetime | None = None
    duration_seconds: int | None = None


class FiscalPeriod(TemporalEntity):
    """A fiscal period."""

    label: str = "Fiscal Period"
    period_type: str = "month"  # month, quarter, year
    fiscal_year: int
    fiscal_period: int  # 1-12 for month, 1-4 for quarter
    start_date: datetime
    end_date: datetime
    status: str = "open"  # open, closed, adjustment
    close_deadline: datetime | None = None
    is_locked: bool = False


class CloseWindow(TemporalEntity):
    """A close window defining when close activities occur."""

    label: str = "Close Window"
    fiscal_period_id: str
    window_type: str  # month_end, quarter_end, year_end
    planned_start: datetime
    planned_end: datetime
    actual_start: datetime | None = None
    actual_end: datetime | None = None
    status: str = "planned"


class TaskDeadline(TemporalEntity):
    """A deadline for a specific task."""

    label: str = "Task Deadline"
    task_id: str
    deadline_type: str  # start, completion, review, approval
    deadline: datetime
    reminder_sent: bool = False
    escalation_triggered: bool = False


class Evidence(BaseModel):
    """Evidence artifact for controls."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    evidence_type: str
    description: str | None = None
    source_system: str | None = None
    source_id: str | None = None
    attachment_url: str | None = None
    prepared_by: str | None = None
    prepared_at: datetime = Field(default_factory=datetime.utcnow)
    reviewed_by: str | None = None
    reviewed_at: datetime | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)

    def is_complete(self) -> bool:
        """Check if evidence is complete."""
        return (
            self.prepared_by is not None
            and self.reviewed_by is not None
            and self.reviewed_at is not None
        )


class Approval(BaseModel):
    """Approval record linking decisions to resources."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    approval_type: str
    resource_type: str
    resource_id: str
    requested_by: str
    requested_at: datetime = Field(default_factory=datetime.utcnow)
    approved_by: str | None = None
    approved_at: datetime | None = None
    rejected_by: str | None = None
    rejected_at: datetime | None = None
    status: str = "pending"  # pending, approved, rejected, needs_modification
    comments: str | None = None
    delegation_allowed: bool = False
    delegation_chain: list[str] = Field(default_factory=list)

    def is_approved(self) -> bool:
        """Check if approval is granted."""
        return self.status == "approved" and self.approved_by is not None
