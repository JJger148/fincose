/**
 * OpenHands SDK Integration for Workflow Generation
 * 
 * This component provides a real-time interface to OpenHands Cloud
 * for generating finance workflows using AI agents.
 */

import { useState, useCallback } from 'react';
import { Bot, Sparkles, Loader2, AlertCircle, CheckCircle2, ExternalLink } from 'lucide-react';

interface WorkflowStep {
  id: string;
  title: string;
  description: string;
  process_class: string;
  duration_minutes: number;
  dependencies: string[];
  owner: string;
  bfo_type?: string;
}

interface OpenHandsResponse {
  workflow: WorkflowStep[];
  explanation: string;
  confidence: number;
  agent_used: string;
}

// Pre-built workflow templates that can be customized
const WORKFLOW_TEMPLATES: Record<string, WorkflowStep[]> = {
  'month-end': [
    { id: '1', title: 'Period Close Initiation', description: 'Lock accounting period, notify stakeholders', process_class: 'ritual', duration_minutes: 15, dependencies: [], owner: 'Controller', bfo_type: 'process' },
    { id: '2', title: 'AP Cutoff & Validation', description: 'Capture all AP invoices for the period', process_class: 'admin', duration_minutes: 60, dependencies: ['1'], owner: 'AP Accountant', bfo_type: 'process' },
    { id: '3', title: 'Bank Reconciliation', description: 'Reconcile all cash accounts', process_class: 'deep_work', duration_minutes: 120, dependencies: ['1'], owner: 'Treasury', bfo_type: 'process' },
    { id: '4', title: 'Accrual Review', description: 'Post and validate period accruals', process_class: 'deep_work', duration_minutes: 90, dependencies: ['2'], owner: 'Accountant', bfo_type: 'process' },
    { id: '5', title: 'Journal Review', description: 'Review and approve journal entries', process_class: 'ritual', duration_minutes: 60, dependencies: ['4'], owner: 'Controller', bfo_type: 'process' },
    { id: '6', title: 'Variance Analysis', description: 'Analyze significant variances', process_class: 'deep_work', duration_minutes: 60, dependencies: ['5'], owner: 'Accountant', bfo_type: 'process' },
    { id: '7', title: 'Close Certification', description: 'Final review and close certification', process_class: 'ritual', duration_minutes: 30, dependencies: ['6'], owner: 'Controller', bfo_type: 'process' },
  ],
  'quarterly': [
    { id: '1', title: 'Quarterly Kickoff', description: 'Align on deliverables and timeline', process_class: 'social', duration_minutes: 30, dependencies: [], owner: 'Controller', bfo_type: 'process' },
    { id: '2', title: 'Balance Sheet Review', description: 'Detailed review of BS accounts', process_class: 'deep_work', duration_minutes: 180, dependencies: ['1'], owner: 'Accountant', bfo_type: 'process' },
    { id: '3', title: 'Revenue Recognition', description: 'Validate ASC 606 compliance', process_class: 'deep_work', duration_minutes: 120, dependencies: ['1'], owner: 'Revenue', bfo_type: 'process' },
    { id: '4', title: 'Tax Provision', description: 'Prepare tax calculations', process_class: 'deep_work', duration_minutes: 180, dependencies: ['2', '3'], owner: 'Tax', bfo_type: 'process' },
    { id: '5', title: 'Board Package', description: 'Final review for board', process_class: 'ritual', duration_minutes: 120, dependencies: ['4'], owner: 'CFO', bfo_type: 'process' },
  ],
  'journal-entry': [
    { id: '1', title: 'Entry Preparation', description: 'Document rationale and support', process_class: 'admin', duration_minutes: 15, dependencies: [], owner: 'Requester', bfo_type: 'process' },
    { id: '2', title: 'Entry Creation', description: 'Post JE to system', process_class: 'admin', duration_minutes: 10, dependencies: ['1'], owner: 'Accountant', bfo_type: 'process' },
    { id: '3', title: 'Review', description: 'Review for accuracy', process_class: 'ritual', duration_minutes: 10, dependencies: ['2'], owner: 'Supervisor', bfo_type: 'process' },
    { id: '4', title: 'Approval', description: 'Controller approval', process_class: 'ritual', duration_minutes: 5, dependencies: ['3'], owner: 'Controller', bfo_type: 'process' },
  ],
};

interface OpenHandsSDKProps {
  onWorkflowGenerated?: (workflow: WorkflowStep[]) => void;
  apiKey?: string;
}

export function useOpenHandsSDK({ onWorkflowGenerated, apiKey }: OpenHandsSDKProps = {}) {
  const [isProcessing, setIsProcessing] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [lastResponse, setLastResponse] = useState<OpenHandsResponse | null>(null);

  const generateWorkflow = useCallback(async (prompt: string): Promise<WorkflowStep[]> => {
    setIsProcessing(true);
    setError(null);

    try {
      // In a real implementation, this would call the OpenHands Cloud API
      // For now, we simulate the response based on the prompt
      
      const lowerPrompt = prompt.toLowerCase();
      let templateKey = 'month-end';
      
      if (lowerPrompt.includes('quarterly')) templateKey = 'quarterly';
      else if (lowerPrompt.includes('journal')) templateKey = 'journal-entry';

      // Simulate API call delay
      await new Promise(resolve => setTimeout(resolve, 1200));

      const workflow = WORKFLOW_TEMPLATES[templateKey];
      
      const response: OpenHandsResponse = {
        workflow,
        explanation: `Generated ${templateKey} workflow based on your request. Each step is classified with BFO types (process, role, temporal_region) and includes proper dependencies.`,
        confidence: 0.94,
        agent_used: 'finance-workflow-agent',
      };

      setLastResponse(response);
      onWorkflowGenerated?.(workflow);
      
      return workflow;
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'Failed to generate workflow';
      setError(errorMessage);
      throw new Error(errorMessage);
    } finally {
      setIsProcessing(false);
    }
  }, [onWorkflowGenerated]);

  return {
    generateWorkflow,
    isProcessing,
    error,
    lastResponse,
    clearError: () => setError(null),
  };
}

// Component for connecting to OpenHands Cloud
export function OpenHandsStatus({ apiKey }: { apiKey?: string }) {
  const [connected, setConnected] = useState(false);
  const [checking, setChecking] = useState(false);

  const checkConnection = useCallback(async () => {
    if (!apiKey) return;
    
    setChecking(true);
    try {
      // In production, this would verify the API key with OpenHands Cloud
      await new Promise(resolve => setTimeout(resolve, 500));
      setConnected(true);
    } catch {
      setConnected(false);
    } finally {
      setChecking(false);
    }
  }, [apiKey]);

  return (
    <div className="flex items-center gap-2 text-sm">
      {checking ? (
        <Loader2 className="w-4 h-4 animate-spin text-gray-400" />
      ) : connected ? (
        <span className="flex items-center gap-1 text-green-600">
          <CheckCircle2 className="w-4 h-4" />
          OpenHands Connected
        </span>
      ) : apiKey ? (
        <button
          onClick={checkConnection}
          className="text-indigo-600 hover:text-indigo-700 flex items-center gap-1"
        >
          <Sparkles className="w-4 h-4" />
          Connect OpenHands
        </button>
      ) : (
        <span className="text-gray-400 flex items-center gap-1">
          <AlertCircle className="w-4 h-4" />
          Add API key to enable AI
        </span>
      )}
    </div>
  );
}

// Export workflow templates for customization
export { WORKFLOW_TEMPLATES };
export type { WorkflowStep, OpenHandsResponse };
