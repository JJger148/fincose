import { useState } from 'react';
import { ChevronLeft, ChevronRight, Clock, Zap, Target, BookOpen, Users, Heart, Coffee, ArrowRight, Brain, Calendar, Info, X } from 'lucide-react';
import { PerformanceEvent, ProcessClass, BFOType, EnergyLevel, PROCESS_CLASS_COLORS, DEFAULT_ENERGY_CURVE, BFO_BUCKETS, Role } from './types';
import { SAMPLE_SCHEDULE, getEventsForDay, calculateTimeByClass } from './schedule';

const DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];

const PROCESS_CLASS_INFO: Record<ProcessClass, { name: string; description: string; icon: React.ReactNode; principle: string }> = {
  deep_work: { 
    name: 'Deep Work', 
    description: 'Distraction-free, cognitively demanding work that builds disposition/skill',
    icon: <Brain className="w-5 h-5" />,
    principle: 'Cal Newport - Deep Work Philosophies'
  },
  admin: { 
    name: 'Admin', 
    description: 'Shallow, logistical, low-cognitive-demand tasks — batched',
    icon: <Target className="w-5 h-5" />,
    principle: 'Batching & Buffers'
  },
  ritual: { 
    name: 'Ritual', 
    description: 'Fixed-structure recurring process: morning, shutdown, weekly review',
    icon: <Coffee className="w-5 h-5" />,
    principle: 'Morning & Shutdown Rituals'
  },
  recovery: { 
    name: 'Recovery', 
    description: 'Deliberate rest, exercise, unstructured time — restores energy',
    icon: <Heart className="w-5 h-5" />,
    principle: 'Energy Management & Circadian'
  },
  social: { 
    name: 'Social', 
    description: 'Meetings, family time, friends — processes that realize relational roles',
    icon: <Users className="w-5 h-5" />,
    principle: 'Role Balance & Lead Measures'
  },
  learning: { 
    name: 'Learning', 
    description: 'Reading, study, deliberate skill acquisition outside specific projects',
    icon: <BookOpen className="w-5 h-5" />,
    principle: 'Deep Work & Role Balance'
  },
  transition: { 
    name: 'Transition', 
    description: 'Deliberately empty buffer between context switches',
    icon: <ArrowRight className="w-5 h-5" />,
    principle: 'Batching & Buffers'
  },
};

const PRINCIPLES = [
  { id: '01', title: "Parkinson's Law & Time Boxing", bfo: ['process', 'temporal_region'] },
  { id: '02', title: 'Time Blocking & Calendar Theming', bfo: ['temporal_region', 'process'] },
  { id: '03', title: 'Deep Work Philosophies', bfo: ['process', 'quality', 'disposition'] },
  { id: '04', title: 'Shallow Work, Batching & Buffers', bfo: ['temporal_region'] },
  { id: '05', title: 'Rituals — Morning & Shutdown', bfo: ['process', 'process_boundary'] },
  { id: '06', title: 'Weekly & Quarterly Review', bfo: ['process', 'information_artifact'] },
  { id: '07', title: 'Habit Stacking & Implementation Intentions', bfo: ['disposition'] },
  { id: '08', title: 'Energy Management & Circadian', bfo: ['quality'] },
  { id: '09', title: 'Role Balance & Lead Measures', bfo: ['role'] },
];

