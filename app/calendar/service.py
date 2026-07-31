"""Calendar Service - Manages semantic close calendar operations."""

from datetime import datetime, timedelta
from typing import Any

from app.calendar.models import (
    CalendarItem,
    CalendarItemType,
    CalendarDependency,
    CloseStatus,
    CloseProgress,
)
from app.core.audit import audit_logger, AuditEventType


class CalendarService:
    """Service for managing the semantic close calendar."""

    def __init__(self):
        self._items: dict[str, CalendarItem] = {}
        self._dependencies: dict[str, CalendarDependency] = {}

    def create_calendar_item(
        self,
        item_type: CalendarItemType,
        process_type: str,
        label: str,
        fiscal_period: str,
        fiscal_year: int,
        fiscal_month: int,
        performed_by_role: str,
        start_time: datetime,
        due_time: datetime,
        reviewed_by_role: str | None = None,
        required_outputs: list[str] | None = None,
        required_controls: list[str] | None = None,
        assigned_agent: str | None = None,
        depends_on: list[str] | None = None,
        priority: int = 1,
        tags: list[str] | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> CalendarItem:
        """Create a new calendar item."""
        item = CalendarItem(
            item_type=item_type,
            process_type=process_type,
            label=label,
            fiscal_period=fiscal_period,
            fiscal_year=fiscal_year,
            fiscal_month=fiscal_month,
            performed_by_role=performed_by_role,
            start_time=start_time,
            due_time=due_time,
            reviewed_by_role=reviewed_by_role,
            required_outputs=required_outputs or [],
            required_controls=required_controls or [],
            assigned_agent=assigned_agent,
            depends_on=depends_on or [],
            priority=priority,
            tags=tags or [],
            metadata=metadata or {},
        )
        self._items[item.id] = item

        # Create dependencies
        for dep_id in item.depends_on:
            self._dependencies[item.id] = CalendarDependency(
                source_item_id=dep_id,
                target_item_id=item.id,
            )

        audit_logger.log(
            event_type=AuditEventType.ENTITY_CREATED,
            actor_id="system",
            actor_role="system",
            action=f"Created calendar item: {label}",
            resource_type="calendar_item",
            resource_id=item.id,
            metadata={"item_type": item_type, "fiscal_period": fiscal_period},
        )

        return item

    def get_item(self, item_id: str) -> CalendarItem | None:
        """Get a calendar item by ID."""
        return self._items.get(item_id)

    def get_items_for_period(
        self,
        fiscal_year: int,
        fiscal_month: int,
        item_type: CalendarItemType | None = None,
        status: CloseStatus | None = None,
    ) -> list[CalendarItem]:
        """Get all calendar items for a fiscal period."""
        items = [
            item
            for item in self._items.values()
            if item.fiscal_year == fiscal_year and item.fiscal_month == fiscal_month
        ]

        if item_type:
            items = [i for i in items if i.item_type == item_type]
        if status:
            items = [i for i in items if i.status == status]

        return sorted(items, key=lambda x: (x.priority, x.due_time))

    def update_item_status(
        self,
        item_id: str,
        status: CloseStatus,
        completion_percentage: float | None = None,
        completed_time: datetime | None = None,
        updated_by: str = "system",
    ) -> CalendarItem | None:
        """Update the status of a calendar item."""
        item = self._items.get(item_id)
        if not item:
            return None

        old_status = item.status
        item.status = status
        item.updated_at = datetime.utcnow()

        if completion_percentage is not None:
            item.completion_percentage = completion_percentage

        if status == CloseStatus.COMPLETED and completed_time:
            item.completed_time = completed_time
        elif status == CloseStatus.COMPLETED and not item.completed_time:
            item.completed_time = datetime.utcnow()

        # Check if completion unblocks dependent items
        if status == CloseStatus.COMPLETED:
            self._unblock_dependents(item_id)

        audit_logger.log(
            event_type=AuditEventType.ENTITY_UPDATED,
            actor_id=updated_by,
            actor_role="user",
            action=f"Updated calendar item status: {item.label} ({old_status} -> {status})",
            resource_type="calendar_item",
            resource_id=item_id,
            metadata={"old_status": old_status, "new_status": status},
        )

        return item

    def _unblock_dependents(self, completed_item_id: str) -> None:
        """Unblock items that depend on the completed item."""
        for item in self._items.values():
            if completed_item_id in item.depends_on and item.status == CloseStatus.BLOCKED:
                # Check if all dependencies are now complete
                all_deps_complete = all(
                    self._items.get(dep_id) and self._items[dep_id].status == CloseStatus.COMPLETED
                    for dep_id in item.depends_on
                )
                if all_deps_complete:
                    item.status = CloseStatus.NOT_STARTED

    def mark_item_at_risk(
        self,
        item_id: str,
        risk_reason: str,
        escalation_level: int = 1,
    ) -> CalendarItem | None:
        """Mark an item as at risk."""
        item = self._items.get(item_id)
        if not item:
            return None

        item.is_at_risk = True
        item.risk_reason = risk_reason
        item.escalation_level = max(item.escalation_level, escalation_level)
        item.updated_at = datetime.utcnow()

        audit_logger.log(
            event_type=AuditEventType.ENTITY_UPDATED,
            actor_id="system",
            actor_role="system",
            action=f"Calendar item marked at risk: {item.label}",
            resource_type="calendar_item",
            resource_id=item_id,
            metadata={"risk_reason": risk_reason, "escalation_level": escalation_level},
        )

        return item

    def get_close_progress(
        self,
        fiscal_year: int,
        fiscal_month: int,
    ) -> CloseProgress:
        """Get aggregated close progress for a fiscal period."""
        items = self.get_items_for_period(fiscal_year, fiscal_month)

        total_items = len(items)
        completed_items = len([i for i in items if i.status == CloseStatus.COMPLETED])
        in_progress_items = len([i for i in items if i.status == CloseStatus.IN_PROGRESS])
        blocked_items = len([i for i in items if i.status == CloseStatus.BLOCKED])
        overdue_items = len([i for i in items if i.is_overdue()])

        completion_percentage = (completed_items / total_items * 100) if total_items > 0 else 0.0

        # Calculate on-track status
        now = datetime.utcnow()
        on_track = True
        for item in items:
            if item.status != CloseStatus.COMPLETED and item.due_time < now:
                on_track = False
                break

        # Get at-risk items
        at_risk_items = [
            {
                "id": i.id,
                "label": i.label,
                "status": i.status,
                "days_overdue": -i.days_remaining() if i.days_remaining() < 0 else 0,
                "risk_reason": i.risk_reason,
            }
            for i in items
            if i.is_at_risk
        ]

        # Items by type
        items_by_type: dict[str, dict] = {}
        for item in items:
            type_key = item.item_type.value
            if type_key not in items_by_type:
                items_by_type[type_key] = {"total": 0, "completed": 0, "in_progress": 0}
            items_by_type[type_key]["total"] += 1
            if item.status == CloseStatus.COMPLETED:
                items_by_type[type_key]["completed"] += 1
            elif item.status == CloseStatus.IN_PROGRESS:
                items_by_type[type_key]["in_progress"] += 1

        # Items by owner
        items_by_owner: dict[str, dict] = {}
        for item in items:
            owner = item.performed_by_role
            if owner not in items_by_owner:
                items_by_owner[owner] = {"total": 0, "completed": 0, "in_progress": 0}
            items_by_owner[owner]["total"] += 1
            if item.status == CloseStatus.COMPLETED:
                items_by_owner[owner]["completed"] += 1
            elif item.status == CloseStatus.IN_PROGRESS:
                items_by_owner[owner]["in_progress"] += 1

        return CloseProgress(
            fiscal_period=f"{items[0].fiscal_period}" if items else f"{fiscal_year}-{fiscal_month:02d}",
            fiscal_year=fiscal_year,
            fiscal_month=fiscal_month,
            total_items=total_items,
            completed_items=completed_items,
            in_progress_items=in_progress_items,
            blocked_items=blocked_items,
            overdue_items=overdue_items,
            completion_percentage=completion_percentage,
            on_track=on_track,
            at_risk_items=at_risk_items,
            items_by_type=items_by_type,
            items_by_owner=items_by_owner,
        )

    def create_monthly_close_schedule(
        self,
        fiscal_year: int,
        fiscal_month: int,
        start_date: datetime,
    ) -> list[CalendarItem]:
        """Create a standard monthly close schedule."""
        items = []
        fiscal_period = f"{fiscal_year}-{fiscal_month:02d}"

        # Day 0: Close Period
        items.append(
            self.create_calendar_item(
                item_type=CalendarItemType.PERIOD_CLOSE,
                process_type="Period Close",
                label=f"Close {fiscal_period}",
                fiscal_period=fiscal_period,
                fiscal_year=fiscal_year,
                fiscal_month=fiscal_month,
                performed_by_role="System",
                start_time=start_date,
                due_time=start_date + timedelta(hours=1),
                priority=1,
                tags=["system", "automation"],
            )
        )

        # Day 1: AP Cutoff
        ap_cutoff = self.create_calendar_item(
            item_type=CalendarItemType.JOURNAL_ENTRY,
            process_type="AP Cutoff",
            label=f"AP Cutoff - {fiscal_period}",
            fiscal_period=fiscal_period,
            fiscal_year=fiscal_year,
            fiscal_month=fiscal_month,
            performed_by_role="AP Accountant",
            start_time=start_date + timedelta(days=1),
            due_time=start_date + timedelta(days=1, hours=4),
            reviewed_by_role="Accounting Manager",
            priority=2,
            tags=["ap", "cutoff"],
        )
        items.append(ap_cutoff)

        # Day 2: Cash Reconciliation
        cash_rec = self.create_calendar_item(
            item_type=CalendarItemType.RECONCILIATION,
            process_type="Cash Reconciliation",
            label=f"Cash Reconciliation - {fiscal_period}",
            fiscal_period=fiscal_period,
            fiscal_year=fiscal_year,
            fiscal_month=fiscal_month,
            performed_by_role="Treasury Accountant",
            start_time=start_date + timedelta(days=2),
            due_time=start_date + timedelta(days=2, hours=6),
            reviewed_by_role="Controller",
            required_outputs=["Bank Reconciliation Report"],
            required_controls=["Independent Review"],
            assigned_agent="Reconciliation_Agent",
            depends_on=[ap_cutoff.id],
            priority=3,
            tags=["reconciliation", "cash", "bank"],
        )
        items.append(cash_rec)

        # Day 3: Accrual Review
        accrual_review = self.create_calendar_item(
            item_type=CalendarItemType.RECONCILIATION,
            process_type="Accrual Review",
            label=f"Accrual Review - {fiscal_period}",
            fiscal_period=fiscal_period,
            fiscal_year=fiscal_year,
            fiscal_month=fiscal_month,
            performed_by_role="Accountant",
            start_time=start_date + timedelta(days=3),
            due_time=start_date + timedelta(days=3, hours=6),
            reviewed_by_role="Accounting Manager",
            required_outputs=["Accrual Reconciliation"],
            required_controls=["Manager Review"],
            depends_on=[cash_rec.id],
            priority=3,
            tags=["accruals", "review"],
        )
        items.append(accrual_review)

        # Day 4: Variance Analysis
        variance_analysis = self.create_calendar_item(
            item_type=CalendarItemType.VARIANCE_REVIEW,
            process_type="Variance Analysis",
            label=f"Variance Analysis - {fiscal_period}",
            fiscal_period=fiscal_period,
            fiscal_year=fiscal_year,
            fiscal_month=fiscal_month,
            performed_by_role="Financial Analyst",
            start_time=start_date + timedelta(days=4),
            due_time=start_date + timedelta(days=4, hours=8),
            reviewed_by_role="Controller",
            required_outputs=["Variance Report", "Explanation of Key Variances"],
            assigned_agent="Variance_Agent",
            depends_on=[accrual_review.id],
            priority=4,
            tags=["variance", "analysis"],
        )
        items.append(variance_analysis)

        # Day 5: Controller Review
        controller_review = self.create_calendar_item(
            item_type=CalendarItemType.APPROVAL,
            process_type="Controller Review",
            label=f"Controller Review - {fiscal_period}",
            fiscal_period=fiscal_period,
            fiscal_year=fiscal_year,
            fiscal_month=fiscal_month,
            performed_by_role="Controller",
            start_time=start_date + timedelta(days=5),
            due_time=start_date + timedelta(days=5, hours=4),
            reviewed_by_role="CFO",
            required_outputs=["Signed Financial Statements"],
            required_controls=["CFO Approval"],
            depends_on=[variance_analysis.id],
            priority=5,
            tags=["review", "approval"],
        )
        items.append(controller_review)

        # Day 6: Close Certification
        close_cert = self.create_calendar_item(
            item_type=CalendarItemType.PERIOD_CLOSE,
            process_type="Close Certification",
            label=f"Close Certification - {fiscal_period}",
            fiscal_period=fiscal_period,
            fiscal_year=fiscal_year,
            fiscal_month=fiscal_month,
            performed_by_role="Controller",
            start_time=start_date + timedelta(days=6),
            due_time=start_date + timedelta(days=6, hours=2),
            reviewed_by_role="CFO",
            required_outputs=["Close Checklist", "Certification Sign-off"],
            required_controls=["CFO Sign-off"],
            depends_on=[controller_review.id],
            priority=6,
            tags=["certification", "close"],
        )
        items.append(close_cert)

        return items


# Global calendar service instance
calendar_service = CalendarService()
