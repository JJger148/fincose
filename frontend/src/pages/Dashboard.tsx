import { useState } from 'react'
import { CheckCircle2, Clock, AlertTriangle, TrendingUp, Bot, FileCheck } from 'lucide-react'
import { PieChart, Pie, Cell, ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip } from 'recharts'
import { useQuery } from 'convex/react'
import { api } from '../../convex/_generated/api'

interface Progress {
  fiscal_period: string
  completion_percentage: number
  total_items: number
  completed_items: number
  in_progress_items: number
  overdue_items: number
  on_track: boolean
  at_risk_items: Array<{ _id: string; label: string; status: string; risk_reason: string }>
  items_by_type: Record<string, { total: number; completed: number; in_progress: number }>
}

interface DashboardData {
  close_progress: Progress
  pending_approvals: Array<{ id: string; agent_id: string; task_name: string; timestamp: number; confidence: number }>
  agent_activity: Record<string, { total_executions: number; success_rate: number; avg_confidence: number }>
  upcoming_deadlines: Array<{ id: string; label: string; due_time: number; status: string }>
}

const mockData: DashboardData = {
  close_progress: {
    fiscal_period: 'July 2026',
    completion_percentage: 67,
    total_items: 12,
    completed_items: 8,
    in_progress_items: 3,
    overdue_items: 1,
    on_track: false,
    at_risk_items: [
      { _id: '1', label: 'Revenue Reconciliation', status: 'overdue', risk_reason: '2 days past due' },
      { _id: '2', label: 'Intercompany Matching', status: 'blocked', risk_reason: 'Waiting on subsidiaries' },
    ],
    items_by_type: {
      reconciliation: { total: 5, completed: 3, in_progress: 1 },
      journal_entry: { total: 3, completed: 2, in_progress: 1 },
      approval: { total: 2, completed: 1, in_progress: 1 },
      reporting: { total: 2, completed: 2, in_progress: 0 },
    },
  },
  pending_approvals: [
    { id: '1', agent_id: 'Reconciliation_Agent', task_name: 'Cash Reconciliation Review', timestamp: Date.now() - 3600000, confidence: 0.92 },
    { id: '2', agent_id: 'Variance_Agent', task_name: 'Revenue Variance Analysis', timestamp: Date.now() - 7200000, confidence: 0.88 },
  ],
  agent_activity: {
    Close_Manager_Agent: { total_executions: 45, success_rate: 0.96, avg_confidence: 0.91 },
    Reconciliation_Agent: { total_executions: 128, success_rate: 0.94, avg_confidence: 0.89 },
    Variance_Agent: { total_executions: 32, success_rate: 0.91, avg_confidence: 0.85 },
  },
  upcoming_deadlines: [
    { id: '1', label: 'Controller Review', due_time: Date.now() + 172800000, status: 'in_progress' },
    { id: '2', label: 'CFO Certification', due_time: Date.now() + 259200000, status: 'pending' },
  ],
}

