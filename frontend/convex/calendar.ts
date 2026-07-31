import { v } from "convex/values";
import { query, mutation } from "./_generated/server";

// Get calendar items for a fiscal period
export const getItems = query({
  args: {
    fiscalYear: v.number(),
    fiscalMonth: v.number(),
    itemType: v.optional(v.string()),
    status: v.optional(v.string()),
  },
  handler: async (ctx, args) => {
    let items = await ctx.db
      .query("calendarItems")
      .withIndex("by_period", (q) =>
        q.eq("fiscalYear", args.fiscalYear).eq("fiscalMonth", args.fiscalMonth)
      )
      .collect();

    if (args.itemType) {
      items = items.filter((i) => i.itemType === args.itemType);
    }
    if (args.status) {
      items = items.filter((i) => i.status === args.status);
    }

    return items.sort((a, b) => {
      if (a.priority !== b.priority) return a.priority - b.priority;
      return a.dueTime - b.dueTime;
    });
  },
});

// Get close progress for a fiscal period
export const getCloseProgress = query({
  args: {
    fiscalYear: v.number(),
    fiscalMonth: v.number(),
  },
  handler: async (ctx, args) => {
    const items = await ctx.db
      .query("calendarItems")
      .withIndex("by_period", (q) =>
        q.eq("fiscalYear", args.fiscalYear).eq("fiscalMonth", args.fiscalMonth)
      )
      .collect();

    const totalItems = items.length;
    const completedItems = items.filter((i) => i.status === "completed").length;
    const inProgressItems = items.filter((i) => i.status === "in_progress").length;
    const blockedItems = items.filter((i) => i.status === "blocked").length;
    const overdueItems = items.filter((i) => i.status === "overdue").length;
    const now = Date.now();

    const completionPercentage = totalItems > 0 ? (completedItems / totalItems) * 100 : 0;
    const onTrack = !items.some((i) => i.status !== "completed" && i.dueTime < now);

    // Items by type
    const itemsByType: Record<string, { total: number; completed: number; in_progress: number }> = {};
    for (const item of items) {
      if (!itemsByType[item.itemType]) {
        itemsByType[item.itemType] = { total: 0, completed: 0, in_progress: 0 };
      }
      itemsByType[item.itemType].total++;
      if (item.status === "completed") itemsByType[item.itemType].completed++;
      if (item.status === "in_progress") itemsByType[item.itemType].in_progress++;
    }

    // Items by owner
    const itemsByOwner: Record<string, { total: number; completed: number; in_progress: number }> = {};
    for (const item of items) {
      if (!itemsByOwner[item.performedByRole]) {
        itemsByOwner[item.performedByRole] = { total: 0, completed: 0, in_progress: 0 };
      }
      itemsByOwner[item.performedByRole].total++;
      if (item.status === "completed") itemsByOwner[item.performedByRole].completed++;
      if (item.status === "in_progress") itemsByOwner[item.performedByRole].in_progress++;
    }

    // At risk items
    const atRiskItems = items
      .filter((i) => i.isAtRisk)
      .map((i) => ({
        id: i._id,
        label: i.label,
        status: i.status,
        riskReason: i.riskReason,
      }));

    return {
      fiscalPeriod: `${args.fiscalYear}-${String(args.fiscalMonth).padStart(2, "0")}`,
      fiscalYear: args.fiscalYear,
      fiscalMonth: args.fiscalMonth,
      completionPercentage,
      totalItems,
      completedItems,
      inProgressItems,
      blockedItems,
      overdueItems,
      onTrack,
      atRiskItems,
      itemsByType,
      itemsByOwner,
    };
  },
});

// Create a calendar item
export const createItem = mutation({
  args: {
    itemType: v.string(),
    processType: v.string(),
    label: v.string(),
    description: v.optional(v.string()),
    fiscalPeriod: v.string(),
    fiscalYear: v.number(),
    fiscalMonth: v.number(),
    performedByRole: v.string(),
    startTime: v.number(),
    dueTime: v.number(),
    reviewedByRole: v.optional(v.string()),
    requiredOutputs: v.array(v.string()),
    requiredControls: v.array(v.string()),
    assignedAgent: v.optional(v.string()),
    priority: v.number(),
  },
  handler: async (ctx, args) => {
    const now = Date.now();
    const itemId = await ctx.db.insert("calendarItems", {
      ...args,
      performedById: undefined,
      reviewedById: undefined,
      completedTime: undefined,
      status: "not_started",
      completionPercentage: 0,
      ontologyObjects: [],
      dependsOn: [],
      isAtRisk: false,
      riskReason: undefined,
      createdAt: now,
      updatedAt: now,
    });
    return itemId;
  },
});

