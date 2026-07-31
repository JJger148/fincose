import { defineSchema, defineTable } from "convex/server";
import { v } from "convex/values";

export default defineSchema({
  // Calendar items for close schedule
  calendarItems: defineTable({
    itemType: v.string(),
    processType: v.string(),
    label: v.string(),
    description: v.optional(v.string()),
    fiscalPeriod: v.string(),
    fiscalYear: v.number(),
    fiscalMonth: v.number(),
    performedByRole: v.string(),
    performedById: v.optional(v.string()),
    reviewedByRole: v.optional(v.string()),
    reviewedById: v.optional(v.string()),
    startTime: v.number(), // timestamp
    dueTime: v.number(),
    completedTime: v.optional(v.number()),
    status: v.string(), // not_started, in_progress, completed, blocked, overdue
    completionPercentage: v.number(),
    ontologyObjects: v.array(v.string()),
    requiredOutputs: v.array(v.string()),
    requiredControls: v.array(v.string()),
    assignedAgent: v.optional(v.string()),
    dependsOn: v.array(v.string()),
    isAtRisk: v.boolean(),
    riskReason: v.optional(v.string()),
    priority: v.number(),
    createdAt: v.number(),
    updatedAt: v.number(),
  }).index("by_period", ["fiscalYear", "fiscalMonth"])
    .index("by_status", ["status"]),

  // Agent activities
  agentActivities: defineTable({
    agentId: v.string(),
    agentType: v.string(),
    activityType: v.string(),
    taskId: v.optional(v.string()),
    taskName: v.optional(v.string()),
    actions: v.array(v.string()),
    ontologyObjects: v.array(v.string()),
    confidence: v.number(),
    humanApprovalRequired: v.boolean(),
    approvalStatus: v.optional(v.string()),
    approvedBy: v.optional(v.string()),
    timestamp: v.number(),
  }).index("by_agent", ["agentId"])
    .index("by_timestamp", ["timestamp"]),

  // Agent metrics
  agentMetrics: defineTable({
    agentId: v.string(),
    periodStart: v.number(),
    periodEnd: v.number(),
    totalExecutions: v.number(),
    successfulExecutions: v.number(),
    failedExecutions: v.number(),
    avgExecutionTimeMs: v.number(),
    avgConfidence: v.number(),
    totalApprovalRequests: v.number(),
    approvalsGranted: v.number(),
  }).index("by_agent", ["agentId"]),

  // Pending approvals
  pendingApprovals: defineTable({
    agentId: v.string(),
    agentType: v.string(),
    taskName: v.string(),
    taskDescription: v.optional(v.string()),
    actions: v.array(v.string()),
    ontologyObjects: v.array(v.string()),
    confidence: v.number(),
    status: v.string(), // pending, approved, denied
    requestedAt: v.number(),
    resolvedBy: v.optional(v.string()),
    resolvedAt: v.optional(v.number()),
    comments: v.optional(v.string()),
  }).index("by_status", ["status"])
    .index("by_agent", ["agentId"]),

  // Audit events
  auditEvents: defineTable({
    eventType: v.string(),
    actorId: v.string(),
    actorRole: v.string(),
    actorType: v.string(),
    action: v.string(),
    resourceType: v.optional(v.string()),
    resourceId: v.optional(v.string()),
    ontologyObjects: v.array(v.string()),
    metadata: v.object({
      process: v.optional(v.string()),
      actionsTaken: v.optional(v.array(v.string())),
      humanApprovalRequired: v.optional(v.boolean()),
    }),
    timestamp: v.number(),
  }).index("by_actor", ["actorId"])
    .index("by_timestamp", ["timestamp"]),

  // Workflow instances
  workflowInstances: defineTable({
    templateId: v.string(),
    templateName: v.string(),
    name: v.string(),
    context: v.object({}),
    status: v.string(), // pending, in_progress, completed, failed
    progress: v.number(),
    startedAt: v.optional(v.number()),
    completedAt: v.optional(v.number()),
    createdBy: v.optional(v.string()),
    createdAt: v.number(),
  }).index("by_status", ["status"]),

  // Workflow tasks
  workflowTasks: defineTable({
    workflowInstanceId: v.id("workflowInstances"),
    templateTaskId: v.string(),
    name: v.string(),
    description: v.optional(v.string()),
    assigneeRole: v.optional(v.string()),
    assigneeId: v.optional(v.string()),
    agentId: v.optional(v.string()),
    status: v.string(), // pending, ready, in_progress, completed, failed
    progress: v.number(),
    plannedStart: v.optional(v.number()),
    plannedEnd: v.optional(v.number()),
    actualStart: v.optional(v.number()),
    actualEnd: v.optional(v.number()),
    requiresApproval: v.boolean(),
    approvedBy: v.optional(v.string()),
    result: v.optional(v.object({})),
    createdAt: v.number(),
  }).index("by_workflow", ["workflowInstanceId"])
    .index("by_status", ["status"]),
});