export default function Dashboard() {
  const [selectedPeriod] = useState({ year: 2026, month: 7 })
  
  const dashboardData = useQuery(api.dashboard.get, { 
    fiscalYear: selectedPeriod.year, 
    fiscalMonth: selectedPeriod.month 
  })

  const data: DashboardData = dashboardData || mockData
  const progress = data.close_progress

  const pieData = [
    { name: 'Completed', value: progress.completed_items, color: '#22c55e' },
    { name: 'In Progress', value: progress.in_progress_items, color: '#3b82f6' },
    { name: 'Overdue', value: progress.overdue_items, color: '#ef4444' },
    { name: 'Pending', value: Math.max(0, progress.total_items - progress.completed_items - progress.in_progress_items - progress.overdue_items), color: '#94a3b8' },
  ]

  const barData = Object.entries(progress.items_by_type || {}).map(([type, stats]) => ({
    name: type.replace('_', ' '),
    completed: stats.completed,
    inProgress: stats.in_progress,
  }))

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Controller Dashboard</h1>
          <p className="text-gray-500">July 2026 Financial Close</p>
        </div>
        <div className="flex items-center gap-4">
          <select className="border border-gray-300 rounded-md px-3 py-2 text-sm">
            <option value="2026-7">July 2026</option>
            <option value="2026-6">June 2026</option>
          </select>
          <span className={`px-3 py-1 rounded-full text-sm font-medium ${progress.on_track ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'}`}>
            {progress.on_track ? 'On Track' : 'At Risk'}
          </span>
        </div>
      </div>

      <div className="grid grid-cols-4 gap-4">
        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
          <div className="flex items-center gap-4">
            <div className="p-3 bg-blue-100 rounded-lg">
              <TrendingUp className="w-6 h-6 text-blue-600" />
            </div>
            <div>
              <p className="text-sm text-gray-500">Completion</p>
              <p className="text-2xl font-bold text-gray-900">{progress.completion_percentage}%</p>
            </div>
          </div>
        </div>
        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
          <div className="flex items-center gap-4">
            <div className="p-3 bg-green-100 rounded-lg">
              <CheckCircle2 className="w-6 h-6 text-green-600" />
            </div>
            <div>
              <p className="text-sm text-gray-500">Completed</p>
              <p className="text-2xl font-bold text-gray-900">{progress.completed_items}</p>
            </div>
          </div>
        </div>
        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
          <div className="flex items-center gap-4">
            <div className="p-3 bg-blue-100 rounded-lg">
              <Clock className="w-6 h-6 text-blue-600" />
            </div>
            <div>
              <p className="text-sm text-gray-500">In Progress</p>
              <p className="text-2xl font-bold text-gray-900">{progress.in_progress_items}</p>
            </div>
          </div>
        </div>
        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
          <div className="flex items-center gap-4">
            <div className="p-3 bg-red-100 rounded-lg">
              <AlertTriangle className="w-6 h-6 text-red-600" />
            </div>
            <div>
              <p className="text-sm text-gray-500">Overdue</p>
              <p className="text-2xl font-bold text-gray-900">{progress.overdue_items}</p>
            </div>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-2 gap-6">
        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Close Progress</h3>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie data={pieData} cx="50%" cy="50%" innerRadius={60} outerRadius={90} paddingAngle={2} dataKey="value">
                  {pieData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </div>
          <div className="flex justify-center gap-6 mt-4">
            {pieData.map((item) => (
              <div key={item.name} className="flex items-center gap-2">
                <div className="w-3 h-3 rounded-full" style={{ backgroundColor: item.color }} />
                <span className="text-sm text-gray-600">{item.name}: {item.value}</span>
              </div>
            ))}
          </div>
        </div>

        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Activity by Type</h3>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={barData}>
                <XAxis dataKey="name" tick={{ fontSize: 12 }} />
                <YAxis />
                <Tooltip />
                <Bar dataKey="completed" name="Completed" fill="#22c55e" />
                <Bar dataKey="inProgress" name="In Progress" fill="#3b82f6" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-3 gap-6">
        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
          <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
            <AlertTriangle className="w-5 h-5 text-yellow-500" />
            At Risk Items
          </h3>
          <div className="space-y-3">
            {progress.at_risk_items.map((item) => (
              <div key={item._id} className="p-3 bg-red-50 rounded-lg border border-red-100">
                <div className="flex items-start justify-between">
                  <div>
                    <p className="font-medium text-gray-900">{item.label}</p>
                    <p className="text-sm text-red-600">{item.risk_reason}</p>
                  </div>
                  <span className={`px-2 py-1 rounded-full text-xs font-medium ${item.status === 'overdue' ? 'bg-red-200 text-red-800' : 'bg-yellow-200 text-yellow-800'}`}>
                    {item.status}
                  </span>
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
          <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
            <FileCheck className="w-5 h-5 text-blue-500" />
            Pending Approvals
          </h3>
          <div className="space-y-3">
            {data.pending_approvals.map((approval) => (
              <div key={approval.id} className="p-3 bg-blue-50 rounded-lg border border-blue-100">
                <p className="font-medium text-gray-900">{approval.task_name}</p>
                <p className="text-sm text-gray-500">by {approval.agent_id}</p>
                <p className="text-sm font-medium text-blue-600 mt-1">
                  {(approval.confidence * 100).toFixed(0)}% confidence
                </p>
                <button className="mt-2 w-full px-3 py-1.5 bg-blue-600 text-white rounded-lg text-sm font-medium hover:bg-blue-700">
                  Review
                </button>
              </div>
            ))}
          </div>
        </div>

        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
          <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
            <Bot className="w-5 h-5 text-purple-500" />
            AI Agent Activity
          </h3>
          <div className="space-y-4">
            {Object.entries(data.agent_activity).map(([agentId, stats]) => (
              <div key={agentId}>
                <div className="flex items-center justify-between mb-1">
                  <span className="text-sm font-medium text-gray-700">{agentId.replace(/_/g, ' ')}</span>
                  <span className="text-sm text-gray-500">{stats.total_executions} runs</span>
                </div>
                <div className="flex gap-2 items-center">
                  <div className="flex-1 h-2 bg-gray-200 rounded-full overflow-hidden">
                    <div className="h-full bg-green-500 rounded-full" style={{ width: `${stats.success_rate * 100}%` }} />
                  </div>
                  <span className="text-xs text-gray-500 w-12 text-right">
                    {(stats.success_rate * 100).toFixed(0)}%
                  </span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  )
}
