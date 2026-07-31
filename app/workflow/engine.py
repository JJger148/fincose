"""Workflow Engine - Process Execution Engine."""

from datetime import datetime, timedelta
from typing import Any, Callable

from app.workflow.models import (
    WorkflowTemplate,
    WorkflowInstance,
    WorkflowTask,
    TaskStatus,
    EscalationRule,
    WorkflowEvent,
)
from app.core.audit import audit_logger, AuditEventType


class WorkflowEngine:
    """Engine for executing workflow processes."""

    def __init__(self):
        self._templates: dict[str, WorkflowTemplate] = {}
        self._instances: dict[str, WorkflowInstance] = {}
        self._escalation_rules: list[EscalationRule] = []
        self._task_handlers: dict[str, Callable] = {}

    def register_template(self, template: WorkflowTemplate) -> WorkflowTemplate:
        """Register a workflow template."""
        self._templates[template.id] = template
        return template

    def register_escalation_rule(self, rule: EscalationRule) -> EscalationRule:
        """Register an escalation rule."""
        self._escalation_rules.append(rule)
        return rule

    def register_task_handler(self, task_type: str, handler: Callable) -> None:
        """Register a handler for a task type."""
        self._task_handlers[task_type] = handler

    def create_instance(
        self,
        template_id: str,
        name: str,
        context: dict[str, Any],
        created_by: str | None = None,
    ) -> WorkflowInstance | None:
        """Create a new workflow instance from a template."""
        template = self._templates.get(template_id)
        if not template:
            return None

        # Create instance
        instance = WorkflowInstance(
            template_id=template.id,
            template_name=template.name,
            name=name,
            context=context,
            created_by=created_by,
            status=TaskStatus.PENDING,
        )

        # Create tasks from template
        for task_def in template.tasks:
            task = WorkflowTask(
                workflow_instance_id=instance.id,
                template_task_id=task_def.get("id", ""),
                name=task_def.get("name", ""),
                description=task_def.get("description"),
                assignee_role=task_def.get("assignee_role") or template.default_assignee,
                agent_id=task_def.get("agent_id"),
                requires_approval=task_def.get("requires_approval", False),
                approval_role=task_def.get("approval_role"),
                timeout_hours=task_def.get("timeout_hours", template.default_timeout_hours),
                priority=task_def.get("priority", "normal"),
                tags=task_def.get("tags", []),
                depends_on=task_def.get("depends_on", []),
            )
            instance.tasks.append(task)

        # Set up dependencies
        for dep in template.dependencies:
            source_id = dep.get("source")
            target_id = dep.get("target")
            if source_id and target_id:
                for task in instance.tasks:
                    if task.template_task_id == target_id:
                        task.blocked_by.append(source_id)

        # Mark initial ready tasks
        self._update_task_states(instance)

        self._instances[instance.id] = instance

        audit_logger.log(
            event_type=AuditEventType.PROCESS_STARTED,
            actor_id=created_by or "system",
            actor_role="system",
            action=f"Started workflow: {name}",
            resource_type="workflow_instance",
            resource_id=instance.id,
            metadata={"template_id": template_id, "context": context},
        )

        return instance

    def _update_task_states(self, instance: WorkflowInstance) -> None:
        """Update task states based on dependencies."""
        for task in instance.tasks:
            if task.status not in (TaskStatus.PENDING, TaskStatus.READY):
                continue

            # Check if all blockers are completed
            if task.blocked_by:
                all_blockers_done = True
                for blocker_id in task.blocked_by:
                    blocker_task = next(
                        (t for t in instance.tasks if t.template_task_id == blocker_id),
                        None,
                    )
                    if blocker_task and blocker_task.status != TaskStatus.COMPLETED:
                        all_blockers_done = False
                        break

                if all_blockers_done:
                    task.status = TaskStatus.READY
                else:
                    task.status = TaskStatus.PENDING
            else:
                task.status = TaskStatus.READY

    def start_instance(self, instance_id: str, started_by: str) -> WorkflowInstance | None:
        """Start a workflow instance."""
        instance = self._instances.get(instance_id)
        if not instance:
            return None

        instance.status = TaskStatus.IN_PROGRESS
        instance.started_at = datetime.utcnow()
        instance.updated_at = datetime.utcnow()

        self._log_event(instance.id, None, "workflow_started", started_by)

        return instance

    def start_task(
        self,
        instance_id: str,
        task_id: str,
        started_by: str,
    ) -> WorkflowTask | None:
        """Start a specific task in a workflow."""
        instance = self._instances.get(instance_id)
        if not instance:
            return None

        task = next((t for t in instance.tasks if t.id == task_id), None)
        if not task:
            return None

        if task.status != TaskStatus.READY:
            return None

        task.status = TaskStatus.IN_PROGRESS
        task.actual_start = datetime.utcnow()
        task.updated_at = datetime.utcnow()

        self._log_event(instance_id, task_id, "task_started", started_by)

        instance.updated_at = datetime.utcnow()
        self._update_progress(instance)

        return task

    def complete_task(
        self,
        instance_id: str,
        task_id: str,
        completed_by: str,
        result: dict[str, Any] | None = None,
        requires_approval: bool = False,
    ) -> WorkflowTask | None:
        """Complete a task."""
        instance = self._instances.get(instance_id)
        if not instance:
            return None

        task = next((t for t in instance.tasks if t.id == task_id), None)
        if not task:
            return None

        task.result = result
        task.actual_end = datetime.utcnow()
        task.completed_at = datetime.utcnow()
        task.updated_at = datetime.utcnow()

        if requires_approval and task.requires_approval:
            task.status = TaskStatus.WAITING_APPROVAL
            self._log_event(instance_id, task_id, "task_waiting_approval", completed_by)
        else:
            task.status = TaskStatus.COMPLETED
            self._log_event(instance_id, task_id, "task_completed", completed_by)

        # Update dependent tasks
        self._update_task_states(instance)

        instance.updated_at = datetime.utcnow()
        self._update_progress(instance)
        self._check_workflow_completion(instance)

        return task

    def approve_task(
        self,
        instance_id: str,
        task_id: str,
        approved_by: str,
        comments: str | None = None,
    ) -> WorkflowTask | None:
        """Approve a task."""
        instance = self._instances.get(instance_id)
        if not instance:
            return None

        task = next((t for t in instance.tasks if t.id == task_id), None)
        if not task or task.status != TaskStatus.WAITING_APPROVAL:
            return None

        task.status = TaskStatus.COMPLETED
        task.approved_by = approved_by
        task.approved_at = datetime.utcnow()
        task.approval_comments = comments
        task.updated_at = datetime.utcnow()

        self._log_event(instance_id, task_id, "task_approved", approved_by)

        # Update dependent tasks
        self._update_task_states(instance)

        instance.updated_at = datetime.utcnow()
        self._update_progress(instance)
        self._check_workflow_completion(instance)

        return task

    def fail_task(
        self,
        instance_id: str,
        task_id: str,
        failed_by: str,
        error: str,
    ) -> WorkflowTask | None:
        """Mark a task as failed."""
        instance = self._instances.get(instance_id)
        if not instance:
            return None

        task = next((t for t in instance.tasks if t.id == task_id), None)
        if not task:
            return None

        task.status = TaskStatus.FAILED
        task.error = error
        task.updated_at = datetime.utcnow()

        self._log_event(
            instance_id,
            task_id,
            "task_failed",
            failed_by,
            {"error": error},
        )

        # Check escalation rules
        self._handle_task_escalation(task, instance)

        instance.updated_at = datetime.utcnow()
        self._update_progress(instance)

        return task

    def skip_task(
        self,
        instance_id: str,
        task_id: str,
        skipped_by: str,
        reason: str | None = None,
    ) -> WorkflowTask | None:
        """Skip a task."""
        instance = self._instances.get(instance_id)
        if not instance:
            return None

        task = next((t for t in instance.tasks if t.id == task_id), None)
        if not task:
            return None

        task.status = TaskStatus.SKIPPED
        task.updated_at = datetime.utcnow()

        self._log_event(
            instance_id,
            task_id,
            "task_skipped",
            skipped_by,
            {"reason": reason},
        )

        # Update dependent tasks
        self._update_task_states(instance)

        instance.updated_at = datetime.utcnow()
        self._update_progress(instance)

        return task

    def _update_progress(self, instance: WorkflowInstance) -> None:
        """Update workflow instance progress."""
        if not instance.tasks:
            instance.progress = 0.0
            return

        total = len(instance.tasks)
        completed = sum(
            1 for t in instance.tasks if t.status in (TaskStatus.COMPLETED, TaskStatus.SKIPPED)
        )
        in_progress = sum(1 for t in instance.tasks if t.status == TaskStatus.IN_PROGRESS)

        instance.progress = (completed / total) * 100

        if in_progress > 0:
            in_progress_weight = 0.5
            instance.progress = ((completed + in_progress * in_progress_weight) / total) * 100

    def _check_workflow_completion(self, instance: WorkflowInstance) -> None:
        """Check if workflow is complete."""
        non_terminal = [
            t for t in instance.tasks
            if t.status not in (TaskStatus.COMPLETED, TaskStatus.SKIPPED, TaskStatus.CANCELLED)
        ]

        if not non_terminal:
            instance.status = TaskStatus.COMPLETED
            instance.completed_at = datetime.utcnow()

            audit_logger.log(
                event_type=AuditEventType.PROCESS_COMPLETED,
                actor_id="system",
                actor_role="system",
                action=f"Completed workflow: {instance.name}",
                resource_type="workflow_instance",
                resource_id=instance.id,
            )

    def _handle_task_escalation(self, task: WorkflowTask, instance: WorkflowInstance) -> None:
        """Handle task escalation based on rules."""
        for rule in self._escalation_rules:
            if not rule.is_active:
                continue

            should_escalate = False

            if rule.trigger_type == "failed":
                should_escalate = True
            elif rule.trigger_type == "overdue" and task.is_overdue():
                should_escalate = True

            if rule.task_tags and not any(tag in task.tags for tag in rule.task_tags):
                continue

            if should_escalate:
                instance.escalation_count += 1
                instance.escalated_at = datetime.utcnow()

                audit_logger.log(
                    event_type=AuditEventType.ENTITY_UPDATED,
                    actor_id="system",
                    actor_role="system",
                    action=f"Workflow escalated: {rule.name}",
                    resource_type="workflow_instance",
                    resource_id=instance.id,
                    metadata={
                        "task_id": task.id,
                        "rule_id": rule.id,
                        "escalation_count": instance.escalation_count,
                    },
                )

    def _log_event(
        self,
        instance_id: str,
        task_id: str | None,
        event_type: str,
        actor_id: str,
        data: dict[str, Any] | None = None,
    ) -> None:
        """Log a workflow event."""
        audit_logger.log(
            event_type=AuditEventType.ENTITY_UPDATED,
            actor_id=actor_id,
            actor_role="user",
            action=f"Workflow event: {event_type}",
            resource_type="workflow_task" if task_id else "workflow_instance",
            resource_id=task_id or instance_id,
            metadata={"workflow_instance_id": instance_id, "event_type": event_type, **(data or {})},
        )

    def get_instance(self, instance_id: str) -> WorkflowInstance | None:
        """Get a workflow instance by ID."""
        return self._instances.get(instance_id)

    def get_ready_tasks(self, assignee_id: str | None = None, role: str | None = None) -> list[WorkflowTask]:
        """Get all ready tasks for assignment."""
        ready_tasks = []

        for instance in self._instances.values():
            for task in instance.tasks:
                if task.status != TaskStatus.READY:
                    continue

                if assignee_id and task.assignee_id == assignee_id:
                    ready_tasks.append(task)
                elif role and task.assignee_role == role:
                    ready_tasks.append(task)

        return ready_tasks

    def get_overdue_tasks(self) -> list[tuple[WorkflowTask, WorkflowInstance]]:
        """Get all overdue tasks."""
        overdue = []

        for instance in self._instances.values():
            for task in instance.tasks:
                if task.is_overdue():
                    overdue.append((task, instance))

        return overdue


# Global workflow engine instance
workflow_engine = WorkflowEngine()
