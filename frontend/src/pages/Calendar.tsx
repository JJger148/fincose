import { useState, useEffect } from 'react'
import { Calendar as CalendarIcon, Clock, CheckCircle2, AlertCircle, ChevronRight } from 'lucide-react'

const API_BASE = '/api/v1'

interface CalendarItem {
  id: string
  label: string
  item_type: string
  process_type: string
  performed_by_role: string
  reviewed_by_role: string | null
  start_time: string
  due_time: string
  completed_time: string | null
  status: string
  completion_percentage: number
  is_at_risk: boolean
  risk_reason: string | null
  assigned_agent: string | null
  priority: number
}

export default function CalendarPage() {
  const [items, setItems] = useState<CalendarItem[]>([])
  const [loading, setLoading] = useState(true)
  const [selectedYear, setSelectedYear] = useState(2026)
  const [selectedMonth, setSelectedMonth] = useState(7)

  useEffect(() => {
    fetchCalendarItems()
  }, [selectedYear, selectedMonth])

  const fetchCalendarItems = async () => {
    try {
      const res = await fetch(`${API_BASE}/calendar/items/${selectedYear}/${selectedMonth}`)
      const json = await res.json()
      setItems(json.items || [])
    } catch (err) {
      console.error('Failed to fetch calendar:', err)
      setItems(getMockItems())
    } finally {
      setLoading(false)
    }
  }

  const getMockItems = (): CalendarItem[] => [
    {
      id: '1',
      label: 'Close July 2026',
      item_type: 'period_close',
      process_type: 'Period Close',
      performed_by_role: 'System',
      reviewed_by_role: null,
      start_time: '2026-07-31T00:00:00Z',
      due_time: '2026-07-31T01:00:00Z',
      completed_time: null,
      status: 'not_started',
      completion_percentage: 0,
      is_at_risk: false,
      risk_reason: null,
      assigned_agent: 'System_Agent',
      priority: 1,
    },
    {
      id: '2',
      label: 'AP Cutoff - July 2026',
      item_type: 'journal_entry',
      process_type: 'AP Cutoff',
      performed_by_role: 'AP Accountant',
      reviewed_by_role: 'Accounting Manager',
      start_time: '2026-08-01T08:00:00Z',
      due_time: '2026-08-01T12:00:00Z',
      completed_time: '2026-08-01T11:30:00Z',
      status: 'completed',
      completion_percentage: 100,
      is_at_risk: false,
      risk_reason: null,
      assigned_agent: null,
      priority: 2,
    },
    {
      id: '3',
      label: 'Cash Reconciliation - July 2026',
      item_type: 'reconciliation',
      process_type: 'Cash Reconciliation',
      performed_by_role: 'Treasury Accountant',
      reviewed_by_role: 'Controller',
      start_time: '2026-08-02T08:00:00Z',
      due_time: '2026-08-02T14:00:00Z',
      completed_time: null,
      status: 'in_progress',
      completion_percentage: 65,
      is_at_risk: false,
      risk_reason: null,
      assigned_agent: 'Reconciliation_Agent',
      priority: 3,
    },
    {
      id: '4',
      label: 'Revenue Reconciliation - July 2026',
      item_type: 'reconciliation',
      process_type: 'Revenue Reconciliation',
      performed_by_role: 'Accountant',
      reviewed_by_role: 'Accounting Manager',
      start_time: '2026-08-01T08:00:00Z',
      due_time: '2026-08-01T17:00:00Z',
      completed_time: null,
      status: 'overdue',
      completion_percentage: 40,
      is_at_risk: true,
      risk_reason: '2 days past due - awaiting subsidiary data',
      assigned_agent: 'Reconciliation_Agent',
      priority: 3,
    },
    {
      id: '5',
      label: 'Accrual Review - July 2026',
      item_type: 'reconciliation',
      process_type: 'Accrual Review',
      performed_by_role: 'Accountant',
      reviewed_by_role: 'Accounting Manager',
      start_time: '2026-08-03T08:00:00Z',
      due_time: '2026-08-03T14:00:00Z',
      completed_time: null,
      status: 'not_started',
      completion_percentage: 0,
      is_at_risk: false,
      risk_reason: null,
      assigned_agent: null,
      priority: 3,
    },
    {
      id: '6',
      label: 'Variance Analysis - July 2026',
      item_type: 'variance_review',
      process_type: 'Variance Analysis',
      performed_by_role: 'Financial Analyst',
      reviewed_by_role: 'Controller',
      start_time: '2026-08-04T08:00:00Z',
      due_time: '2026-08-04T16:00:00Z',
      completed_time: null,
      status: 'not_started',
      completion_percentage: 0,
      is_at_risk: false,
      risk_reason: null,
      assigned_agent: 'Variance_Agent',
      priority: 4,
    },
    {
      id: '7',
      label: 'Controller Review - July 2026',
      item_type: 'approval',
      process_type: 'Controller Review',
      performed_by_role: 'Controller',
      reviewed_by_role: 'CFO',
      start_time: '2026-08-05T08:00:00Z',
      due_time: '2026-08-05T12:00:00Z',
      completed_time: null,
      status: 'not_started',
      completion_percentage: 0,
      is_at_risk: false,
      risk_reason: null,
      assigned_agent: null,
      priority: 5,
    },
  ]

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'completed':
        return <CheckCircle2 className="w-5 h-5 text-green-500" />
      case 'in_progress':
        return <Clock className="w-5 h-5 text-blue-500" />
      case 'overdue':
        return <AlertCircle className="w-5 h-5 text-red-500" />
      default:
        return <div className="w-5 h-5 rounded-full border-2 border-gray-300" />
    }
  }

  const getStatusBadge = (status: string) => {
    const classes = {
      completed: 'badge-success',
      in_progress: 'badge-info',
      overdue: 'badge-danger',
      not_started: 'badge-warning',
      blocked: 'badge-danger',
    }
    return `badge ${classes[status as keyof typeof classes] || 'badge-warning'}`
  }

  const formatDate = (dateStr: string) => {
    return new Date(dateStr).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    })
  }

  const sortedItems = [...items].sort((a, b) => 
    new Date(a.due_time).getTime() - new Date(b.due_time).getTime()
  )

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Close Calendar</h1>
          <p className="text-gray-500">July 2026 Financial Close Schedule</p>
        </div>
        <div className="flex items-center gap-4">
          <select 
            className="border border-gray-300 rounded-md px-3 py-2 text-sm"
            value={`${selectedYear}-${selectedMonth}`}
            onChange={(e) => {
              const [year, month] = e.target.value.split('-').map(Number)
              setSelectedYear(year)
              setSelectedMonth(month)
            }}
          >
            <option value="2026-7">July 2026</option>
            <option value="2026-6">June 2026</option>
            <option value="2026-5">May 2026</option>
          </select>
        </div>
      </div>

      {/* Summary Cards */}
      <div className="grid grid-cols-4 gap-4">
        <div className="card flex items-center gap-4">
          <div className="p-3 bg-green-100 rounded-lg">
            <CheckCircle2 className="w-6 h-6 text-green-600" />
          </div>
          <div>
            <p className="text-sm text-gray-500">Completed</p>
            <p className="text-2xl font-bold">{items.filter(i => i.status === 'completed').length}</p>
          </div>
        </div>
        <div className="card flex items-center gap-4">
          <div className="p-3 bg-blue-100 rounded-lg">
            <Clock className="w-6 h-6 text-blue-600" />
          </div>
          <div>
            <p className="text-sm text-gray-500">In Progress</p>
            <p className="text-2xl font-bold">{items.filter(i => i.status === 'in_progress').length}</p>
          </div>
        </div>
        <div className="card flex items-center gap-4">
          <div className="p-3 bg-yellow-100 rounded-lg">
            <CalendarIcon className="w-6 h-6 text-yellow-600" />
          </div>
          <div>
            <p className="text-sm text-gray-500">Pending</p>
            <p className="text-2xl font-bold">{items.filter(i => i.status === 'not_started').length}</p>
          </div>
        </div>
        <div className="card flex items-center gap-4">
          <div className="p-3 bg-red-100 rounded-lg">
            <AlertCircle className="w-6 h-6 text-red-600" />
          </div>
          <div>
            <p className="text-sm text-gray-500">Overdue</p>
            <p className="text-2xl font-bold">{items.filter(i => i.status === 'overdue').length}</p>
          </div>
        </div>
      </div>

      {/* Calendar Timeline */}
      <div className="card">
        <h3 className="text-lg font-semibold text-gray-900 mb-4">Close Schedule</h3>
        <div className="space-y-3">
          {sortedItems.map((item, index) => (
            <div
              key={item.id}
              className={`relative pl-8 pb-6 ${index !== sortedItems.length - 1 ? 'border-l-2 border-gray-200' : ''}`}
            >
              {/* Timeline dot */}
              <div className="absolute left-[-9px] top-0 bg-white">
                {getStatusIcon(item.status)}
              </div>

              <div className={`p-4 rounded-lg border ${item.is_at_risk ? 'border-red-200 bg-red-50' : 'border-gray-200 bg-white'}`}>
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <div className="flex items-center gap-3">
                      <h4 className="font-medium text-gray-900">{item.label}</h4>
                      <span className={getStatusBadge(item.status)}>
                        {item.status.replace('_', ' ')}
                      </span>
                      {item.assigned_agent && (
                        <span className="badge badge-info">
                          AI: {item.assigned_agent.replace('_', ' ')}
                        </span>
                      )}
                    </div>
                    
                    <div className="mt-2 flex items-center gap-6 text-sm text-gray-500">
                      <span>Owner: {item.performed_by_role}</span>
                      {item.reviewed_by_role && (
                        <span>Reviewer: {item.reviewed_by_role}</span>
                      )}
                      <span>Due: {formatDate(item.due_time)}</span>
                    </div>

                    {item.is_at_risk && item.risk_reason && (
                      <div className="mt-2 p-2 bg-red-100 rounded text-sm text-red-700">
                        Risk: {item.risk_reason}
                      </div>
                    )}

                    {/* Progress bar */}
                    {item.status === 'in_progress' && (
                      <div className="mt-3">
                        <div className="flex items-center justify-between text-sm mb-1">
                          <span className="text-gray-500">Progress</span>
                          <span className="font-medium">{item.completion_percentage}%</span>
                        </div>
                        <div className="h-2 bg-gray-200 rounded-full overflow-hidden">
                          <div
                            className="h-full bg-blue-500 rounded-full transition-all"
                            style={{ width: `${item.completion_percentage}%` }}
                          />
                        </div>
                      </div>
                    )}
                  </div>

                  <button className="ml-4 p-2 text-gray-400 hover:text-gray-600">
                    <ChevronRight className="w-5 h-5" />
                  </button>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}
