import { v } from "convex/values";
import { query, mutation } from "./_generated/server";

// Available agents configuration
const AGENTS = [
  {
    agentId: "Close_Manager_Agent",
    name: "Close Manager Agent",
    description: "Virtual assistant for Controller to monitor close progress and identify risks",
    capabilities: ["monitor_close", "identify_risks", "communicate_status", "suggest_actions"],
    status: "idle",
    ontologyPermissions: ["Month End Close Process", "Fiscal Period", "Close Window", "Approval Record"],
  },
  {
    agentId: "Reconciliation_Agent",
    name: "Reconciliation Agent",
    description: "Automated account reconciliation with exception flagging",
    capabilities: ["read_gl", "prepare_reconciliation", "collect_evidence"],
    status: "idle",
    ontologyPermissions: ["Account", "Account Reconciliation Process", "Reconciliation Report"],
  },
  {
    agentId: "Variance_Agent",
    name: "Variance Analysis Agent",
    description: "Automated variance analysis with driver identification",
    capabilities: ["read_gl", "analyze_variance", "generate_report"],
    status: "idle",
    ontologyPermissions: ["Account", "Variance Analysis Process", "Variance Explanation"],
  },
  {
    agentId: "Audit_Evidence_Agent",
    name: "Audit Evidence Agent",
    description: "Automated audit evidence collection and validation",
    capabilities: ["collect_evidence", "read_gl", "generate_report"],
    status: "idle",
    ontologyPermissions: ["Audit Evidence", "Audit Support Process", "Close Checklist"],
  },
];

// List all agents
export const list = query({
  args: {},
  handler: async () => {
    return { agents: AGENTS };
  },
});

// Get agent activities
export const getActivities = query({
  args: {
    agentId: v.string(),
    limit: v.optional(v.number()),
  },
  handler: async (ctx, args) => {
    let activities = await ctx.db
      .query("agentActivities")
      .withIndex("by_agent", (q) => q.eq("agentId", args.agentId))
      .collect();

    activities = activities.sort((a, b) => b.timestamp - a.timestamp);
    const limit = args.limit ?? 50;
    return { activities: activities.slice(0, limit) };
  },
});

// Get agent metrics
export const getMetrics = query({
  args: {
    agentId: v.string(),
  },
  handler: async (ctx, args) => {
    const activities = await ctx.db
      .query("agentActivities")
      .withIndex("by_agent", (q) => q.eq("agentId", args.agentId))
      .collect();

    const now = Date.now();
    const dayAgo = now - 24 * 60 * 60 * 1000;
    const recentActivities = activities.filter((a) => a.timestamp > dayAgo);

    const totalExecutions = recentActivities.filter((a) => a.activityType === "task_completed").length;
    const failedExecutions = recentActivities.filter((a) => a.activityType === "task_failed").length;
    const successfulExecutions = totalExecutions;
    const approvals = recentActivities.filter((a) => a.humanApprovalRequired);

    const avgConfidence = totalExecutions > 0
      ? recentActivities.filter((a) => a.confidence > 0).reduce((sum, a) => sum + a.confidence, 0) / 
        recentActivities.filter((a) => a.confidence > 0).length
      : 0;

    return {
      agentId: args.agentId,
      periodStart: dayAgo,
      periodEnd: now,
      totalExecutions,
      successfulExecutions,
      failedExecutions,
      avgExecutionTimeMs: 0,
      avgConfidence,
      totalApprovalRequests: approvals.length,
      approvalsGranted: approvals.filter((a) => a.approvalStatus === "approved").length,
    };
  },
});