export default function PerformanceOSCalendar() {
  const [selectedDay, setSelectedDay] = useState<string>('Monday');
  const [selectedEvent, setSelectedEvent] = useState<PerformanceEvent | null>(null);
  const [view, setView] = useState<'week' | 'day' | 'principles' | 'ontology'>('week');
  const [weekStart, setWeekStart] = useState<Date>(new Date('2026-07-06'));

  const events = getEventsForDay(selectedDay);
  const timeByClass = calculateTimeByClass();
  const totalMinutes = Object.values(timeByClass).reduce((a, b) => a + b, 0);

  const formatTime = (date: Date) => {
    return date.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit', hour12: false });
  };

  const getEnergyColor = (level: EnergyLevel) => {
    switch (level) {
      case 'high': return 'bg-red-500';
      case 'medium': return 'bg-yellow-400';
      case 'low': return 'bg-green-400';
    }
  };

  const getProcessClassIcon = (processClass?: ProcessClass) => {
    if (!processClass) return null;
    return PROCESS_CLASS_INFO[processClass]?.icon;
  };

  const navigateWeek = (direction: 'prev' | 'next') => {
    const newDate = new Date(weekStart);
    newDate.setDate(newDate.getDate() + (direction === 'next' ? 7 : -7));
    setWeekStart(newDate);
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-white border-b border-gray-200 sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="p-2 bg-indigo-100 rounded-lg">
                <Calendar className="w-6 h-6 text-indigo-600" />
              </div>
              <div>
                <h1 className="text-xl font-bold text-gray-900">Performance OS</h1>
                <p className="text-sm text-gray-500">BFO-Grounded Calendar System</p>
              </div>
            </div>
            
            {/* View Tabs */}
            <div className="flex gap-1 bg-gray-100 rounded-lg p-1">
              {(['week', 'day', 'principles', 'ontology'] as const).map((v) => (
                <button
                  key={v}
                  onClick={() => setView(v)}
                  className={`px-4 py-2 rounded-md text-sm font-medium transition-colors ${
                    view === v ? 'bg-white text-gray-900 shadow-sm' : 'text-gray-600 hover:text-gray-900'
                  }`}
                >
                  {v.charAt(0).toUpperCase() + v.slice(1)}
                </button>
              ))}
            </div>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 py-6">
        {view === 'week' && (
          <>
            {/* Week Navigation */}
            <div className="flex items-center justify-between mb-6">
              <div className="flex items-center gap-4">
                <button onClick={() => navigateWeek('prev')} className="p-2 hover:bg-gray-100 rounded-lg">
                  <ChevronLeft className="w-5 h-5" />
                </button>
                <div>
                  <h2 className="text-lg font-semibold">Week of {weekStart.toLocaleDateString('en-US', { month: 'long', day: 'numeric', year: 'numeric' })}</h2>
                  <p className="text-sm text-gray-500">BFO-Grounded Ideal Week</p>
                </div>
                <button onClick={() => navigateWeek('next')} className="p-2 hover:bg-gray-100 rounded-lg">
                  <ChevronRight className="w-5 h-5" />
                </button>
              </div>
              <div className="text-sm text-gray-500">
                {formatTime(weekStart)} - {formatTime(new Date(weekStart.getTime() + 7 * 24 * 60 * 60 * 1000))}
              </div>
            </div>

            {/* Day Selector */}
            <div className="flex gap-2 mb-6 overflow-x-auto pb-2">
              {DAYS.map((day) => {
                const dayEvents = getEventsForDay(day);
                const hasEvents = dayEvents.length > 0;
                return (
                  <button
                    key={day}
                    onClick={() => setSelectedDay(day)}
                    className={`px-4 py-2 rounded-lg font-medium whitespace-nowrap transition-colors ${
                      selectedDay === day
                        ? 'bg-indigo-600 text-white'
                        : hasEvents
                        ? 'bg-white text-gray-700 border border-gray-200 hover:border-indigo-300'
                        : 'bg-gray-100 text-gray-400'
                    }`}
                  >
                    {day.slice(0, 3)}
                  </button>
                );
              })}
            </div>

            {/* Day View */}
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
              {/* Schedule */}
              <div className="lg:col-span-2 bg-white rounded-xl shadow-sm border border-gray-200">
                <div className="p-4 border-b border-gray-200">
                  <h3 className="font-semibold text-gray-900">{selectedDay}'s Schedule</h3>
                  <p className="text-sm text-gray-500">BFO Process Class: temporal_region → process</p>
                </div>
                <div className="p-4 space-y-3 max-h-[600px] overflow-y-auto">
                  {events.length === 0 ? (
                    <p className="text-gray-400 text-center py-8">No events scheduled</p>
                  ) : (
                    events.map((event) => {
                      const colors = event.process_class ? PROCESS_CLASS_COLORS[event.process_class] : { bg: 'bg-gray-100', text: 'text-gray-800', border: 'border-gray-300' };
                      return (
                        <button
                          key={event.id}
                          onClick={() => setSelectedEvent(event)}
                          className={`w-full p-4 rounded-lg border-l-4 ${colors.border} ${colors.bg} hover:opacity-80 transition-opacity text-left`}
                        >
                          <div className="flex items-start justify-between">
                            <div className="flex items-center gap-3">
                              <span className="text-sm font-medium text-gray-600">
                                {formatTime(event.startTime)} - {formatTime(event.endTime)}
                              </span>
                              <span className="text-gray-300">|</span>
                              <span className="font-medium">{event.title}</span>
                            </div>
                            <div className="flex items-center gap-2">
                              {event.process_class && (
                                <span className={`px-2 py-1 rounded text-xs font-medium ${colors.text} bg-white/50`}>
                                  {event.process_class.replace('_', ' ')}
                                </span>
                              )}
                              {event.energy_required && (
                                <div className={`w-3 h-3 rounded-full ${getEnergyColor(event.energy_required)}`} title={`Energy: ${event.energy_required}`} />
                              )}
                            </div>
                          </div>
                          <div className="mt-2 flex items-center gap-4 text-sm text-gray-500">
                            {event.role && <span>Role: {event.role}</span>}
                            <span className="flex items-center gap-1">
                              <Clock className="w-3 h-3" />
                              {event.duration_minutes} min
                            </span>
                          </div>
                        </button>
                      );
                    })
                  )}
                </div>
              </div>

              {/* Day Stats & Energy */}
              <div className="space-y-6">
                {/* Time Distribution */}
                <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-4">
                  <h3 className="font-semibold text-gray-900 mb-4">Weekly Time Distribution</h3>
                  <div className="space-y-3">
                    {(Object.entries(timeByClass) as [ProcessClass, number][]).map(([processClass, minutes]) => {
                      const percentage = Math.round((minutes / totalMinutes) * 100);
                      const info = PROCESS_CLASS_INFO[processClass];
                      const colors = PROCESS_CLASS_COLORS[processClass];
                      return (
                        <div key={processClass}>
                          <div className="flex items-center justify-between text-sm mb-1">
                            <span className="flex items-center gap-2">
                              <span className={colors.text}>{info?.icon}</span>
                              <span className="font-medium">{info?.name}</span>
                            </span>
                            <span className="text-gray-500">{minutes} min ({percentage}%)</span>
                          </div>
                          <div className="h-2 bg-gray-100 rounded-full overflow-hidden">
                            <div
                              className={`h-full ${colors.bg.replace('bg-', 'bg-').replace('-100', '-500')} transition-all`}
                              style={{ width: `${percentage}%` }}
                            />
                          </div>
                        </div>
                      );
                    })}
                  </div>
                  <div className="mt-4 pt-4 border-t border-gray-100 text-sm text-gray-500">
                    Total: {Math.round(totalMinutes / 60)}h {totalMinutes % 60}m per week
                  </div>
                </div>

                {/* Energy Curve */}
                <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-4">
                  <h3 className="font-semibold text-gray-900 mb-4 flex items-center gap-2">
                    <Zap className="w-4 h-4 text-yellow-500" />
                    Circadian Energy Curve
                  </h3>
                  <div className="relative h-24">
                    <div className="absolute inset-0 flex items-end justify-between px-2">
                      {DEFAULT_ENERGY_CURVE.map((point, i) => (
                        <div key={point.hour} className="flex flex-col items-center">
                          <div
                            className={`w-6 rounded-t ${getEnergyColor(point.level)} transition-all`}
                            style={{ height: `${point.level === 'high' ? 80 : point.level === 'medium' ? 50 : 25}%` }}
                            title={`${point.hour}:00 - ${point.description}`}
                          />
                        </div>
                      ))}
                    </div>
                  </div>
                  <div className="flex justify-between text-xs text-gray-400 mt-2 px-2">
                    <span>6am</span>
                    <span>12pm</span>
                    <span>8pm</span>
                  </div>
                  <div className="mt-4 text-xs text-gray-500">
                    <p className="font-medium mb-1">BFO Quality: energy level</p>
                    <p>Peak: 8-11am (cortisol) | Dip: 1-3pm (post-lunch)</p>
                  </div>
                </div>

                {/* Quick Principles */}
                <div className="bg-indigo-50 rounded-xl border border-indigo-100 p-4">
                  <h3 className="font-semibold text-indigo-900 mb-3 flex items-center gap-2">
                    <Info className="w-4 h-4" />
                    Applied Principles
                  </h3>
                  <div className="space-y-2 text-sm">
                    <div className="flex items-start gap-2">
                      <span className="text-indigo-600 font-mono text-xs">01</span>
                      <span className="text-indigo-800">Time boxing: every block has a hard boundary</span>
                    </div>
                    <div className="flex items-start gap-2">
                      <span className="text-indigo-600 font-mono text-xs">02</span>
                      <span className="text-indigo-800">Calendar theming: day roles assigned by type</span>
                    </div>
                    <div className="flex items-start gap-2">
                      <span className="text-indigo-600 font-mono text-xs">08</span>
                      <span className="text-indigo-800">Deep work scheduled in high-energy windows</span>
                    </div>
                    <div className="flex items-start gap-2">
                      <span className="text-indigo-600 font-mono text-xs">04</span>
                      <span className="text-indigo-800">Admin batched, buffers between contexts</span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </>
        )}

        {view === 'day' && (
          <div className="space-y-6">
            <h2 className="text-2xl font-bold">Day View</h2>
            <p className="text-gray-500">Detailed view of a single day's schedule with full BFO metadata</p>
            {/* Day detail view would go here */}
            <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
              <p className="text-gray-400">Select a day from the week view to see detailed analysis.</p>
            </div>
          </div>
        )}

        {view === 'principles' && (
          <div className="space-y-6">
            <h2 className="text-2xl font-bold">Performance Principles</h2>
            <p className="text-gray-500">22 BFO-classified principles from the Performance OS</p>
            
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {PRINCIPLES.map((principle) => (
                <div key={principle.id} className="bg-white rounded-xl shadow-sm border border-gray-200 p-4 hover:border-indigo-300 transition-colors">
                  <div className="flex items-start gap-3">
                    <span className="px-2 py-1 bg-indigo-100 text-indigo-700 rounded font-mono text-sm">
                      {principle.id}
                    </span>
                    <h3 className="font-semibold text-gray-900">{principle.title}</h3>
                  </div>
                  <div className="mt-3 flex flex-wrap gap-1">
                    {principle.bfo.map((bfo) => (
                      <span key={bfo} className="px-2 py-0.5 bg-gray-100 text-gray-600 rounded text-xs">
                        {bfo}
                      </span>
                    ))}
                  </div>
                </div>
              ))}
            </div>

            <div className="bg-gradient-to-r from-indigo-50 to-purple-50 rounded-xl border border-indigo-100 p-6">
              <h3 className="font-semibold text-lg text-indigo-900 mb-2">Core BFO Pattern</h3>
              <p className="text-indigo-700">
                A calendar entry is never the process itself — it's an <strong>information artifact</strong> that <em>prescribes</em> a <strong>process</strong>, 
                to occur within a <strong>temporal region</strong>, at a <strong>site</strong>, performed by you (<strong>material entity</strong>) 
                while occupying a <strong>role</strong> and realizing a <strong>disposition</strong>.
              </p>
            </div>
          </div>
        )}

        {view === 'ontology' && (
          <div className="space-y-6">
            <h2 className="text-2xl font-bold">BFO 2020 Ontology</h2>
            <p className="text-gray-500">The seven-bucket modeling discipline applied to personal productivity</p>
            
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {BFO_BUCKETS.map((bucket) => (
                <div key={bucket.id} className="bg-white rounded-xl shadow-sm border border-gray-200 p-4">
                  <h3 className="font-semibold text-gray-900 mb-2">{bucket.name}</h3>
                  <p className="text-sm text-gray-600 mb-3">{bucket.description}</p>
                  <div className="flex flex-wrap gap-1">
                    {bucket.examples.map((ex) => (
                      <span key={ex} className="px-2 py-0.5 bg-gray-100 text-gray-600 rounded text-xs">
                        {ex}
                      </span>
                    ))}
                  </div>
                </div>
              ))}
            </div>

            <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
              <h3 className="font-semibold text-lg text-gray-900 mb-4">The Single Rule</h3>
              <blockquote className="border-l-4 border-indigo-500 pl-4 italic text-gray-700">
                "A calendar entry is never the process itself. The entry is an <strong>information artifact</strong> that prescribes a <strong>process</strong>, 
                to occur within a <strong>temporal region</strong>, at a <strong>site</strong>, performed by you (<strong>material entity</strong>) 
                while occupying a <strong>role</strong> and realizing a <strong>disposition</strong>."
              </blockquote>
              <p className="mt-4 text-sm text-gray-500">
                Source: <a href="https://github.com/BFO-ontology/BFO-2020" className="text-indigo-600 hover:underline">BFO 2020</a> — 
                ISO/IEC 21838-2 top-level ontology used across biomedical and industrial applications.
              </p>
            </div>
          </div>
        )}
      </div>

      {/* Event Modal */}
      {selectedEvent && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4">
          <div className="bg-white rounded-xl shadow-xl max-w-lg w-full max-h-[90vh] overflow-y-auto">
            <div className="p-6">
              <div className="flex items-start justify-between mb-4">
                <div>
                  <h3 className="text-xl font-bold text-gray-900">{selectedEvent.title}</h3>
                  <p className="text-sm text-gray-500">Process Capsule</p>
                </div>
                <button onClick={() => setSelectedEvent(null)} className="p-2 hover:bg-gray-100 rounded-lg">
                  <X className="w-5 h-5" />
                </button>
              </div>

              <div className="space-y-4">
                {/* Time */}
                <div className="flex items-center gap-3">
                  <Clock className="w-5 h-5 text-gray-400" />
                  <span>{formatTime(selectedEvent.startTime)} - {formatTime(selectedEvent.endTime)}</span>
                  <span className="text-gray-300">|</span>
                  <span>{selectedEvent.duration_minutes} minutes</span>
                </div>

                {/* BFO Classification */}
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label className="text-xs text-gray-500 uppercase">BFO Type</label>
                    <p className="font-medium">{selectedEvent.bfo_type}</p>
                  </div>
                  {selectedEvent.process_class && (
                    <div>
                      <label className="text-xs text-gray-500 uppercase">Process Class</label>
                      <p className="font-medium">{selectedEvent.process_class.replace('_', ' ')}</p>
                    </div>
                  )}
                  {selectedEvent.role && (
                    <div>
                      <label className="text-xs text-gray-500 uppercase">Role</label>
                      <p className="font-medium">{selectedEvent.role}</p>
                    </div>
                  )}
                  {selectedEvent.energy_required && (
                    <div>
                      <label className="text-xs text-gray-500 uppercase">Energy Required</label>
                      <div className="flex items-center gap-2">
                        <div className={`w-4 h-4 rounded-full ${getEnergyColor(selectedEvent.energy_required)}`} />
                        <span className="font-medium">{selectedEvent.energy_required}</span>
                      </div>
                    </div>
                  )}
                </div>

                {/* Description */}
                {selectedEvent.process_class && (
                  <div className="bg-gray-50 rounded-lg p-4">
                    <p className="text-sm text-gray-600">
                      {PROCESS_CLASS_INFO[selectedEvent.process_class]?.description}
                    </p>
                    <p className="text-xs text-gray-400 mt-2">
                      Based on: {PROCESS_CLASS_INFO[selectedEvent.process_class]?.principle}
                    </p>
                  </div>
                )}

                {/* Tags */}
                <div>
                  <label className="text-xs text-gray-500 uppercase">Tags</label>
                  <div className="flex flex-wrap gap-1 mt-1">
                    {selectedEvent.tags.map((tag) => (
                      <span key={tag} className="px-2 py-0.5 bg-indigo-100 text-indigo-700 rounded text-xs">
                        {tag}
                      </span>
                    ))}
                  </div>
                </div>

                {/* Metadata */}
                <div className="text-xs text-gray-400 pt-4 border-t">
                  <p>Created: {selectedEvent.created}</p>
                  <p>Status: {selectedEvent.status}</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
