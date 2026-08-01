# FinClose OS - Semantic Finance Close Operating System

An enterprise-grade AI-enabled finance operations platform that manages month-end close processes using:

- **BFO 2020** as the semantic model
- **Temporal workflow calendar** as the operational control layer
- **OpenHands SDK agents** as autonomous finance assistants
- **Agent observability/governance** layer

The system behaves like a modern Controller operating system with controlled financial processes featuring human accountability, AI-assisted execution, auditability, explainability, and workflow governance.

## Architecture

```
                    Finance Users
                         |
                         |
                 Web Application UI
                         |
                         |
              Finance Close Calendar
                         |
        ---------------------------------
        |                               |
 Workflow Orchestrator          Agent Manager
        |                               |
        -------- Semantic Layer --------
                         |
                  BFO 2020 Ontology
                         |
        ---------------------------------
        |              |                |
       ERP            Data          Documents
    Connectors      Warehouse      Evidence Store

                         |
                  OpenHands Agents
                         |
                   Governance Layer
          Agent Monitoring / Audit / Governance
```

## Features

### 1. BFO 2020 Ontology Layer

Every activity is represented as:
- A planned process occurrence
- Performed by an agent or human role
- During a temporal interval
- Producing information artifacts
- Subject to controls

**Entity Types:**
- Material Entities: Company, Legal Entity, Business Unit, Bank Account, Customer, Vendor, Employee, Account
- Roles: Accountant, Controller, Reviewer, Approver, Auditor, Agent
- Processes: Month End Close, Reconciliation, Journal Review, Variance Analysis, Financial Reporting, Audit Support
- Information Content Entities: Accounting Policy, Close Checklist, Journal Entry, Reconciliation Report, Variance Explanation, Approval Record, Audit Evidence
- Temporal Entities: Fiscal Period, Close Window, Task Deadline

### 1.5 Performance OS Integration

**BFO-Grounded Personal Productivity System**

