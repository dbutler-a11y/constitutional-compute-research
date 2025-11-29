'use client'

import React from 'react'
import useSWR from 'swr'
import { AlertCircle, CheckCircle2, Clock } from 'lucide-react'
import { fetchers } from '@/lib/api'

const MONITORED_KEYS = [
  { key: 'ANTHROPIC_API_KEY', name: 'Anthropic API' },
  { key: 'OPENAI_API_KEY', name: 'OpenAI API' },
  { key: 'GOOGLE_API_KEY', name: 'Google API' },
  { key: 'AWS_ACCESS_KEY_ID', name: 'AWS Access' },
]

export default function KeyStatus() {
  const { data: keyStatus, error, isLoading } = useSWR(
    'keycheck',
    fetchers.keycheck,
    {
      refreshInterval: 5 * 60 * 1000, // Poll every 5 minutes
      revalidateOnFocus: false,
    }
  )

  if (isLoading) {
    return (
      <div className="bg-card rounded-lg border p-6">
        <div className="flex items-center gap-2 mb-4">
          <Clock className="h-5 w-5 text-muted-foreground" />
          <h3 className="text-lg font-medium">API Key Status</h3>
        </div>
        <div className="animate-pulse space-y-3">
          {MONITORED_KEYS.map((_, index) => (
            <div key={index} className="flex items-center justify-between">
              <div className="h-4 bg-muted rounded w-24"></div>
              <div className="h-4 bg-muted rounded w-16"></div>
            </div>
          ))}
        </div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="bg-card rounded-lg border p-6">
        <div className="flex items-center gap-2 mb-4">
          <AlertCircle className="h-5 w-5 text-destructive" />
          <h3 className="text-lg font-medium">API Key Status</h3>
        </div>
        <p className="text-destructive text-sm">Failed to check API keys</p>
        <p className="text-muted-foreground text-xs mt-1">
          Backend may not be running
        </p>
      </div>
    )
  }

  const missingKeys = MONITORED_KEYS.filter(
    ({ key }) => !keyStatus?.[key]?.present
  )

  return (
    <div className="bg-card rounded-lg border p-6">
      <div className="flex items-center gap-2 mb-4">
        <CheckCircle2 className={`h-5 w-5 ${
          missingKeys.length === 0 ? 'text-green-600' : 'text-yellow-600'
        }`} />
        <h3 className="text-lg font-medium">API Key Status</h3>
      </div>

      <div className="space-y-3">
        {MONITORED_KEYS.map(({ key, name }) => {
          const isPresent = keyStatus?.[key]?.present
          return (
            <div key={key} className="flex items-center justify-between">
              <span className="text-sm font-medium">{name}</span>
              <div className="flex items-center gap-2">
                <span className={`text-xs px-2 py-1 rounded-full ${
                  isPresent 
                    ? 'bg-green-100 text-green-800' 
                    : 'bg-red-100 text-red-800'
                }`}>
                  {isPresent ? '✅ Present' : '❌ Missing'}
                </span>
              </div>
            </div>
          )
        })}
      </div>

      {missingKeys.length > 0 && (
        <div className="mt-4 p-4 bg-yellow-50 rounded-lg border border-yellow-200">
          <h4 className="text-sm font-medium text-yellow-800 mb-2">
            Missing API Keys
          </h4>
          <p className="text-xs text-yellow-700 mb-2">
            Add these environment variables to your .env file:
          </p>
          <div className="text-xs font-mono bg-yellow-100 p-2 rounded border">
            {missingKeys.map(({ key }) => (
              <div key={key}>{key}=your_api_key_here</div>
            ))}
          </div>
        </div>
      )}

      <p className="text-xs text-muted-foreground mt-4">
        Status refreshes every 5 minutes
      </p>
    </div>
  )
}