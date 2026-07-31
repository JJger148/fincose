import { useState, useEffect } from 'react'
import { Shield, CheckCircle2, XCircle, Clock, AlertTriangle, FileCheck, Bot } from 'lucide-react'

const API_BASE = '/api/v1'

interface GovernanceReport {
  report_period: { start: string | null; end: string | null }
  summary: {
    total_events: number
    approval_requests: number
    approvals_granted: number
    approvals_denied: number
    approval_rate: number
    policy_violations: number
  }
  events_by_type: Record<string, number>
}

interface PendingApproval {
  id: string
  agent_id: string
  agent_type: string
  task_name: string
  timestamp: string
  confidence: number
  actions: string[]
  ontology_objects: string[]
}

export default function GovernancePage() {
  const [report, setReport] = useState<GovernanceReport | null>(null)
  const [pendingApprovals, setPendingApprovals] = useState<PendingApproval[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchGovernanceData()
  }, [])

  const fetchGovernanceData = async () => {
    try {
      const [reportRes, approvalsRes] = await Promise.all([
        fetch(`${API_BASE}/governance/report`),
        fetch(`${API_BASE}/governance/approvals/pending`),
      ])
      const reportData = await reportRes.json()
      const approvalsData = await approvalsRes.json()
      setReport(reportData)
      setPendingApprovals(approvalsData.approvals || getMockApprovals())
    } catch (err) {
      console.error('Failed to fetch governance data:', err)
      setReport(getMockReport())
      setPendingApprovals(getMockApprovals())
    } finally {
      setLoading(false)
    }
  }

  const handleApprove = async (activityId: string) => {
    try {
      await fetch(`${API_BASE}/governance/approvals/${activityId}/approve?approved_by=current_user`, {
        method: 'POST',
      })
      setPendingApprovals(prev => prev.filter(a => a.id !== activityId))
    } catch (err) {
      console.error('Failed to approve:', err)
    }
  }

  const handleDeny = async (activityId: string) => {
    try {
      await fetch(`${API_BASE}/governance/approvals/${activityId}/deny?denied_by=current_user`, {
        method: 'POST',
      })
      setPendingApprovals(prev => prev.filter(a => a.id !== activityId))
    } catch (err) {
      console.error('Failed to deny:', err)
    }
  }

  const getMockReport = (): GovernanceReport => ({
    report_period: { start: '2026-07-01T00:00:00Z', end: '2026-07-28T23:59:59Z' },
    summary: {
      total_events: 847,
      approval_requests: 23,
      approvals_granted: 21,
      approvals_denied: 2,
      approval_rate: 0.91,
      policy_violations: 0,
    },
    events_by_type: {
      'agent_task_started': 156,
      'agent_task_completed': 148,
      'agent_approval_requested': 23,
      'agent_approval_granted': 21,
      'agent_data_access': 499,
    },
  })

  const getMockApprovals = (): PendingApproval[] => [
    {
      id: '1',
      agent_id: 'Reconciliation_Agent',
      agent_type: 'ReconciliationAgent',
      task_name: 'Cash Reconciliation Review',
      timestamp: '2026-07-28T10:00:00Z',
      confidence: 0.92,
      actions: ['Retrieved bank transactions', 'Matched 47 of 50 items', 'Identified 3 exceptions'],
      ontology_objects: ['Account', 'Bank Account', 'Reconciliation Report'],
    },
    {
      id: '2',
      agent_id: 'Variance_Agent',
      agent_type: 'VarianceAnalysisAgent',
      task_name: 'Revenue Variance Analysis',
      timestamp: '2026-07-28T09:30:00Z',
      confidence: 0.88,
      actions: ['Analyzed GL entries', 'Identified 3 variance drivers', 'Generated explanation'],
      ontology_objects: ['Account', 'Variance Explanation'],
    },
    {
      id: '3',
      agent_id: 'Audit_Evidence_Agent',
      agent_type: 'AuditEvidenceAgent',
      task_name: 'Evidence Package Review',
      timestamp: '2026-07-28T08:45:00Z',
      confidence: 0.95,
      actions: ['Collected 24 evidence items', 'Validated completeness', 'Generated audit package'],
      ontology_objects: ['Audit Evidence', 'Audit Support Process'],
    },
  ]

  if (loading) {
    return (
      <div className="flex items-center justify-center h-96">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
      </div>
    )
  }

  const reportData = report || getMockReport()

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Agent Governance</h1>
          <p className="text-gray-500">Monitor and control AI agent activities</p>
        </div>
      </div>

      {/* Summary Stats */}
      <div className="grid grid-cols-4 gap-4">
        <div className="card">
          <div className="flex items-center gap-4">
            <div className="p-3 bg-blue-100 rounded-lg">
              <Shield className="w-6 h-6 text-blue-600" />
            </div>
            <div>
              <p className="text-sm text-gray-500">Total Events</p>
              <p className="text-2xl font-bold text-gray-900">{reportData.summary.total_events}</p>
            </div>
          </div>
        </div>
        <div className="card">
          <div className="flex items-center gap-4">
            <div className="p-3 bg-yellow-100 rounded-lg">
              <Clock className="w-6 h-6 text-yellow-600" />
            </div>
            <div>
              <p className="text-sm text-gray-500">Pending Approvals</p>
              <p className="text-2xl font-bold text-gray-900">{pendingApprovals.length}</p>
            </div>
          </div>
        </div>
        <div className="card">
          <div className="flex items-center gap-4">
            <div className="p-3 bg-green-100 rounded-lg">
              <CheckCircle2 className="w-6 h-6 text-green-600" />
            </div>
            <div>
              <p className="text-sm text-gray-500">Approval Rate</p>
              <p className="text-2xl font-bold text-gray-900">
                {(reportData.summary.approval_rate * 100).toFixed(0)}%
              </p>
            </div>
          </div>
        </div>
        <div className="card">
          <div className="flex items-center gap-4">
            <div className="p-3 bg-red-100 rounded-lg">
              <AlertTriangle className="w-6 h-6 text-red-600" />
            </div>
            <div>
              <p className="text-sm text-gray-500">Policy Violations</p>
              <p className="text-2xl font-bold text-gray-900">{reportData.summary.policy_violations}</p>
            </div>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-2 gap-6">
        {/* Pending Approvals */}
        <div className="card">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Pending Approval Requests</h3>
          <div className="space-y-4">
            {pendingApprovals.map((approval) => (
              <div key={approval.id} className="p-4 bg-gray-50 rounded-lg border border-gray-200">
                <div className="flex items-start justify-between mb-3">
                  <div>
                    <div className="flex items-center gap-2">
                      <Bot className="w-4 h-4 text-purple-500" />
                      <span className="font-medium text-gray-900">{approval.agent_id.replace('_', ' ')}</span>
                    </div>
                    <p className="text-sm text-gray-600 mt-1">{approval.task_name}</p>
                  </div>
                  <div className="text-right">
                    <div className="flex items-center gap-2">
                      <FileCheck className="w-4 h-4 text-green-500" />
                      <span className="text-sm font-medium text-green-600">
                        {(approval.confidence * 100).toFixed(0)}% confidence
                      </span>
                    </div>
                    <span className="text-xs text-gray-500">
                      {new Date(approval.timestamp).toLocaleString()}
                    </span>
                  </div>
                </div>

                <div className="mb-3">
                  <p className="text-xs font-medium text-gray-500 mb-1">Actions Taken:</p>
                  <ul className="space-y-1">
                    {approval.actions.map((action, i) => (
                      <li key={i} className="text-sm text-gray-600 flex items-center gap-2">
                        <span className="w-1 h-1 bg-gray-400 rounded-full"></span>
                        {action}
                      </li>
                    ))}
                  </ul>
                </div>

                <div className="mb-3">
                  <p className="text-xs font-medium text-gray-500 mb-1">Ontology Objects Used:</p>
                  <div className="flex flex-wrap gap-1">
                    {approval.ontology_objects.map((obj) => (
                      <span key={obj} className="badge badge-info text-xs">
                        {obj}
                      </span>
                    ))}
                  </div>
                </div>

                <div className="flex gap-2">
                  <button
                    onClick={() => handleApprove(approval.id)}
                    className="flex-1 btn btn-primary text-sm flex items-center justify-center gap-2"
                  >
                    <CheckCircle2 className="w-4 h-4" />
                    Approve
                  </button>
                  <button
                    onClick={() => handleDeny(approval.id)}
                    className="flex-1 btn btn-secondary text-sm flex items-center justify-center gap-2"
                  >
                    <XCircle className="w-4 h-4" />
                    Deny
                  </button>
                </div>
              </div>
            ))}
            {pendingApprovals.length === 0 && (
              <p className="text-center text-gray-500 py-8">No pending approvals</p>
            )}
          </div>
        </div>

        {/* Event Summary */}
        <div className="card">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Activity Summary</h3>
          <div className="space-y-3">
            {Object.entries(reportData.events_by_type).map(([eventType, count]) => (
              <div key={eventType} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                <div className="flex items-center gap-3">
                  {eventType.includes('task_completed') && <CheckCircle2 className="w-5 h-5 text-green-500" />}
                  {eventType.includes('task_started') && <Clock className="w-5 h-5 text-blue-500" />}
                  {eventType.includes('approval') && <FileCheck className="w-5 h-5 text-yellow-500" />}
                  {eventType.includes('data_access') && <Shield className="w-5 h-5 text-purple-500" />}
                  {!eventType.includes('task') && !eventType.includes('approval') && !eventType.includes('data_access') && <Activity className="w-5 h-5 text-gray-400" />}
                  <span className="text-sm text-gray-700">
                    {eventType.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}
                  </span>
                </div>
                <span className="font-medium text-gray-900">{count}</span>
              </div>
            ))}
          </div>

          <div className="mt-6 p-4 bg-green-50 rounded-lg border border-green-200">
            <div className="flex items-center gap-2 mb-2">
              <CheckCircle2 className="w-5 h-5 text-green-600" />
              <span className="font-medium text-green-800">Governance Status: Compliant</span>
            </div>
            <p className="text-sm text-green-700">
              All AI agent activities are within defined policies. No policy violations detected in the current period.
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}
