import { PerformanceEvent, ProcessClass, EnergyLevel, Role, PROCESS_CLASS_COLORS } from './types';

// Sample ideal week schedule based on performance-os principles
export const SAMPLE_SCHEDULE: PerformanceEvent[] = [
  // Monday
  { id: 'mon-1', title: 'Morning Ritual', bfo_type: 'process', process_class: 'ritual', role: 'self', energy_required: 'medium', duration_minutes: 30, status: 'active', created: '2026-07-02', tags: ['ritual', 'morning'], startTime: new Date('2026-07-06T06:00:00'), endTime: new Date('2026-07-06T06:30:00'), day: 'Monday' },
  { id: 'mon-2', title: 'Breakfast & Transition', bfo_type: 'process', process_class: 'transition', role: 'self', energy_required: 'low', duration_minutes: 30, status: 'active', created: '2026-07-02', tags: ['transition'], startTime: new Date('2026-07-06T06:30:00'), endTime: new Date('2026-07-06T07:00:00'), day: 'Monday' },
  { id: 'mon-3', title: 'Deep Work — Priority Project', bfo_type: 'process', process_class: 'deep_work', role: 'founder', energy_required: 'high', duration_minutes: 120, status: 'active', created: '2026-07-02', tags: ['deep-work', 'founder'], startTime: new Date('2026-07-06T07:00:00'), endTime: new Date('2026-07-06T09:00:00'), day: 'Monday' },
  { id: 'mon-4', title: 'Buffer', bfo_type: 'process', process_class: 'transition', role: 'self', energy_required: 'low', duration_minutes: 15, status: 'active', created: '2026-07-02', tags: ['buffer'], startTime: new Date('2026-07-06T09:00:00'), endTime: new Date('2026-07-06T09:15:00'), day: 'Monday' },
  { id: 'mon-5', title: 'Admin Batch — Email & Quick Tasks', bfo_type: 'process', process_class: 'admin', role: 'founder', energy_required: 'low', duration_minutes: 45, status: 'active', created: '2026-07-02', tags: ['admin', 'batched'], startTime: new Date('2026-07-06T09:15:00'), endTime: new Date('2026-07-06T10:00:00'), day: 'Monday' },
  { id: 'mon-6', title: 'Weekly Planning & Founder Admin', bfo_type: 'process', process_class: 'admin', role: 'founder', energy_required: 'medium', duration_minutes: 120, status: 'active', created: '2026-07-02', tags: ['planning', 'admin'], startTime: new Date('2026-07-06T10:00:00'), endTime: new Date('2026-07-06T12:00:00'), day: 'Monday' },
  { id: 'mon-7', title: 'Lunch & Walk', bfo_type: 'process', process_class: 'recovery', role: 'self', energy_required: 'low', duration_minutes: 60, status: 'active', created: '2026-07-02', tags: ['recovery', 'health'], startTime: new Date('2026-07-06T12:00:00'), endTime: new Date('2026-07-06T13:00:00'), day: 'Monday' },
  { id: 'mon-8', title: 'Team Meetings', bfo_type: 'process', process_class: 'social', role: 'founder', energy_required: 'medium', duration_minutes: 105, status: 'active', created: '2026-07-02', tags: ['social', 'meetings'], startTime: new Date('2026-07-06T13:15:00'), endTime: new Date('2026-07-06T15:00:00'), day: 'Monday' },
  { id: 'mon-9', title: 'Shutdown Ritual', bfo_type: 'process', process_class: 'ritual', role: 'self', energy_required: 'low', duration_minutes: 30, status: 'active', created: '2026-07-02', tags: ['ritual', 'shutdown'], startTime: new Date('2026-07-06T16:30:00'), endTime: new Date('2026-07-06T17:00:00'), day: 'Monday' },
  { id: 'mon-10', title: 'Family Time', bfo_type: 'process', process_class: 'social', role: 'family', energy_required: 'low', duration_minutes: 60, status: 'active', created: '2026-07-02', tags: ['social', 'family'], startTime: new Date('2026-07-06T18:00:00'), endTime: new Date('2026-07-06T19:00:00'), day: 'Monday' },
  
  // Tuesday - Deep Work Focus
  { id: 'tue-1', title: 'Morning Ritual', bfo_type: 'process', process_class: 'ritual', role: 'self', energy_required: 'medium', duration_minutes: 30, status: 'active', created: '2026-07-02', tags: ['ritual', 'morning'], startTime: new Date('2026-07-07T06:00:00'), endTime: new Date('2026-07-07T06:30:00'), day: 'Tuesday' },
  { id: 'tue-2', title: 'Deep Work — Priority Project', bfo_type: 'process', process_class: 'deep_work', role: 'writer', energy_required: 'high', duration_minutes: 120, status: 'active', created: '2026-07-02', tags: ['deep-work', 'writing'], startTime: new Date('2026-07-07T07:00:00'), endTime: new Date('2026-07-07T09:00:00'), day: 'Tuesday' },
  { id: 'tue-3', title: 'Deep Work — Secondary Project', bfo_type: 'process', process_class: 'deep_work', role: 'writer', energy_required: 'high', duration_minutes: 120, status: 'active', created: '2026-07-02', tags: ['deep-work', 'writing'], startTime: new Date('2026-07-07T10:00:00'), endTime: new Date('2026-07-07T12:00:00'), day: 'Tuesday' },
  { id: 'tue-4', title: 'Deep Work — Skill Building', bfo_type: 'process', process_class: 'deep_work', role: 'writer', energy_required: 'high', duration_minutes: 150, status: 'active', created: '2026-07-02', tags: ['deep-work', 'learning'], startTime: new Date('2026-07-07T14:30:00'), endTime: new Date('2026-07-07T16:30:00'), day: 'Tuesday' },
  { id: 'tue-5', title: 'Exercise', bfo_type: 'process', process_class: 'recovery', role: 'athlete', energy_required: 'medium', duration_minutes: 60, status: 'active', created: '2026-07-02', tags: ['recovery', 'athletic'], startTime: new Date('2026-07-07T18:00:00'), endTime: new Date('2026-07-07T19:00:00'), day: 'Tuesday' },
  
  // Wednesday - Meeting Day
  { id: 'wed-1', title: 'Morning Ritual', bfo_type: 'process', process_class: 'ritual', role: 'self', energy_required: 'medium', duration_minutes: 30, status: 'active', created: '2026-07-02', tags: ['ritual', 'morning'], startTime: new Date('2026-07-08T06:00:00'), endTime: new Date('2026-07-08T06:30:00'), day: 'Wednesday' },
  { id: 'wed-2', title: 'Deep Work — Priority Project', bfo_type: 'process', process_class: 'deep_work', role: 'founder', energy_required: 'high', duration_minutes: 120, status: 'active', created: '2026-07-02', tags: ['deep-work', 'founder'], startTime: new Date('2026-07-08T07:00:00'), endTime: new Date('2026-07-08T09:00:00'), day: 'Wednesday' },
  { id: 'wed-3', title: 'Meetings Block', bfo_type: 'process', process_class: 'social', role: 'founder', energy_required: 'medium', duration_minutes: 180, status: 'active', created: '2026-07-02', tags: ['social', 'meetings'], startTime: new Date('2026-07-08T09:15:00'), endTime: new Date('2026-07-08T12:00:00'), day: 'Wednesday' },
  { id: 'wed-4', title: 'Meetings Block', bfo_type: 'process', process_class: 'social', role: 'founder', energy_required: 'medium', duration_minutes: 165, status: 'active', created: '2026-07-02', tags: ['social', 'meetings'], startTime: new Date('2026-07-08T13:15:00'), endTime: new Date('2026-07-08T16:00:00'), day: 'Wednesday' },
  { id: 'wed-5', title: 'Friends / Social', bfo_type: 'process', process_class: 'social', role: 'friend', energy_required: 'low', duration_minutes: 60, status: 'active', created: '2026-07-02', tags: ['social', 'friends'], startTime: new Date('2026-07-08T18:30:00'), endTime: new Date('2026-07-08T19:30:00'), day: 'Wednesday' },
  
  // Thursday - Learning Day
  { id: 'thu-1', title: 'Morning Ritual', bfo_type: 'process', process_class: 'ritual', role: 'self', energy_required: 'medium', duration_minutes: 30, status: 'active', created: '2026-07-02', tags: ['ritual', 'morning'], startTime: new Date('2026-07-09T06:00:00'), endTime: new Date('2026-07-09T06:30:00'), day: 'Thursday' },
  { id: 'thu-2', title: 'Deep Work — Priority Project', bfo_type: 'process', process_class: 'deep_work', role: 'writer', energy_required: 'high', duration_minutes: 120, status: 'active', created: '2026-07-02', tags: ['deep-work', 'writing'], startTime: new Date('2026-07-09T07:00:00'), endTime: new Date('2026-07-09T09:00:00'), day: 'Thursday' },
  { id: 'thu-3', title: 'Learning Block — Reading & Study', bfo_type: 'process', process_class: 'learning', role: 'self', energy_required: 'medium', duration_minutes: 120, status: 'active', created: '2026-07-02', tags: ['learning', 'reading'], startTime: new Date('2026-07-09T10:00:00'), endTime: new Date('2026-07-09T12:00:00'), day: 'Thursday' },
  { id: 'thu-4', title: 'Learning Block — Applied Practice', bfo_type: 'process', process_class: 'learning', role: 'self', energy_required: 'medium', duration_minutes: 105, status: 'active', created: '2026-07-02', tags: ['learning', 'practice'], startTime: new Date('2026-07-09T13:15:00'), endTime: new Date('2026-07-09T15:00:00'), day: 'Thursday' },
  { id: 'thu-5', title: 'Athlete Training', bfo_type: 'process', process_class: 'recovery', role: 'athlete', energy_required: 'medium', duration_minutes: 60, status: 'active', created: '2026-07-02', tags: ['recovery', 'athletic'], startTime: new Date('2026-07-09T18:00:00'), endTime: new Date('2026-07-09T19:00:00'), day: 'Thursday' },
  
  // Friday - Admin & Review
  { id: 'fri-1', title: 'Morning Ritual', bfo_type: 'process', process_class: 'ritual', role: 'self', energy_required: 'medium', duration_minutes: 30, status: 'active', created: '2026-07-02', tags: ['ritual', 'morning'], startTime: new Date('2026-07-10T06:00:00'), endTime: new Date('2026-07-10T06:30:00'), day: 'Friday' },
  { id: 'fri-2', title: 'Deep Work — Priority Project', bfo_type: 'process', process_class: 'deep_work', role: 'founder', energy_required: 'high', duration_minutes: 90, status: 'active', created: '2026-07-02', tags: ['deep-work', 'founder'], startTime: new Date('2026-07-10T07:00:00'), endTime: new Date('2026-07-10T08:30:00'), day: 'Friday' },
  { id: 'fri-3', title: 'Meetings Block', bfo_type: 'process', process_class: 'social', role: 'founder', energy_required: 'medium', duration_minutes: 120, status: 'active', created: '2026-07-02', tags: ['social', 'meetings'], startTime: new Date('2026-07-10T10:00:00'), endTime: new Date('2026-07-10T12:00:00'), day: 'Friday' },
  { id: 'fri-4', title: 'Weekly Review & Plan Next Week', bfo_type: 'process', process_class: 'ritual', role: 'self', energy_required: 'medium', duration_minutes: 60, status: 'active', created: '2026-07-02', tags: ['ritual', 'review', 'planning'], startTime: new Date('2026-07-10T15:00:00'), endTime: new Date('2026-07-10T16:00:00'), day: 'Friday' },
  { id: 'fri-5', title: 'Family / Social', bfo_type: 'process', process_class: 'social', role: 'family', energy_required: 'low', duration_minutes: 120, status: 'active', created: '2026-07-02', tags: ['social', 'family'], startTime: new Date('2026-07-10T17:00:00'), endTime: new Date('2026-07-10T19:00:00'), day: 'Friday' },
  
  // Saturday - Recovery
  { id: 'sat-1', title: 'Light Morning Ritual', bfo_type: 'process', process_class: 'ritual', role: 'self', energy_required: 'low', duration_minutes: 20, status: 'active', created: '2026-07-02', tags: ['ritual', 'morning'], startTime: new Date('2026-07-11T08:00:00'), endTime: new Date('2026-07-11T08:20:00'), day: 'Saturday' },
  { id: 'sat-2', title: 'Personal Project (optional deep work)', bfo_type: 'process', process_class: 'deep_work', role: 'writer', energy_required: 'medium', duration_minutes: 90, status: 'active', created: '2026-07-02', tags: ['deep-work', 'personal'], startTime: new Date('2026-07-11T09:00:00'), endTime: new Date('2026-07-11T10:30:00'), day: 'Saturday' },
  { id: 'sat-3', title: 'Athlete Training / Outdoors', bfo_type: 'process', process_class: 'recovery', role: 'athlete', energy_required: 'medium', duration_minutes: 120, status: 'active', created: '2026-07-02', tags: ['recovery', 'athletic', 'outdoors'], startTime: new Date('2026-07-11T10:30:00'), endTime: new Date('2026-07-11T12:30:00'), day: 'Saturday' },
  { id: 'sat-4', title: 'Family & Social Time', bfo_type: 'process', process_class: 'social', role: 'family', energy_required: 'low', duration_minutes: 300, status: 'active', created: '2026-07-02', tags: ['social', 'family'], startTime: new Date('2026-07-11T13:00:00'), endTime: new Date('2026-07-11T18:00:00'), day: 'Saturday' },
  
  // Sunday - Rest
  { id: 'sun-1', title: 'Light Morning Ritual', bfo_type: 'process', process_class: 'ritual', role: 'self', energy_required: 'low', duration_minutes: 20, status: 'active', created: '2026-07-02', tags: ['ritual', 'morning'], startTime: new Date('2026-07-12T08:30:00'), endTime: new Date('2026-07-12T08:50:00'), day: 'Sunday' },
  { id: 'sun-2', title: 'Rest / Unstructured', bfo_type: 'process', process_class: 'recovery', role: 'self', energy_required: 'low', duration_minutes: 180, status: 'active', created: '2026-07-02', tags: ['recovery', 'rest'], startTime: new Date('2026-07-12T09:30:00'), endTime: new Date('2026-07-12T12:00:00'), day: 'Sunday' },
  { id: 'sun-3', title: 'Family & Social Time', bfo_type: 'process', process_class: 'social', role: 'family', energy_required: 'low', duration_minutes: 240, status: 'active', created: '2026-07-02', tags: ['social', 'family'], startTime: new Date('2026-07-12T13:00:00'), endTime: new Date('2026-07-12T17:00:00'), day: 'Sunday' },
  { id: 'sun-4', title: "Set Tomorrow's Top 3 & Light Weekly Prep", bfo_type: 'process', process_class: 'ritual', role: 'self', energy_required: 'low', duration_minutes: 30, status: 'active', created: '2026-07-02', tags: ['ritual', 'planning'], startTime: new Date('2026-07-12T19:00:00'), endTime: new Date('2026-07-12T19:30:00'), day: 'Sunday' },
];

// Get events for a specific day
export const getEventsForDay = (day: string): PerformanceEvent[] => {
  return SAMPLE_SCHEDULE.filter(e => e.day === day);
};

// Get events by process class
export const getEventsByClass = (processClass: ProcessClass): PerformanceEvent[] => {
  return SAMPLE_SCHEDULE.filter(e => e.process_class === processClass);
};

// Calculate time by process class
export const calculateTimeByClass = (): Record<ProcessClass, number> => {
  const totals: Record<ProcessClass, number> = {
    deep_work: 0,
    admin: 0,
    ritual: 0,
    recovery: 0,
    social: 0,
    learning: 0,
    transition: 0,
  };
  
  SAMPLE_SCHEDULE.forEach(event => {
    if (event.process_class) {
      totals[event.process_class] += event.duration_minutes;
    }
  });
  
  return totals;
};
