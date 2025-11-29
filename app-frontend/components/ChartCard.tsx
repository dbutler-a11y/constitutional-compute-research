'use client'

import React, { useRef, useEffect } from 'react'
import ReactECharts from 'echarts-for-react'
import { SummaryData } from '@/types'

interface ChartCardProps {
  title: string
  data: SummaryData
  loading?: boolean
}

export default function ChartCard({ title, data, loading = false }: ChartCardProps) {
  const chartRef = useRef<ReactECharts>(null)

  const option = {
    title: {
      text: title,
      textStyle: {
        fontSize: 16,
        fontWeight: 600,
      },
    },
    tooltip: {
      trigger: 'axis',
      formatter: (params: any) => {
        const point = params[0]
        const date = new Date(point.data[0]).toLocaleDateString()
        return `${date}<br/>Score: ${point.data[1].toFixed(1)}%`
      },
    },
    xAxis: {
      type: 'time',
      boundaryGap: false,
      axisLabel: {
        formatter: (value: number) => {
          return new Date(value).toLocaleDateString('en-US', {
            month: 'short',
            day: 'numeric',
          })
        },
      },
    },
    yAxis: {
      type: 'value',
      min: 0,
      max: 100,
      axisLabel: {
        formatter: '{value}%',
      },
    },
    series: [
      {
        name: 'Total Score',
        type: 'line',
        smooth: true,
        symbol: 'circle',
        symbolSize: 6,
        lineStyle: {
          width: 3,
          color: '#3b82f6',
        },
        itemStyle: {
          color: '#3b82f6',
        },
        areaStyle: {
          color: {
            type: 'linear',
            x: 0,
            y: 0,
            x2: 0,
            y2: 1,
            colorStops: [
              { offset: 0, color: 'rgba(59, 130, 246, 0.3)' },
              { offset: 1, color: 'rgba(59, 130, 246, 0.1)' },
            ],
          },
        },
        data: data.series.map(point => [point.t, point.total]),
      },
    ],
    grid: {
      left: '3%',
      right: '4%',
      bottom: '3%',
      containLabel: true,
    },
  }

  if (loading) {
    return (
      <div className="bg-card rounded-lg border p-6">
        <div className="animate-pulse">
          <div className="h-4 bg-muted rounded w-1/4 mb-4"></div>
          <div className="h-64 bg-muted rounded"></div>
        </div>
      </div>
    )
  }

  if (!data.series.length) {
    return (
      <div className="bg-card rounded-lg border p-6">
        <h3 className="text-lg font-medium mb-4">{title}</h3>
        <div className="h-64 flex items-center justify-center text-muted-foreground">
          <div className="text-center">
            <div className="text-4xl mb-2">📊</div>
            <p>No data available</p>
            <p className="text-sm">Create some experiments to see charts</p>
          </div>
        </div>
      </div>
    )
  }

  return (
    <div className="bg-card rounded-lg border p-6">
      <ReactECharts 
        ref={chartRef}
        option={option} 
        style={{ height: '300px' }}
        opts={{ renderer: 'canvas' }}
        notMerge={true}
        lazyUpdate={true}
      />
    </div>
  )
}