// Update calendar item status
export const updateStatus = mutation({
  args: {
    itemId: v.id("calendarItems"),
    status: v.string(),
    completionPercentage: v.optional(v.number()),
  },
  handler: async (ctx, args) => {
    const updates: Record<string, unknown> = {
      status: args.status,
      updatedAt: Date.now(),
    };
    if (args.completionPercentage !== undefined) {
      updates.completionPercentage = args.completionPercentage;
    }
    if (args.status === "completed") {
      updates.completedTime = Date.now();
    }
    await ctx.db.patch(args.itemId, updates);
    return args.itemId;
  },
});

// Generate default monthly close schedule
export const generateMonthlySchedule = mutation({
  args: {
    fiscalYear: v.number(),
    fiscalMonth: v.number(),
    startDate: v.number(),
  },
  handler: async (ctx, args) => {
    const { fiscalYear, fiscalMonth, startDate } = args;
    const periodStr = `${fiscalYear}-${String(fiscalMonth).padStart(2, "0")}`;
    const now = Date.now();
    const dayMs = 24 * 60 * 60 * 1000;

    const schedule = [
      { label: `Close ${periodStr}`, itemType: "period_close", processType: "Period Close", performedByRole: "System", priority: 1, startOffset: 0, duration: 1, requiredControls: [] },
      { label: `AP Cutoff - ${periodStr}`, itemType: "journal_entry", processType: "AP Cutoff", performedByRole: "AP Accountant", reviewedByRole: "Accounting Manager", priority: 2, startOffset: 1, duration: 4, requiredControls: [] },
      { label: `AR Cutoff - ${periodStr}`, itemType: "journal_entry", processType: "AR Cutoff", performedByRole: "AR Accountant", reviewedByRole: "Accounting Manager", priority: 2, startOffset: 1, duration: 4, requiredControls: [] },
      { label: `Cash Reconciliation - ${periodStr}`, itemType: "reconciliation", processType: "Cash Reconciliation", performedByRole: "Treasury Accountant", reviewedByRole: "Controller", priority: 3, startOffset: 2, duration: 6, requiredControls: ["Independent Review"], assignedAgent: "Reconciliation_Agent" },
      { label: `Intercompany Reconciliation - ${periodStr}`, itemType: "reconciliation", processType: "Intercompany Reconciliation", performedByRole: "Accountant", reviewedByRole: "Controller", priority: 3, startOffset: 2, duration: 6, requiredControls: ["Manager Review"] },
      { label: `Accrual Review - ${periodStr}`, itemType: "reconciliation", processType: "Accrual Review", performedByRole: "Accountant", reviewedByRole: "Accounting Manager", priority: 3, startOffset: 3, duration: 6, requiredControls: ["Manager Review"] },
      { label: `Variance Analysis - ${periodStr}`, itemType: "variance_review", processType: "Variance Analysis", performedByRole: "Financial Analyst", reviewedByRole: "Controller", priority: 4, startOffset: 4, duration: 8, requiredControls: [], assignedAgent: "Variance_Agent" },
      { label: `Controller Review - ${periodStr}`, itemType: "approval", processType: "Controller Review", performedByRole: "Controller", reviewedByRole: "CFO", priority: 5, startOffset: 5, duration: 4, requiredControls: ["CFO Approval"] },
      { label: `Close Certification - ${periodStr}`, itemType: "period_close", processType: "Close Certification", performedByRole: "Controller", reviewedByRole: "CFO", priority: 6, startOffset: 6, duration: 2, requiredControls: ["CFO Sign-off"] },
    ];

    const itemIds = [];
    for (const item of schedule) {
      const itemId = await ctx.db.insert("calendarItems", {
        itemType: item.itemType,
        processType: item.processType,
        label: item.label,
        description: undefined,
        fiscalPeriod: periodStr,
        fiscalYear,
        fiscalMonth,
        performedByRole: item.performedByRole,
        performedById: undefined,
        reviewedByRole: item.reviewedByRole,
        reviewedById: undefined,
        startTime: startDate + item.startOffset * dayMs,
        dueTime: startDate + (item.startOffset + 1) * dayMs + item.duration * 60 * 60 * 1000,
        completedTime: undefined,
        status: "not_started",
        completionPercentage: 0,
        ontologyObjects: [],
        requiredOutputs: [],
        requiredControls: item.requiredControls,
        assignedAgent: item.assignedAgent,
        dependsOn: [],
        isAtRisk: false,
        riskReason: undefined,
        priority: item.priority,
        createdAt: now,
        updatedAt: now,
      });
      itemIds.push(itemId);
    }

    return itemIds;
  },
});
