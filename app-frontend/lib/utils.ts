import { type ClassValue, clsx } from "clsx"

export function cn(...inputs: ClassValue[]) {
  return clsx(inputs)
}

export function computeTotal(scores: Record<string, number>): number {
  const weights = {
    rigor: 30,
    repro: 15,
    safety: 15,
    reliability: 10,
    efficiency: 10,
    delivery: 10,
    impact: 10
  }

  const weightedSum = Object.entries(weights).reduce(
    (sum, [dimension, weight]) => sum + (scores[dimension] || 0) * weight,
    0
  )

  const maxPossible = Object.values(weights).reduce((sum, weight) => sum + weight * 5, 0)
  
  return maxPossible > 0 ? (weightedSum / maxPossible) * 100 : 0
}

export function formatDate(dateString: string): string {
  return new Date(dateString).toLocaleDateString('en-US', {
    month: 'short',
    day: 'numeric',
    year: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  })
}

export function formatScore(score: number): string {
  return `${score.toFixed(1)}%`
}

export function validateScores(scores: Record<string, number>): string[] {
  const errors: string[] = []
  const requiredDimensions = ['rigor', 'repro', 'safety', 'reliability', 'efficiency', 'delivery', 'impact']
  
  for (const dimension of requiredDimensions) {
    const score = scores[dimension]
    if (typeof score !== 'number' || score < 0 || score > 5) {
      errors.push(`${dimension} must be between 0 and 5`)
    }
  }
  
  return errors
}

export function getScoreColor(score: number): string {
  if (score >= 80) return 'text-green-600'
  if (score >= 60) return 'text-yellow-600'
  return 'text-red-600'
}

export function getScoreBadgeColor(score: number): string {
  if (score >= 80) return 'bg-green-100 text-green-800'
  if (score >= 60) return 'bg-yellow-100 text-yellow-800'
  return 'bg-red-100 text-red-800'
}