import { useState, useEffect } from 'react'
import { Bot, Play, Activity, CheckCircle2, Clock, AlertCircle, TrendingUp } from 'lucide-react'

const API_BASE = '/api/v1'

interface Agent {
  agent_id: string
  name: string
  description: string
  capabilities: string[]
  status: string
  ontology_permissions: string[]
}

interface AgentActivity {
  id: string
  agent_id: string
  activity_type: string
  timestamp: string
  task_name: string | null
  actions: string[]
  confidence: number
}

export default function AgentsPage() {
  const [agents, setAgents] = useState<Agent[]>([])
  const [selectedAgent, setSelectedAgent] = useState<string | null>(null)
  const [activities, setActivities] = useState<AgentActivity[]>([])
  const [loading, setLoading] = useState(true)
  const [executing, setExecuting] = useState<string | null>(null)

  useEffect(() => {
    fetchAgents()
  }, [])

  useEffect(() => {
    if (selectedAgent) {
      fetchAgentActivities(selectedAgent)
    }
  }, [selectedAgent])

  const fetchAgents = async () => {
    try {
      const res = await fetch(`${API_BASE}/agents`)
      const json = await res.json()
      setAgents(json.agents || getMockAgents())
      if (json.agents?.length > 0) {
        setSelectedAgent(json.agents[0].agent_id)
      }
    } catch (err) {
      console.error('Failed to fetch agents:', err)
      setAgents(getMockAgents())
      setSelectedAgent('Close_Manager_Agent')
    } finally {
      setLoading(false)
    }
  }

  const fetchAgentActivities = async (agentId: string) => {
    try {
      const res = await fetch(`${API_BASE}/agents/${agentId}/activities?limit=20`)
      const json = await res.json()
      setActivities(json.activities || [])
    } catch (err) {
      console.error('Failed to fetch activities:', err)
      setActivities(getMockActivities(agentId))
    }
  }

  const executeAgent = async (agentId: string) => {
    setExecuting(agentId)
    try {
      const context = { query: 'status', fiscal_year: 2026, fiscal_month: 7 }
      const res = await fetch(`${API_BASE}/agents/execute`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ agent_id: agentId, context }),
      })
      const result = await res.json()
      console.log('Agent execution result:', result)
      // Refresh activities
      if (selectedAgent) {
        fetchAgentActivities(selectedAgent)
      }
    } catch (err) {
      console.error('Failed to execute agent:', err)
    } finally {
      setExecuting(null)
    }
  }

  const getMockAgents = (): Agent[] => [
    {
      agent_id: 'Close_Manager_Agent',
      name: 'Close Manager Agent',
      description: 'Virtual assistant for Controller to monitor close progress and identify risks',
      capabilities: ['monitor_close', 'identify_risks', 'communicate_status', 'suggest_actions'],
      status: 'idle',
      ontology_permissions: ['Month End Close Process', 'Fiscal Period', 'Close Window', 'Approval Record'],
    },
    {
      agent_id: 'Reconciliation_Agent',
      name: 'Reconciliation Agent',
      description: 'Automated account reconciliation with exception flagging',
      capabilities: ['read_gl', 'prepare_reconciliation', 'collect_evidence'],
      status: 'idle',
      ontology_permissions: ['Account', 'Account Reconciliation Process', 'Reconciliation Report'],
    },
    {
      agent_id: 'Variance_Agent',
      name: 'Variance Analysis Agent',
      description: 'Automated variance analysis with driver identification',
      capabilities: ['read_gl', 'analyze_variance', 'generate_report'],
      status: 'idle',
      ontology_permissions: ['Account', 'Variance Analysis Process', 'Variance Explanation'],
    },
    {
      agent_id: 'Audit_Evidence_Agent',
      name: 'Audit Evidence Agent',
      description: 'Automated audit evidence collection and validation',
      capabilities: ['collect_evidence', 'read_gl', 'generate_report'],
      status: 'idle',
      ontology_permissions: ['Audit Evidence', 'Audit Support Process', 'Close Checklist'],
    },
  ]

  const getMockActivities = (agentId: string): AgentActivity[] => [
    {
      id: '1',
      agent_id: agentId,
      activity_type: 'task_completed',
      timestamp: '2026-07-28T10:30:00Z',
      task_name: 'Generate Status Report',
      actions: ['Monitored close progress', 'Generated status report'],
      confidence: 0.95,
    },
    {
      id: '2',
      agent_id: agentId,
      activity_type: 'task_completed',
      timestamp: '2026-07-28T09:15:00Z',
      task_name: 'Risk Analysis',
      actions: ['Identified 2 at-risk items', 'Generated recommendations'],
      confidence: 0.88,
    },
    {
      id: '3',
      agent_id: agentId,
      activity_type: 'task_started',
      timestamp: '2026-07-28T08:00:00Z',
      task_name: 'Daily Check-in',
      actions: [],
      confidence: 0,
    },
  ]

  const formatTimestamp = (ts: string) => {
    return new Date(ts).toLocaleString('en-US', {
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    })
  }

  const getActivityIcon = (type: string) => {
    switch (type) {
      case 'task_completed':
        return <CheckCircle2 className="w-4 h-4 text-green-500" />
      case 'task_started':
        return <Play className="w-4 h-4 text-blue-500" />
      case 'approval_requested':
        return <Clock className="w-4 h-4 text-yellow-500" />
      case 'error_encountered':
        return <AlertCircle className="w-4 h-4 text-red-500" />
      default:
        return <Activity className="w-4 h-4 text-gray-400" />
    }
  }

  const currentAgent = agents.find(a => a.agent_id === selectedAgent)

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">AI Agents</h1>
          <p className="text-gray-500">Finance AI agents powered by OpenHands</p>
        </div>
      </div>

      <div className="grid grid-cols-4 gap-6">
        {/* Agent List */}
        <div className="col-span-1 space-y-3">
          {agents.map((agent) => (
            <div
              key={agent.agent_id}
              onClick={() => setSelectedAgent(agent.agent_id)}
              className={`p-4 rounded-lg border cursor-pointer transition-all ${
                selectedAgent === agent.agent_id
                  ? 'border-primary-500 bg-primary-50'
                  : 'border-gray-200 bg-white hover:border-gray-300'
              }`}
            >
              <div className="flex items-center gap-3">
                <div className="p-2 bg-purple-100 rounded-lg">
                  <Bot className="w-5 h-5 text-purple-600" />
                </div>
                <div>
                  <p className="font-medium text-gray-900">{agent.name.replace(' Agent', '')}</p>
                  <p className="text-xs text-gray-500">{agent.capabilities.length} capabilities</p>
                </div>
              </div>
            </div>
          ))}
        </div>

        {/* Agent Details */}
        <div className="col-span-3 space-y-6">
          {currentAgent && (
            <>
              <div className="card">
                <div className="flex items-start justify-between mb-4">
                  <div className="flex items-center gap-4">
                    <div className="p-4 bg-purple-100 rounded-xl">
                      <Bot className="w-8 h-8 text-purple-600" />
                    </div>
                    <div>
                      <h2 className="text-xl font-bold text-gray-900">{currentAgent.name}</h2>
                      <p className="text-gray-500">{currentAgent.description}</p>
                    </div>
                  </div>
                  <button
                    onClick={() => executeAgent(currentAgent.agent_id)}
                    disabled={executing === currentAgent.agent_id}
                    className="btn btn-primary flex items-center gap-2"
                  >
                    {executing === currentAgent.agent_id ? (
                      <>
                        <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white"></div>
                        Executing...
                      </>
                    ) : (
                      <>
                        <Play className="w-4 h-4" />
                        Execute
                      </>
                    )}
                  </button>
                </div>

                <div className="grid grid-cols-2 gap-6">
                  <div>
                    <h4 className="text-sm font-medium text-gray-700 mb-2">Capabilities</h4>
                    <div className="flex flex-wrap gap-2">
                      {currentAgent.capabilities.map((cap) => (
                        <span key={cap} className="badge badge-info">
                          {cap.replace('_', ' ')}
                        </span>
                      ))}
                    </div>
                  </div>
                  <div>
                    <h4 className="text-sm font-medium text-gray-700 mb-2">Ontology Permissions</h4>
                    <div className="flex flex-wrap gap-2">
                      {currentAgent.ontology_permissions.map((perm) => (
                        <span key={perm} className="badge badge-success">
                          {perm}
                        </span>
                      ))}
                    </div>
                  </div>
                </div>
              </div>

              {/* Activity Feed */}
              <div className="card">
                <h3 className="text-lg font-semibold text-gray-900 mb-4">Recent Activity</h3>
                <div className="space-y-4">
                  {activities.map((activity) => (
                    <div key={activity.id} className="flex gap-4 p-4 bg-gray-50 rounded-lg">
                      <div className="mt-1">
                        {getActivityIcon(activity.activity_type)}
                      </div>
                      <div className="flex-1">
                        <div className="flex items-center justify-between">
                          <p className="font-medium text-gray-900">
                            {activity.task_name || activity.activity_type.replace('_', ' ')}
                          </p>
                          <span className="text-sm text-gray-500">
                            {formatTimestamp(activity.timestamp)}
                          </span>
                        </div>
                        {activity.actions.length > 0 && (
                          <ul className="mt-2 space-y-1">
                            {activity.actions.map((action, i) => (
                              <li key={i} className="text-sm text-gray-600 flex items-center gap-2">
                                <span className="w-1 h-1 bg-gray-400 rounded-full"></span>
                                {action}
                              </li>
                            ))}
                          </ul>
                        )}
                        {activity.confidence > 0 && (
                          <div className="mt-2 flex items-center gap-2">
                            <span className="text-sm text-gray-500">Confidence:</span>
                            <div className="flex items-center gap-2">
                              <div className="w-20 h-2 bg-gray-200 rounded-full overflow-hidden">
                                <div
                                  className="h-full bg-green-500 rounded-full"
                                  style={{ width: `${activity.confidence * 100}%` }}
                                />
                              </div>
                              <span className="text-sm font-medium text-green-600">
                                {(activity.confidence * 100).toFixed(0)}%
                              </span>
                            </div>
                          </div>
                        )}
                      </div>
                    </div>
                  ))}
                  {activities.length === 0 && (
                    <p className="text-center text-gray-500 py-8">No recent activity</p>
                  )}
                </div>
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  )
}
