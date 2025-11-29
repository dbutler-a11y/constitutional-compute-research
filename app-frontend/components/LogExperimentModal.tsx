'use client'

import React, { useState } from 'react'
import { X, Save, AlertCircle } from 'lucide-react'
import { ExperimentRequest, PHASE_OPTIONS } from '@/types'
import { validateScores, computeTotal } from '@/lib/utils'
import { api } from '@/lib/api'

interface LogExperimentModalProps {
  isOpen: boolean
  onClose: () => void
  onSuccess: () => void
}

const initialFormData: ExperimentRequest = {
  project: '',
  phase: 'Research',
  scores: {
    rigor: 3,
    repro: 3,
    safety: 3,
    reliability: 3,
    efficiency: 3,
    delivery: 3,
    impact: 3,
  },
  notes: '',
}

export default function LogExperimentModal({
  isOpen,
  onClose,
  onSuccess,
}: LogExperimentModalProps) {
  const [formData, setFormData] = useState<ExperimentRequest>(initialFormData)
  const [errors, setErrors] = useState<string[]>([])
  const [loading, setLoading] = useState(false)

  const handleScoreChange = (dimension: string, value: number) => {
    setFormData(prev => ({
      ...prev,
      scores: {
        ...prev.scores,
        [dimension]: value,
      },
    }))
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    
    const validationErrors = validateScores(formData.scores)
    if (!formData.project.trim()) {
      validationErrors.push('Project name is required')
    }
    
    if (validationErrors.length > 0) {
      setErrors(validationErrors)
      return
    }

    setLoading(true)
    setErrors([])

    try {
      await api.createExperiment(formData)
      setFormData(initialFormData)
      onSuccess()
      onClose()
    } catch (error) {
      console.error('Failed to create experiment:', error)
      setErrors(['Failed to create experiment. Please try again.'])
    } finally {
      setLoading(false)
    }
  }

  const totalScore = computeTotal(formData.scores)

  if (!isOpen) return null

  return (
    <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4">
      <div className="bg-card rounded-lg border max-w-2xl w-full max-h-[90vh] overflow-y-auto">
        <div className="p-6 border-b">
          <div className="flex items-center justify-between">
            <h2 className="text-xl font-medium">Log New Experiment</h2>
            <button
              onClick={onClose}
              className="text-muted-foreground hover:text-foreground transition-colors"
            >
              <X className="h-5 w-5" />
            </button>
          </div>
        </div>

        <form onSubmit={handleSubmit} className="p-6 space-y-6">
          {errors.length > 0 && (
            <div className="bg-destructive/10 border border-destructive/20 rounded-lg p-4">
              <div className="flex items-center gap-2 text-destructive mb-2">
                <AlertCircle className="h-4 w-4" />
                <span className="font-medium">Please fix the following errors:</span>
              </div>
              <ul className="text-sm text-destructive space-y-1">
                {errors.map((error, index) => (
                  <li key={index}>• {error}</li>
                ))}
              </ul>
            </div>
          )}

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium mb-2">
                Project Name *
              </label>
              <input
                type="text"
                value={formData.project}
                onChange={(e) =>
                  setFormData(prev => ({ ...prev, project: e.target.value }))
                }
                className="w-full px-3 py-2 border border-input rounded-md focus:outline-none focus:ring-2 focus:ring-ring"
                placeholder="e.g., compute-brokerage-mvp"
                required
              />
            </div>

            <div>
              <label className="block text-sm font-medium mb-2">Phase *</label>
              <select
                value={formData.phase}
                onChange={(e) =>
                  setFormData(prev => ({
                    ...prev,
                    phase: e.target.value as any,
                  }))
                }
                className="w-full px-3 py-2 border border-input rounded-md focus:outline-none focus:ring-2 focus:ring-ring"
              >
                {PHASE_OPTIONS.map(phase => (
                  <option key={phase} value={phase}>
                    {phase}
                  </option>
                ))}
              </select>
            </div>
          </div>

          <div>
            <label className="block text-sm font-medium mb-4">
              Scoring Dimensions (0-5 scale)
            </label>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {Object.entries(formData.scores).map(([dimension, score]) => (
                <div key={dimension} className="space-y-2">
                  <div className="flex justify-between">
                    <label className="text-sm font-medium capitalize">
                      {dimension === 'repro' ? 'Reproducibility' : dimension}
                    </label>
                    <span className="text-sm text-muted-foreground">
                      {score}/5
                    </span>
                  </div>
                  <input
                    type="range"
                    min="0"
                    max="5"
                    step="1"
                    value={score}
                    onChange={(e) =>
                      handleScoreChange(dimension, parseInt(e.target.value))
                    }
                    className="w-full h-2 bg-muted rounded-lg appearance-none cursor-pointer"
                  />
                  <div className="flex justify-between text-xs text-muted-foreground">
                    <span>0</span>
                    <span>1</span>
                    <span>2</span>
                    <span>3</span>
                    <span>4</span>
                    <span>5</span>
                  </div>
                </div>
              ))}
            </div>
          </div>

          <div className="bg-muted/50 rounded-lg p-4">
            <div className="text-center">
              <div className="text-2xl font-bold text-primary mb-1">
                {totalScore.toFixed(1)}%
              </div>
              <div className="text-sm text-muted-foreground">
                Weighted Total Score
              </div>
            </div>
          </div>

          <div>
            <label className="block text-sm font-medium mb-2">Notes</label>
            <textarea
              value={formData.notes}
              onChange={(e) =>
                setFormData(prev => ({ ...prev, notes: e.target.value }))
              }
              rows={3}
              className="w-full px-3 py-2 border border-input rounded-md focus:outline-none focus:ring-2 focus:ring-ring resize-none"
              placeholder="Optional notes about this experiment..."
            />
          </div>

          <div className="flex justify-end space-x-3 pt-4 border-t">
            <button
              type="button"
              onClick={onClose}
              className="px-4 py-2 text-sm font-medium text-muted-foreground border border-input rounded-md hover:bg-muted transition-colors"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={loading}
              className="inline-flex items-center px-4 py-2 text-sm font-medium text-primary-foreground bg-primary rounded-md hover:bg-primary/90 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {loading ? (
                <>
                  <div className="animate-spin rounded-full h-4 w-4 border-2 border-primary-foreground border-t-transparent mr-2"></div>
                  Saving...
                </>
              ) : (
                <>
                  <Save className="h-4 w-4 mr-2" />
                  Log Experiment
                </>
              )}
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}