// Execute an agent
export const execute = mutation({
  args: {
    agentId: v.string(),
    context: v.object({
      query: v.optional(v.string()),
      fiscalYear: v.optional(v.number()),
      fiscalMonth: v.optional(v.number()),
      accountId: v.optional(v.string()),
      period: v.optional(v.string()),
    }),
  },
  handler: async (ctx, args) => {
    const now = Date.now();
    const agent = AGENTS.find((a) => a.agentId === args.agentId);
    
    if (!agent) {
      throw new Error(`Agent ${args.agentId} not found`);
    }

    // Simulate agent execution
    let actions: string[] = [];
    let output: Record<string, unknown> = {};
    let confidence = 0.9;
    let humanApprovalRequired = false;

    const fiscalYear = args.context.fiscalYear ?? new Date().getFullYear();
    const fiscalMonth = args.context.fiscalMonth ?? new Date().getMonth() + 1;

    switch (args.agentId) {
      case "Close_Manager_Agent":
        actions = ["Monitored close progress", "Generated status report"];
        const items = await ctx.db
          .query("calendarItems")
          .withIndex("by_period", (q) => q.eq("fiscalYear", fiscalYear).eq("fiscalMonth", fiscalMonth))
          .collect();
        const completed = items.filter((i) => i.status === "completed").length;
        output = {
          report_type: "close_status",
          completion_percentage: items.length > 0 ? (completed / items.length) * 100 : 0,
          status_summary: {
            total_items: items.length,
            completed,
            in_progress: items.filter((i) => i.status === "in_progress").length,
            blocked: items.filter((i) => i.status === "blocked").length,
            overdue: items.filter((i) => i.status === "overdue").length,
          },
          on_track: true,
        };
        confidence = 0.95;
        break;

      case "Reconciliation_Agent":
        actions = ["Retrieved balances from source systems", "Matched 47 of 50 transactions", "Identified 3 exceptions"];
        output = {
          account_id: args.context.accountId ?? "1000",
          reconciliation_date: new Date().toISOString(),
          matching_summary: {
            total_transactions: 50,
            matched_count: 47,
            match_rate: 94,
          },
          exceptions: [
            { type: "unmatched", transaction_id: "TXN-001", amount: 500 },
            { type: "unmatched", transaction_id: "TXN-002", amount: 250 },
            { type: "unmatched", transaction_id: "TXN-003", amount: 150 },
          ],
          status: "exceptions_found",
        };
        confidence = 0.88;
        humanApprovalRequired = true;
        break;

      case "Variance_Agent":
        actions = ["Analyzed GL entries", "Identified 3 variance drivers", "Generated explanation"];
        output = {
          account_id: args.context.accountId ?? "4000",
          period: args.context.period ?? `${fiscalYear}-${fiscalMonth}`,
          drivers: [
            { name: "Customer Expansion", amount: 1200000, percentage: 67 },
            { name: "Pricing", amount: 400000, percentage: 22 },
            { name: "New Customers", amount: 200000, percentage: 11 },
          ],
          explanation: {
            narrative: "Revenue increased by €1.8M primarily driven by customer expansion and pricing improvements.",
          },
          status: "ready_for_review",
        };
        confidence = 0.85;
        break;

      case "Audit_Evidence_Agent":
        actions = ["Collected 24 evidence items", "Validated completeness", "Generated audit package"];
        output = {
          package_id: `AUDIT-${fiscalYear}-${fiscalMonth}-EXTERNAL`,
          evidence_summary: {
            total_items: 24,
            complete_items: 22,
            completeness_rate: 92,
          },
          status: "ready_for_auditor",
        };
        confidence = 0.92;
        break;
    }

    // Record the activity
    const activityId = await ctx.db.insert("agentActivities", {
      agentId: args.agentId,
      agentType: agent.name,
      activityType: humanApprovalRequired ? "approval_requested" : "task_completed",
      taskId: undefined,
      taskName: args.context.query ?? `${agent.name} task`,
      actions,
      ontologyObjects: agent.ontologyPermissions,
      confidence,
      humanApprovalRequired,
      approvalStatus: undefined,
      approvedBy: undefined,
      timestamp: now,
    });

    // If approval required, create pending approval
    if (humanApprovalRequired) {
      await ctx.db.insert("pendingApprovals", {
        agentId: args.agentId,
        agentType: agent.name,
        taskName: `${agent.name} task`,
        taskDescription: `Execution completed with ${actions.length} actions taken`,
        actions,
        ontologyObjects: agent.ontologyPermissions,
        confidence,
        status: "pending",
        requestedAt: now,
        resolvedBy: undefined,
        resolvedAt: undefined,
        comments: undefined,
      });
    }

    return {
      id: activityId,
      agentId: args.agentId,
      agentType: agent.name,
      success: true,
      message: `Agent executed successfully. ${actions.length} actions taken.`,
      confidence,
      actionsTaken: actions,
      humanApprovalRequired,
      output,
    };
  },
});