Integrated from [performance-os](https://github.com/JJger148/performance-os) with 22 researched principles:

**7 Process Classes:**
- `deep_work` - Distraction-free, cognitively demanding work (Blue)
- `admin` - Shallow, logistical, low-cognitive-demand tasks (Gray)
- `ritual` - Fixed-structure recurring process (Green)
- `recovery` - Deliberate rest, exercise, unstructured time (Teal)
- `social` - Meetings, family time, friends (Orange)
- `learning` - Reading, study, deliberate skill acquisition (Purple)
- `transition` - Buffer between context switches (Pink)

**Key Principles Applied:**
- Parkinson's Law & Time Boxing (hard boundaries)
- Time Blocking & Calendar Theming
- Deep Work Philosophies
- Shallow Work Batching & Buffers
- Morning & Shutdown Rituals
- Weekly & Quarterly Review
- Energy Management & Circadian Scheduling
- Role Balance & Lead Measures

### 2. Semantic Calendar System

Each calendar item references ontology objects:
- Process type with semantic meaning
- Performed by and reviewed by roles
- Temporal boundaries (start_time, due_time)
- Required outputs and controls
- AI agent assignment

### 3. Workflow Engine

Process templates with:
- Task definitions with dependencies
- Automatic state management
- Escalation rules
- Approval workflows

### 4. AI Agents (OpenHands SDK)

**Close Manager Agent**
- Monitors close progress
- Identifies delays and risks
- Summarizes status
- Communicates recommendations

**Reconciliation Agent**
- Retrieves balances from multiple sources
- Matches transactions
- Identifies exceptions above materiality
- Prepares reconciliation packages

**Variance Analysis Agent**
- Analyzes GL account changes
- Identifies variance drivers
- Quantifies impact of each driver
- Generates explanations

**Audit Evidence Agent**
- Collects supporting documentation
- Verifies evidence completeness
- Prepares audit packages
- Checks controls execution

### 5. Agent Governance (Monid-style)

Every agent action creates:
```json
{
  "agent_id": "Revenue_Agent",
  "process": "Revenue Close",
  "ontology_objects_used": ["Revenue Process", "Customer Entity", "Contract Artifact"],
  "actions_taken": ["Retrieved invoices", "Analyzed transactions"],
  "confidence": 0.94,
  "human_approval_required": true
}
```

### 6. Finance Connectors

Integration framework supporting:
- ERP systems (General Ledger, Chart of Accounts, Journals, Trial Balance)
- Subsystems (AP, AR, Payroll, Fixed Assets, Billing, Bank Data)

### 7. Security Model

Role-based access control with roles:
- CFO
- Controller
- Accounting Manager
- Accountant
- Auditor
- AI Agent

Agents have restricted permissions - they can prepare but not approve their own work.

### 8. Audit Trail

Every action produces:
- Who
- What
- When
- Why
- Using which data
- Using which ontology concepts
- Approved by whom

## Deployment

### Convex Deployment (Current)

**Live URL**: https://ceaseless-lynx-990.eu-west-1.convex.cloud

The application is deployed to Convex with the following components:
- Backend: Convex functions (TypeScript)
- Frontend: Static build served via Convex

**Deploy to your Convex project:**
```bash
cd /workspace/project/frontend
export CONVEX_DEPLOY_KEY='your-convex-deploy-key'
npx convex deploy --preview-name fincose --cmd "npm run build" --cmd-url-env-var-name VITE_CONVEX_URL
```

### Local Development

**Frontend:**
```bash
cd /workspace/project/frontend
npm install
npm run dev
```

**Backend (Python/FastAPI alternative):**
```bash
cd /workspace/project
pip install -e .
uvicorn app.main:app --reload --port 8000
```

The frontend will be available at http://localhost:3000 and proxies API requests to the backend at http://localhost:8000.

## API Endpoints

### Health
- `GET /api/v1/health` - Health check

### Close Calendar
- `GET /api/v1/close/progress/{year}/{month}` - Get close progress
- `POST /api/v1/calendar/items` - Create calendar item
- `GET /api/v1/calendar/items/{year}/{month}` - Get calendar items
- `PATCH /api/v1/calendar/items/{id}/status` - Update item status

### AI Agents
- `GET /api/v1/agents` - List all agents
- `POST /api/v1/agents/execute` - Execute an agent
- `GET /api/v1/agents/{id}/activities` - Get agent activities
- `GET /api/v1/agents/{id}/metrics` - Get agent metrics

### Workflows
- `GET /api/v1/workflows/templates` - List workflow templates
- `POST /api/v1/workflows/instances` - Start workflow instance
- `GET /api/v1/workflows/instances/{id}` - Get workflow instance
- `GET /api/v1/workflows/tasks/ready` - Get ready tasks

### Governance
- `GET /api/v1/governance/report` - Get governance report
- `GET /api/v1/governance/approvals/pending` - Get pending approvals
- `POST /api/v1/governance/approvals/{id}/approve` - Approve activity
- `POST /api/v1/governance/approvals/{id}/deny` - Deny activity

### Dashboard
- `GET /api/v1/dashboard/{year}/{month}` - Get controller dashboard

### Questions
- `POST /api/v1/questions` - Ask finance questions

## Example Questions

The system can answer:
- "What is the status of July close?"
- "Why is close delayed?"
- "What evidence supports this balance?"
- "Which controls were executed?"
- "What did the AI agent do?"

## Project Structure

```
/workspace/project/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── main.py
│   ├── api/
│   │   ├── routes.py
│   │   └── deps.py
│   ├── core/
│   │   ├── security.py
│   │   └── audit.py
│   ├── ontology/
│   │   └── models.py
│   ├── calendar/
│   │   ├── models.py
│   │   └── service.py
│   ├── workflow/
│   │   ├── models.py
│   │   ├── engine.py
│   │   └── templates.py
│   ├── agents/
│   │   ├── base.py
│   │   ├── close_manager.py
│   │   ├── reconciliation.py
│   │   ├── variance_analysis.py
│   │   └── audit_evidence.py
│   ├── governance/
│   │   ├── monitor.py
│   │   └── audit.py
│   └── connectors/
│       ├── base.py
│       └── erp.py
├── frontend/
│   ├── src/
│   │   ├── App.tsx
│   │   ├── main.tsx
│   │   ├── index.css
│   │   └── pages/
│   │       ├── Dashboard.tsx
│   │       ├── Calendar.tsx
│   │       ├── Agents.tsx
│   │       ├── Governance.tsx
│   │       └── Workflows.tsx
│   └── package.json
├── tests/
├── pyproject.toml
└── README.md
```

## Acceptance Criteria

The system is successful when:

1. ✅ A Controller can open the calendar and know whether close will finish on time.
2. ✅ Every close activity has semantic meaning, ownership, evidence, and controls.
3. ✅ AI agents can execute accounting preparation activities.
4. ✅ Humans approve financially significant decisions.
5. ✅ Every AI action is explainable and auditable.
6. ✅ The system can answer: "Why is close delayed?", "What evidence supports this balance?", "Which controls were executed?", "What did the AI agent do?"

## License

MIT
