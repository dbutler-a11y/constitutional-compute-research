export interface Experiment {
  id: number
  project_name: string
  phase: string
  total_score: number
  created_at: string
  notes?: string
  scores: {
    rigor: number
    repro: number
    safety: number
    reliability: number
    efficiency: number
    delivery: number
    impact: number
  }
}

export interface ExperimentRequest {
  project: string
  phase: 'Research' | 'Validate' | 'Build' | 'Deploy' | 'Scale'
  scores: {
    rigor: number
    repro: number
    safety: number
    reliability: number
    efficiency: number
    delivery: number
    impact: number
  }
  notes?: string
}

export interface SummaryData {
  series: Array<{ t: string; total: number }>
  counts: Record<string, number>
}

export interface KeyStatus {
  [key: string]: {
    present: boolean
    name: string
  }
}

export const SCORING_WEIGHTS = {
  rigor: 30,
  repro: 15,
  safety: 15,
  reliability: 10,
  efficiency: 10,
  delivery: 10,
  impact: 10
} as const

export const PHASE_OPTIONS = [
  'Research',
  'Validate', 
  'Build',
  'Deploy',
  'Scale'
] as const