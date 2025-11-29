import { ExperimentRequest, Experiment, SummaryData, KeyStatus } from '@/types'

const API_BASE = ''

export class ApiError extends Error {
  constructor(public status: number, message: string) {
    super(message)
    this.name = 'ApiError'
  }
}

async function fetchApi<T>(endpoint: string, options?: RequestInit): Promise<T> {
  const url = `${API_BASE}${endpoint}`
  
  const response = await fetch(url, {
    headers: {
      'Content-Type': 'application/json',
      ...options?.headers,
    },
    ...options,
  })

  if (!response.ok) {
    throw new ApiError(response.status, `API request failed: ${response.statusText}`)
  }

  return response.json()
}

export const api = {
  // Experiments
  async createExperiment(data: ExperimentRequest): Promise<any> {
    return fetchApi('/api/experiment', {
      method: 'POST',
      headers: {
        'x-api-key': process.env.NEXT_PUBLIC_DASH_API_KEY || 'dev-secret',
      },
      body: JSON.stringify(data),
    })
  },

  async getExperiments(limit = 100): Promise<Experiment[]> {
    return fetchApi(`/api/experiments?limit=${limit}`)
  },

  // Summary
  async getSummary(): Promise<SummaryData> {
    return fetchApi('/api/summary')
  },

  // Key check
  async checkKeys(): Promise<KeyStatus> {
    return fetchApi('/api/keycheck')
  },

  // Health
  async health(): Promise<{ status: string; timestamp: string }> {
    return fetchApi('/health')
  },
}

// SWR fetchers
export const fetchers = {
  experiments: () => api.getExperiments(),
  summary: () => api.getSummary(),
  keycheck: () => api.checkKeys(),
}