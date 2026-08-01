import { BrowserRouter, Routes, Route, Link, useLocation } from 'react-router-dom'
import { LayoutDashboard, Calendar, Users, Bot, Shield, FileText, Activity, Zap } from 'lucide-react'
import Dashboard from './pages/Dashboard'
import CalendarPage from './pages/Calendar'
import AgentsPage from './pages/Agents'
import GovernancePage from './pages/Governance'
import WorkflowsPage from './pages/Workflows'
import { PerformanceOSCalendar } from './pages/PerformanceOS'
import clsx from 'clsx'

function Navigation() {
  const location = useLocation()
  
  const navItems = [
    { path: '/', label: 'Dashboard', icon: LayoutDashboard },
    { path: '/calendar', label: 'Calendar', icon: Calendar },
    { path: '/performance', label: 'Performance OS', icon: Zap },
    { path: '/agents', label: 'AI Agents', icon: Bot },
    { path: '/workflows', label: 'Workflows', icon: Activity },
    { path: '/governance', label: 'Governance', icon: Shield },
  ]
  
  return (
    <nav className="bg-white border-b border-gray-200">
      <div className="max-w-7xl mx-auto px-4">
        <div className="flex h-16 items-center justify-between">
          <div className="flex items-center gap-8">
            <Link to="/" className="flex items-center gap-2">
              <div className="w-8 h-8 bg-primary-600 rounded-lg flex items-center justify-center">
                <FileText className="w-5 h-5 text-white" />
              </div>
              <span className="font-bold text-xl text-gray-900">FinClose OS</span>
            </Link>
            
            <div className="flex gap-1">
              {navItems.map((item) => {
                const Icon = item.icon
                const isActive = location.pathname === item.path
                return (
                  <Link
                    key={item.path}
                    to={item.path}
                    className={clsx(
                      'flex items-center gap-2 px-3 py-2 rounded-md text-sm font-medium transition-colors',
                      isActive
                        ? 'bg-primary-50 text-primary-700'
                        : 'text-gray-600 hover:bg-gray-50 hover:text-gray-900'
                    )}
                  >
                    <Icon className="w-4 h-4" />
                    {item.label}
                  </Link>
                )
              })}
            </div>
          </div>
          
          <div className="flex items-center gap-4">
            <div className="text-sm text-gray-500">
              July 2026 Close
            </div>
            <div className="flex items-center gap-2">
              <div className="w-8 h-8 bg-primary-100 rounded-full flex items-center justify-center">
                <span className="text-sm font-medium text-primary-700">JD</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </nav>
  )
}

function App() {
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-gray-50">
        <Navigation />
        <main className="max-w-7xl mx-auto px-4 py-6">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/calendar" element={<CalendarPage />} />
            <Route path="/performance" element={<PerformanceOSCalendar />} />
            <Route path="/agents" element={<AgentsPage />} />
            <Route path="/workflows" element={<WorkflowsPage />} />
            <Route path="/governance" element={<GovernancePage />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  )
}

export default App
