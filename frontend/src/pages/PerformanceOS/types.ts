// BFO Types for Performance OS
export type BFOType = 
  | 'process' 
  | 'temporal_region' 
  | 'disposition' 
  | 'role' 
  | 'function' 
  | 'quality' 
  | 'site' 
  | 'information_artifact';

export type ProcessClass = 
  | 'deep_work' 
  | 'admin' 
  | 'ritual' 
  | 'recovery' 
  | 'social' 
  | 'learning' 
  | 'transition';

export type EnergyLevel = 'low' | 'medium' | 'high';

export type Role = 'self' | 'founder' | 'writer' | 'athlete' | 'family' | 'friend' | 'parent';

export type Recurrence = 'daily' | 'weekdays' | 'weekly' | 'none';

export type Status = 'draft' | 'active' | 'archived';

export interface PerformanceEvent {
  id: string;
  title: string;
  bfo_type: BFOType;
  process_class?: ProcessClass;
  role?: Role;
  energy_required?: EnergyLevel;
  duration_minutes: number;
  recurrence?: Recurrence;
  status: Status;
  created: string;
  lastReviewed?: string;
  tags: string[];
  // Calendar fields
  startTime: Date;
  endTime: Date;
  day: string;
  // Process capsule fields
  participants?: string[];
  inputs?: string[];
  outputs?: string[];
  dependsOn?: string[];
  site?: string;
  notes?: string;
}

export interface WeeklySchedule {
  [day: string]: PerformanceEvent[];
}

export interface Principle {
  id: string;
  title: string;
  bfo_type: BFOType;
  summary: string;
  keyPoints: string[];
  calendarImplementation?: string;
  processClasses: ProcessClass[];
}

export interface EnergyCurve {
  hour: number;
  level: EnergyLevel;
  description: string;
}

// Color mapping for process classes (from event-types.md)
export const PROCESS_CLASS_COLORS: Record<ProcessClass, { bg: string; text: string; border: string }> = {
  deep_work: { bg: 'bg-blue-100', text: 'text-blue-800', border: 'border-blue-500' },
  admin: { bg: 'bg-gray-100', text: 'text-gray-800', border: 'border-gray-500' },
  ritual: { bg: 'bg-green-100', text: 'text-green-800', border: 'border-green-500' },
  recovery: { bg: 'bg-teal-100', text: 'text-teal-800', border: 'border-teal-500' },
  social: { bg: 'bg-orange-100', text: 'text-orange-800', border: 'border-orange-500' },
  learning: { bg: 'bg-purple-100', text: 'text-purple-800', border: 'border-purple-500' },
  transition: { bg: 'bg-pink-100', text: 'text-pink-800', border: 'border-pink-500' },
};

// BFO Bucket descriptions
export const BFO_BUCKETS = [
  { 
    id: 'material_entity', 
    name: 'Material Entity', 
    description: 'Physical bearers - you, your body, tools',
    examples: ['self', 'collaborator', 'AI Agent']
  },
  { 
    id: 'quality', 
    name: 'Quality', 
    description: 'Values that change over time without changing what you are',
    examples: ['energy level', 'focus', 'cortisol state']
  },
  { 
    id: 'realizable_entity', 
    name: 'Realizable Entity', 
    description: 'Roles, dispositions, and functions',
    examples: ['founder', 'parent', 'deep work capacity', 'habit']
  },
  { 
    id: 'process', 
    name: 'Process', 
    description: 'The actual thing happening',
    examples: ['meeting', 'deep work session', 'workout']
  },
  { 
    id: 'immaterial_entity', 
    name: 'Immaterial Entity', 
    description: 'Sites and boundaries',
    examples: ['home office', 'gym']
  },
  { 
    id: 'temporal_region', 
    name: 'Temporal Region', 
    description: 'The bounded stretch of time itself',
    examples: ['90-minute block', 'day', 'week']
  },
  { 
    id: 'information_artifact', 
    name: 'Information Artifact', 
    description: 'Documents about processes',
    examples: ['plan', 'calendar entry', 'this system']
  },
];

// Energy curve template (based on circadian rhythms)
export const DEFAULT_ENERGY_CURVE: EnergyCurve[] = [
  { hour: 6, level: 'medium', description: 'Waking cortisol rise' },
  { hour: 7, level: 'medium', description: 'Morning ramp-up' },
  { hour: 8, level: 'high', description: 'Peak energy window' },
  { hour: 9, level: 'high', description: 'Peak energy window' },
  { hour: 10, level: 'high', description: 'Cortisol peak - best for deep work' },
  { hour: 11, level: 'high', description: 'Cortisol peak - best for deep work' },
  { hour: 12, level: 'medium', description: 'Post-lunch dip' },
  { hour: 13, level: 'low', description: 'Afternoon low' },
  { hour: 14, level: 'low', description: 'Afternoon recovery' },
  { hour: 15, level: 'medium', description: 'Second wind' },
  { hour: 16, level: 'medium', description: 'Secondary energy' },
  { hour: 17, level: 'medium', description: 'Declining' },
  { hour: 18, level: 'low', description: 'Evening wind-down' },
  { hour: 19, level: 'low', description: 'Recovery mode' },
  { hour: 20, level: 'low', description: 'Minimal cognitive capacity' },
];

// Default roles
export const DEFAULT_ROLES: Role[] = ['self', 'founder', 'writer', 'athlete', 'family', 'friend', 'parent'];
