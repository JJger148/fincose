import { useState, useEffect } from 'react'
import { Activity, Play, CheckCircle2, Clock, AlertCircle, ChevronRight } from 'lucide-react'

const API_BASE = '/api/v1'

interface WorkflowTemplate {
  id: string
  name: string
  description: string
}

interface WorkflowTask {
  id: string
  template_task_id: string
  name: string
  description: string | null
  status: string
  assignee_role: string | null
  priority: string
  planned_start: string | null
  planned_end: string | null
  actual_start: string | null
  actual_end: string | null
  requires_approval: boolean
}

export default function WorkflowsPage() {
  const [templates, setTemplates] = useState<WorkflowTemplate[]>([])
  const [selectedTemplate, setSelectedTemplate] = useState<string | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchTemplates()
  }, [])

  const fetchTemplates = async () => {
    try {
      const res = await fetch(`${API_BASE}/workflows/templates`)
      const json = await res.json()
      setTemplates(json.templates || getMockTemplates())
    } catch (err) {
      console.error('Failed to fetch templates:', err)
      setTemplates(getMockTemplates())
    } finally {
      setLoading(false)
    }
  }

  const startWorkflow = async (templateId: string) => {
    try {
      const res = await fetch(`${API_BASE}/workflows/instances`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          template_id: templateId,
          name: `July 2026 ${templateId.replace('_', ' ')}`,
          context: { fiscal_year: 2026, fiscal_month: 7 },
        }),
      })
      const result = await res.json()
      console.log('Workflow started:', result)
    } catch (err) {
      console.error('Failed to start workflow:', err)
    }
  }

  const getMockTemplates = (): WorkflowTemplate[] => [
    {
      id: 'monthly-close',
      name: 'Monthly Financial Close',
      description: 'Standard monthly financial close workflow with 10 tasks including period close, reconciliations, variance analysis, and certification.',
    },
    {
      id: 'variance-analysis',
      name: 'Variance Analysis',
      description: 'Workflow for analyzing account variances including data collection, driver analysis, and explanation drafting.',
    },
    {
      id: 'reconciliation',
      name: 'Account Reconciliation',
      description: 'Workflow for reconciling accounts including balance retrieval, transaction matching, exception review, and sign-off.',
    },
  ]

  const getMockTasks = (templateId: string): WorkflowTask[] => {
    if (templateId === 'monthly-close') {
      return [
        { id: '1', template_task_id: 'period_close', name: 'Close Accounting Period', description: 'Lock the accounting period', status: 'completed', assignee_role: 'System', priority: 'critical', planned_start: '2026-07-31T00:00:00Z', planned_end: '2026-07-31T01:00:00Z', actual_start: '2026-07-31T00:00:00Z', actual_end: '2026-07-31T00:30:00Z', requires_approval: false },
        { id: '2', template_task_id: 'ap_cutoff', name: 'AP Cutoff', description: 'Process outstanding invoices', status: 'completed', assignee_role: 'AP Accountant', priority: 'high', planned_start: '2026-08-01T08:00:00Z', planned_end: '2026-08-01T12:00:00Z', actual_start: '2026-08-01T08:00:00Z', actual_end: '2026-08-01T11:30:00Z', requires_approval: false },
        { id: '3', template_task_id: 'ar_cutoff', name: 'AR Cutoff', description: 'Process outstanding invoices', status: 'completed', assignee_role: 'AR Accountant', priority: 'high', planned_start: '2026-08-01T08:00:00Z', planned_end: '2026-08-01T12:00:00Z', actual_start: '2026-08-01T08:00:00Z', actual_end: '2026-08-01T11:45:00Z', requires_approval: false },
        { id: '4', template_task_id: 'cash_reconciliation', name: 'Cash Reconciliation', description: 'Reconcile all bank accounts', status: 'in_progress', assignee_role: 'Treasury Accountant', priority: 'high', planned_start: '2026-08-02T08:00:00Z', planned_end: '2026-08-02T14:00:00Z', actual_start: '2026-08-02T08:00:00Z', actual_end: null, requires_approval: true },
        { id: '5', template_task_id: 'intercompany_reconciliation', name: 'Intercompany Reconciliation', description: 'Match and eliminate IC balances', status: 'pending', assignee_role: 'Accountant', priority: 'normal', planned_start: '2026-08-02T14:00:00Z', planned_end: '2026-08-03T10:00:00Z', actual_start: null, actual_end: null, requires_approval: false },
        { id: '6', template_task_id: 'journal_review', name: 'Journal Entry Review', description: 'Review manual journal entries', status: 'pending', assignee_role: 'Accounting Manager', priority: 'high', planned_start: '2026-08-04T08:00:00Z', planned_end: '2026-08-04T12:00:00Z', actual_start: null, actual_end: null, requires_approval: true },
        { id: '7', template_task_id: 'variance_analysis', name: 'Variance Analysis', description: 'Analyze significant variances', status: 'pending', assignee_role: 'Financial Analyst', priority: 'normal', planned_start: '2026-08-04T12:00:00Z', planned_end: '2026-08-04T16:00:00Z', actual_start: null, actual_end: null, requires_approval: false },
        { id: '8', template_task_id: 'close_certification', name: 'Close Certification', description: 'Certify the close is complete', status: 'pending', assignee_role: 'Controller', priority: 'critical', planned_start: '2026-08-05T14:00:00Z', planned_end: '2026-08-05T16:00:00Z', actual_start: null, actual_end: null, requires_approval: true },
      ]
    }
    return []
  }

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'completed':
        return <CheckCircle2 className="w-5 h-5 text-green-500" />
      case 'in_progress':
        return <Clock className="w-5 h-5 text-blue-500 animate-pulse" />
      case 'failed':
        return <AlertCircle className="w-5 h-5 text-red-500" />
      default:
        return <div className="w-5 h-5 rounded-full border-2 border-gray-300" />
    }
  }

  const getPriorityBadge = (priority: string) => {
    const classes = {
      critical: 'badge-danger',
      high: 'badge-warning',
      normal: 'badge-info',
      low: 'badge-success',
    }
    return `badge ${classes[priority as keyof typeof classes] || 'badge-info'}`
  }

  const selectedTemplateData = templates.find(t => t.id === selectedTemplate)
  const tasks = selectedTemplate ? getMockTasks(selectedTemplate) : []

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Workflows</h1>
          <p className="text-gray-500">Process execution and task management</p>
        </div>
      </div>

      {/* Template Selection */}
      <div className="grid grid-cols-3 gap-4">
        {templates.map((template) => (
          <div
            key={template.id}
            onClick={() => setSelectedTemplate(template.id)}
            className={`p-6 rounded-lg border cursor-pointer transition-all ${
              selectedTemplate === template.id
                ? 'border-primary-500 bg-primary-50'
                : 'border-gray-200 bg-white hover:border-gray-300'
            }`}
          >
            <div className="flex items-start justify-between">
              <div className="flex items-center gap-3">
                <div className="p-2 bg-blue-100 rounded-lg">
                  <Activity className="w-5 h-5 text-blue-600" />
                </div>
                <div>
                  <h3 className="font-semibold text-gray-900">{template.name}</h3>
                  <p className="text-sm text-gray-500 mt-1">{template.description.slice(0, 80)}...</p>
                </div>
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Workflow Details */}
      {selectedTemplate && selectedTemplateData && (
        <div className="card">
          <div className="flex items-center justify-between mb-6">
            <div>
              <h2 className="text-xl font-bold text-gray-900">{selectedTemplateData.name}</h2>
              <p className="text-gray-500">{selectedTemplateData.description}</p>
            </div>
            <button
              onClick={() => startWorkflow(selectedTemplate)}
              className="btn btn-primary flex items-center gap-2"
            >
              <Play className="w-4 h-4" />
              Start New Instance
            </button>
          </div>

          {/* Task Flow */}
          <div className="relative">
            <div className="flex items-center justify-between mb-8">
              {tasks.map((task, index) => (
                <div key={task.id} className="flex items-center">
                  <div className="flex flex-col items-center">
                    {getStatusIcon(task.status)}
                    <div className="mt-2 text-center max-w-[120px]">
                      <p className="text-sm font-medium text-gray-900">{task.name}</p>
                      <span className={getPriorityBadge(task.priority)}>
                        {task.priority}
                      </span>
                      {task.requires_approval && (
                        <span className="block text-xs text-yellow-600 mt-1">Requires Approval</span>
                      )}
                    </div>
                  </div>
                  {index < tasks.length - 1 && (
                    <div className={`w-16 h-0.5 mx-2 ${
                      tasks[index + 1].status === 'completed' ? 'bg-green-500' : 'bg-gray-300'
                    }`} />
                  )}
                </div>
              ))}
            </div>
          </div>

          {/* Task Details */}
          <div className="mt-8">
            <h3 className="text-lg font-semibold text-gray-900 mb-4">Task Details</h3>
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead>
                  <tr className="text-left border-b border-gray-200">
                    <th className="pb-3 text-sm font-medium text-gray-500">Task</th>
                    <th className="pb-3 text-sm font-medium text-gray-500">Status</th>
                    <th className="pb-3 text-sm font-medium text-gray-500">Assignee</th>
                    <th className="pb-3 text-sm font-medium text-gray-500">Due</th>
                    <th className="pb-3 text-sm font-medium text-gray-500">Priority</th>
                    <th className="pb-3 text-sm font-medium text-gray-500">Approval</th>
                    <th className="pb-3 text-sm font-medium text-gray-500"></th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-gray-100">
                  {tasks.map((task) => (
                    <tr key={task.id} className="hover:bg-gray-50">
                      <td className="py-4">
                        <p className="font-medium text-gray-900">{task.name}</p>
                        {task.description && (
                          <p className="text-sm text-gray-500">{task.description}</p>
                        )}
                      </td>
                      <td className="py-4">
                        <span className={`badge ${
                          task.status === 'completed' ? 'badge-success' :
                          task.status === 'in_progress' ? 'badge-info' :
                          task.status === 'failed' ? 'badge-danger' :
                          'badge-warning'
                        }`}>
                          {task.status.replace('_', ' ')}
                        </span>
                      </td>
                      <td className="py-4 text-sm text-gray-600">{task.assignee_role || '-'}</td>
                      <td className="py-4 text-sm text-gray-600">
                        {task.planned_end ? new Date(task.planned_end).toLocaleDateString() : '-'}
                      </td>
                      <td className="py-4">
                        <span className={getPriorityBadge(task.priority)}>{task.priority}</span>
                      </td>
                      <td className="py-4">
                        {task.requires_approval ? (
                          <span className="text-yellow-600 text-sm">Required</span>
                        ) : (
                          <span className="text-gray-400 text-sm">N/A</span>
                        )}
                      </td>
                      <td className="py-4">
                        <button className="text-gray-400 hover:text-gray-600">
                          <ChevronRight className="w-5 h-5" />
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
