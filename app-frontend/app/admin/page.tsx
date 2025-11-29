'use client'

import React, { useState } from 'react'
import useSWR from 'swr'
import { Plus, RefreshCw } from 'lucide-react'
import ChartCard from '@/components/ChartCard'
import KeyStatus from '@/components/KeyStatus'
import ExperimentsTable from '@/components/ExperimentsTable'
import LogExperimentModal from '@/components/LogExperimentModal'
import { fetchers } from '@/lib/api'

export default function AdminDashboard() {
  const [isModalOpen, setIsModalOpen] = useState(false)

  const {
    data: experiments,
    error: experimentsError,
    isLoading: experimentsLoading,
    mutate: refreshExperiments,
  } = useSWR('experiments', fetchers.experiments, {
    refreshInterval: 30000, // Refresh every 30 seconds
    revalidateOnFocus: true,
  })

  const {
    data: summary,
    error: summaryError,
    isLoading: summaryLoading,
    mutate: refreshSummary,
  } = useSWR('summary', fetchers.summary, {
    refreshInterval: 30000,
    revalidateOnFocus: true,
  })

  const handleExperimentSuccess = () => {
    refreshExperiments()
    refreshSummary()
  }

  const handleRefresh = () => {
    refreshExperiments()
    refreshSummary()
  }

  return (
    <div className="space-y-8">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold text-foreground">Admin Dashboard</h1>
          <p className="text-muted-foreground mt-1">
            Monitor experiments, scores, and API key status
          </p>
        </div>
        <div className="flex items-center space-x-3">
          <button
            onClick={handleRefresh}
            className="inline-flex items-center px-3 py-2 text-sm font-medium text-muted-foreground border border-input rounded-md hover:bg-muted transition-colors"
          >
            <RefreshCw className="h-4 w-4 mr-2" />
            Refresh
          </button>
          <button
            onClick={() => setIsModalOpen(true)}
            className="inline-flex items-center px-4 py-2 text-sm font-medium text-primary-foreground bg-primary rounded-md hover:bg-primary/90 transition-colors"
          >
            <Plus className="h-4 w-4 mr-2" />
            Log Experiment
          </button>
        </div>
      </div>

      {/* Key Status */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-1">
          <KeyStatus />
        </div>
        
        {/* Quick Stats */}
        <div className="lg:col-span-2">
          <div className="bg-card rounded-lg border p-6">
            <h3 className="text-lg font-medium mb-4">Quick Stats</h3>
            <div className="grid grid-cols-3 gap-4">
              <div className="text-center">
                <div className="text-2xl font-bold text-primary mb-1">
                  {experiments?.length || 0}
                </div>
                <div className="text-sm text-muted-foreground">
                  Total Experiments
                </div>
              </div>
              <div className="text-center">
                <div className="text-2xl font-bold text-primary mb-1">
                  {experiments?.length > 0 
                    ? (experiments.reduce((sum, exp) => sum + exp.total_score, 0) / experiments.length).toFixed(1)
                    : '0.0'
                  }%
                </div>
                <div className="text-sm text-muted-foreground">
                  Average Score
                </div>
              </div>
              <div className="text-center">
                <div className="text-2xl font-bold text-primary mb-1">
                  {summary?.counts ? Object.keys(summary.counts).length : 0}
                </div>
                <div className="text-sm text-muted-foreground">
                  Active Projects
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Chart */}
      <ChartCard
        title="Experiment Score Trends"
        data={summary || { series: [], counts: {} }}
        loading={summaryLoading}
      />

      {/* Experiments Table */}
      <ExperimentsTable
        experiments={experiments || []}
        loading={experimentsLoading}
      />

      {/* Phase Distribution */}
      {summary?.counts && Object.keys(summary.counts).length > 0 && (
        <div className="bg-card rounded-lg border p-6">
          <h3 className="text-lg font-medium mb-4">Phase Distribution</h3>
          <div className="grid grid-cols-2 md:grid-cols-5 gap-4">
            {Object.entries(summary.counts).map(([phase, count]) => (
              <div key={phase} className="text-center">
                <div className="text-xl font-bold text-primary mb-1">
                  {count}
                </div>
                <div className="text-sm text-muted-foreground">
                  {phase}
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Error States */}
      {(experimentsError || summaryError) && (
        <div className="bg-destructive/10 border border-destructive/20 rounded-lg p-4">
          <div className="text-destructive font-medium mb-2">
            Connection Error
          </div>
          <div className="text-sm text-destructive/80">
            Unable to connect to the backend API. Make sure the backend server is running at{' '}
            {process.env.NEXT_PUBLIC_BACKEND_URL || 'http://localhost:8001'}
          </div>
        </div>
      )}

      {/* Modal */}
      <LogExperimentModal
        isOpen={isModalOpen}
        onClose={() => setIsModalOpen(false)}
        onSuccess={handleExperimentSuccess}
      />
    </div>
  )
}