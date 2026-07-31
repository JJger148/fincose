import { v } from "convex/values";
import { query, mutation } from "./_generated/server";

// Get governance report
export const getReport = query({
  args: {
    agentId: v.optional(v.string()),
    startTime: v.optional(v.number()),
    endTime: v.optional(v.number()),
  },
  handler: async (ctx, args) => {
    let activities = await ctx.db.query("agentActivities").collect();

    if (args.agentId) {
      activities = activities.filter((a) => a.agentId === args.agentId);
    }
    if (args.startTime) {
      activities = activities.filter((a) => a.timestamp >= args.startTime!);
    }
    if (args.endTime) {
      activities = activities.filter((a) => a.timestamp <= args.endTime!);
    }

    const totalEvents = activities.length;
    const approvalRequests = activities.filter((a) => a.humanApprovalRequired).length;
    const approvalsGranted = activities.filter((a) => a.approvalStatus === "approved").length;
    const approvalsDenied = activities.filter((a) => a.approvalStatus === "denied").length;

    const eventsByType: Record<string, number> = {};
    for (const activity of activities) {
      eventsByType[activity.activityType] = (eventsByType[activity.activityType] || 0) + 1;
    }

    return {
      report_period: {
        start: args.startTime ? new Date(args.startTime).toISOString() : null,
        end: args.endTime ? new Date(args.endTime).toISOString() : null,
      },
      summary: {
        total_events: totalEvents,
        approval_requests: approvalRequests,
        approvals_granted: approvalsGranted,
        approvals_denied: approvalsDenied,
        approval_rate: approvalRequests > 0 ? approvalsGranted / approvalRequests : 0,
        policy_violations: 0,
      },
      events_by_type: eventsByType,
    };
  },
});

// Get pending approvals
export const getPendingApprovals = query({
  args: {},
  handler: async (ctx) => {
    const approvals = await ctx.db
      .query("pendingApprovals")
      .withIndex("by_status", (q) => q.eq("status", "pending"))
      .collect();

    return { approvals };
  },
});

// Approve an activity
export const approve = mutation({
  args: {
    activityId: v.id("pendingApprovals"),
    approvedBy: v.string(),
    comments: v.optional(v.string()),
  },
  handler: async (ctx, args) => {
    const now = Date.now();
    await ctx.db.patch(args.activityId, {
      status: "approved",
      resolvedBy: args.approvedBy,
      resolvedAt: now,
      comments: args.comments,
    });
    return { status: "approved" };
  },
});

// Deny an activity
export const deny = mutation({
  args: {
    activityId: v.id("pendingApprovals"),
    deniedBy: v.string(),
    reason: v.optional(v.string()),
  },
  handler: async (ctx, args) => {
    const now = Date.now();
    await ctx.db.patch(args.activityId, {
      status: "denied",
      resolvedBy: args.deniedBy,
      resolvedAt: now,
      comments: args.reason,
    });
    return { status: "denied" };
  },
});
