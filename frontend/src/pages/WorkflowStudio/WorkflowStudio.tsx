import { useState, useRef, useEffect } from 'react';
import { Send, Bot, User, Loader2, Calendar, Clock, X, Sparkles, FileText, CheckCircle2, Link2 } from 'lucide-react';
import { useOpenHandsSDK, OpenHandsStatus, WORKFLOW_TEMPLATES, WorkflowStep } from './OpenHandsSDK';

interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  timestamp: Date;
  workflow?: WorkflowStep[];
}

const PROCESS_CLASS_COLORS: Record<string, { bg: string; border: string; label: string }> = {
  deep_work: { bg: 'bg-blue-50', border: 'border-blue-300', label: 'Deep Work' },
  admin: { bg: 'bg-gray-50', border: 'border-gray-300', label: 'Admin' },
  ritual: { bg: 'bg-green-50', border: 'border-green-300', label: 'Ritual' },
  social: { bg: 'bg-orange-50', border: 'border-orange-300', label: 'Social' },
};

const QUICK_PROMPTS = [
  'Generate month-end close workflow',
  'Create journal entry approval process',
  'Build quarterly close timeline',
  'Design audit preparation workflow',
];

export default function WorkflowStudio() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState('');
  const [currentWorkflow, setCurrentWorkflow] = useState<WorkflowStep[]>([]);
  const [showWorkflow, setShowWorkflow] = useState(false);
  const [apiKey, setApiKey] = useState('');
  const [showApiKeyInput, setShowApiKeyInput] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const { generateWorkflow, isProcessing, error, clearError } = useOpenHandsSDK({
    onWorkflowGenerated: (workflow) => {
      setCurrentWorkflow(workflow);
      setShowWorkflow(true);
    },
    apiKey,
  });

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleGenerate = async (prompt: string) => {
    clearError();
    
    const userMessage: Message = {
      id: Date.now().toString(),
      role: 'user',
      content: prompt,
      timestamp: new Date(),
    };
    setMessages(prev => [...prev, userMessage]);

    try {
      const workflow = await generateWorkflow(prompt);
      
      const assistantMessage: Message = {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: `Generated workflow with ${workflow.length} steps. Each step is classified with BFO types (process, role) and includes proper dependencies for execution.`,
        timestamp: new Date(),
        workflow,
      };
      
      setMessages(prev => [...prev, assistantMessage]);
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'Failed to generate workflow';
      setMessages(prev => [...prev, {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: `Error: ${errorMessage}`,
        timestamp: new Date(),
      }]);
    }
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (input.trim() && !isProcessing) {
      handleGenerate(input.trim());
      setInput('');
    }
  };

  const handleQuickPrompt = (prompt: string) => {
    handleGenerate(prompt);
  };

  const getTotalDuration = () => {
    return currentWorkflow.reduce((sum, step) => sum + step.duration_minutes, 0);
  };

  const getDependencyCount = (stepId: string) => {
    return currentWorkflow.filter(s => s.dependencies.includes(stepId)).length;
  };

  return (
    <div className="flex h-[calc(100vh-8rem)] bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden">
      {/* Left Panel - Chat */}
      <div className="w-1/2 border-r border-gray-200 flex flex-col">
        <div className="p-4 border-b border-gray-200 bg-gradient-to-r from-indigo-50 to-white">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="p-2 bg-indigo-100 rounded-lg">
                <Sparkles className="w-5 h-5 text-indigo-600" />
              </div>
              <div>
                <h2 className="font-semibold text-gray-900">Workflow Studio</h2>
                <p className="text-xs text-gray-500">Powered by OpenHands SDK</p>
              </div>
            </div>
            <div className="flex items-center gap-2">
              <OpenHandsStatus apiKey={apiKey} />
              <button
                onClick={() => setShowApiKeyInput(!showApiKeyInput)}
                className="p-2 hover:bg-indigo-100 rounded-lg transition-colors"
                title="Configure API Key"
              >
                <Link2 className="w-4 h-4 text-indigo-600" />
              </button>
            </div>
          </div>
          {showApiKeyInput && (
            <div className="mt-3 flex gap-2">
              <input
                type="password"
                value={apiKey}
                onChange={(e) => setApiKey(e.target.value)}
                placeholder="Enter OpenHands API Key"
                className="flex-1 px-3 py-1.5 text-sm border border-gray-300 rounded focus:outline-none focus:ring-2 focus:ring-indigo-500"
              />
              <button
                onClick={() => setShowApiKeyInput(false)}
                className="px-3 py-1.5 text-sm bg-indigo-600 text-white rounded hover:bg-indigo-700"
              >
                Save
              </button>
            </div>
          )}
        </div>

        {/* Messages */}
        <div className="flex-1 overflow-y-auto p-4 space-y-4">
          {messages.length === 0 && (
            <div className="text-center py-8">
              <Bot className="w-12 h-12 text-gray-300 mx-auto mb-4" />
              <p className="text-gray-500 mb-6">Describe a finance workflow and I'll generate it</p>
              <div className="flex flex-wrap gap-2 justify-center">
                {QUICK_PROMPTS.map((prompt) => (
                  <button
                    key={prompt}
                    onClick={() => handleQuickPrompt(prompt)}
                    className="px-3 py-1.5 bg-gray-100 hover:bg-gray-200 rounded-full text-sm text-gray-700 transition-colors"
                  >
                    {prompt}
                  </button>
                ))}
              </div>
            </div>
          )}
          
          {messages.map((message) => (
            <div key={message.id} className={`flex gap-3 ${message.role === 'user' ? 'flex-row-reverse' : ''}`}>
              <div className={`flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center ${
                message.role === 'user' ? 'bg-indigo-600' : 'bg-gray-100'
              }`}>
                {message.role === 'user' ? (
                  <User className="w-4 h-4 text-white" />
                ) : (
                  <Bot className="w-4 h-4 text-gray-600" />
                )}
              </div>
              <div className={`flex-1 ${message.role === 'user' ? 'text-right' : ''}`}>
                <div className={`inline-block p-3 rounded-lg ${
                  message.role === 'user' 
                    ? 'bg-indigo-600 text-white' 
                    : 'bg-gray-100 text-gray-800'
                }`}>
                  <p className="text-sm whitespace-pre-wrap">{message.content}</p>
                </div>
                <p className="text-xs text-gray-400 mt-1">
                  {message.timestamp.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                </p>
              </div>
            </div>
          ))}
          
          {isLoading && (
            <div className="flex gap-3">
              <div className="flex-shrink-0 w-8 h-8 rounded-full bg-gray-100 flex items-center justify-center">
                <Bot className="w-4 h-4 text-gray-600" />
              </div>
              <div className="bg-gray-100 rounded-lg p-3">
                <div className="flex items-center gap-2 text-gray-500">
                  <Loader2 className="w-4 h-4 animate-spin" />
                  <span className="text-sm">Generating workflow...</span>
                </div>
              </div>
            </div>
          )}
          
          <div ref={messagesEndRef} />
        </div>

        {/* Input */}
        <form onSubmit={handleSubmit} className="p-4 border-t border-gray-200">
          <div className="flex gap-2">
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Describe the workflow you need..."
              className="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
              disabled={isLoading}
            />
            <button
              type="submit"
              disabled={!input.trim() || isLoading}
              className="px-4 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
            >
              <Send className="w-5 h-5" />
            </button>
          </div>
        </form>
      </div>

      {/* Right Panel - Workflow Visualization */}
      <div className="w-1/2 flex flex-col bg-gray-50">
        <div className="p-4 border-b border-gray-200 bg-white">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <FileText className="w-5 h-5 text-gray-600" />
              <h3 className="font-semibold text-gray-900">Generated Workflow</h3>
            </div>
            {showWorkflow && (
              <button
                onClick={() => setShowWorkflow(false)}
                className="p-1 hover:bg-gray-100 rounded"
              >
                <X className="w-4 h-4" />
              </button>
            )}
          </div>
        </div>

        <div className="flex-1 overflow-y-auto p-4">
          {!showWorkflow ? (
            <div className="flex flex-col items-center justify-center h-full text-center">
              <Calendar className="w-16 h-16 text-gray-300 mb-4" />
              <p className="text-gray-500">Your generated workflow will appear here</p>
            </div>
          ) : (
            <div className="space-y-3">
              {/* Summary */}
              <div className="bg-white rounded-lg p-4 border border-gray-200 mb-4">
                <div className="grid grid-cols-3 gap-4 text-center">
                  <div>
                    <p className="text-2xl font-bold text-indigo-600">{currentWorkflow.length}</p>
                    <p className="text-xs text-gray-500">Steps</p>
                  </div>
                  <div>
                    <p className="text-2xl font-bold text-indigo-600">{Math.round(getTotalDuration() / 60)}h</p>
                    <p className="text-xs text-gray-500">Duration</p>
                  </div>
                  <div>
                    <p className="text-2xl font-bold text-indigo-600">
                      {currentWorkflow.filter(s => s.dependencies.length === 0).length}
                    </p>
                    <p className="text-xs text-gray-500">Start Tasks</p>
                  </div>
                </div>
              </div>

              {/* Steps */}
              {currentWorkflow.map((step, index) => {
                const colors = PROCESS_CLASS_COLORS[step.process_class] || PROCESS_CLASS_COLORS.admin;
                const depCount = getDependencyCount(step.id);
                
                return (
                  <div
                    key={step.id}
                    className={`${colors.bg} border-l-4 ${colors.border} rounded-r-lg p-3`}
                  >
                    <div className="flex items-start justify-between">
                      <div className="flex-1">
                        <div className="flex items-center gap-2">
                          <span className="flex items-center justify-center w-6 h-6 bg-white rounded-full text-xs font-bold text-gray-600 border border-gray-300">
                            {index + 1}
                          </span>
                          <h4 className="font-medium text-gray-900">{step.title}</h4>
                        </div>
                        <p className="text-sm text-gray-600 mt-1 ml-8">{step.description}</p>
                        <div className="flex items-center gap-3 mt-2 ml-8 text-xs text-gray-500">
                          <span className="flex items-center gap-1">
                            <Clock className="w-3 h-3" />
                            {step.duration_minutes} min
                          </span>
                          <span>Owner: {step.owner}</span>
                          {step.dependencies.length > 0 && (
                            <span className="text-orange-600">
                              Depends on: {step.dependencies.length} step(s)
                            </span>
                          )}
                          {depCount > 0 && (
                            <span className="text-green-600 flex items-center gap-1">
                              <CheckCircle2 className="w-3 h-3" />
                              {depCount} dependent(s)
                            </span>
                          )}
                        </div>
                      </div>
                      <span className={`px-2 py-1 bg-white rounded text-xs font-medium ${colors.border.replace('border-', 'text-').replace('-300', '-700')}`}>
                        {colors.label}
                      </span>
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
