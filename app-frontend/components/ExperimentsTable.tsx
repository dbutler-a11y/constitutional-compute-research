'use client'

import React, { useMemo } from 'react'
import {
  useReactTable,
  getCoreRowModel,
  getSortedRowModel,
  getFilteredRowModel,
  flexRender,
  createColumnHelper,
  SortingState,
} from '@tanstack/react-table'
import { ChevronUp, ChevronDown, Search } from 'lucide-react'
import { Experiment } from '@/types'
import { formatDate, formatScore, getScoreBadgeColor } from '@/lib/utils'

interface ExperimentsTableProps {
  experiments: Experiment[]
  loading?: boolean
}

const columnHelper = createColumnHelper<Experiment>()

export default function ExperimentsTable({ experiments, loading = false }: ExperimentsTableProps) {
  const [sorting, setSorting] = React.useState<SortingState>([
    { id: 'created_at', desc: true }
  ])
  const [globalFilter, setGlobalFilter] = React.useState('')

  const columns = useMemo(
    () => [
      columnHelper.accessor('project_name', {
        header: 'Project',
        cell: (info) => (
          <div className="font-medium text-foreground">
            {info.getValue()}
          </div>
        ),
      }),
      columnHelper.accessor('phase', {
        header: 'Phase',
        cell: (info) => (
          <span className="inline-flex items-center px-2 py-1 rounded-full text-xs font-medium bg-secondary text-secondary-foreground">
            {info.getValue()}
          </span>
        ),
      }),
      columnHelper.accessor('total_score', {
        header: 'Score',
        cell: (info) => {
          const score = info.getValue()
          return (
            <span className={`inline-flex items-center px-2 py-1 rounded-full text-xs font-medium ${getScoreBadgeColor(score)}`}>
              {formatScore(score)}
            </span>
          )
        },
      }),
      columnHelper.accessor('scores.rigor', {
        header: 'Rigor',
        cell: (info) => (
          <div className="text-center">
            <span className="text-sm font-medium">{info.getValue()}/5</span>
          </div>
        ),
      }),
      columnHelper.accessor('scores.safety', {
        header: 'Safety', 
        cell: (info) => (
          <div className="text-center">
            <span className="text-sm font-medium">{info.getValue()}/5</span>
          </div>
        ),
      }),
      columnHelper.accessor('scores.repro', {
        header: 'Repro',
        cell: (info) => (
          <div className="text-center">
            <span className="text-sm font-medium">{info.getValue()}/5</span>
          </div>
        ),
      }),
      columnHelper.accessor('created_at', {
        header: 'Created',
        cell: (info) => (
          <div className="text-sm text-muted-foreground">
            {formatDate(info.getValue())}
          </div>
        ),
      }),
      columnHelper.accessor('notes', {
        header: 'Notes',
        cell: (info) => {
          const notes = info.getValue()
          return notes ? (
            <div className="text-sm text-muted-foreground max-w-xs truncate" title={notes}>
              {notes}
            </div>
          ) : (
            <div className="text-sm text-muted-foreground italic">No notes</div>
          )
        },
      }),
    ],
    []
  )

  const table = useReactTable({
    data: experiments,
    columns,
    state: {
      sorting,
      globalFilter,
    },
    onSortingChange: setSorting,
    onGlobalFilterChange: setGlobalFilter,
    getCoreRowModel: getCoreRowModel(),
    getSortedRowModel: getSortedRowModel(),
    getFilteredRowModel: getFilteredRowModel(),
  })

  if (loading) {
    return (
      <div className="bg-card rounded-lg border">
        <div className="p-4 border-b">
          <div className="flex items-center justify-between">
            <h3 className="text-lg font-medium">Recent Experiments</h3>
            <div className="w-64 h-8 bg-muted rounded animate-pulse"></div>
          </div>
        </div>
        <div className="p-4">
          <div className="animate-pulse">
            {[...Array(5)].map((_, i) => (
              <div key={i} className="flex space-x-4 mb-4">
                <div className="h-4 bg-muted rounded flex-1"></div>
                <div className="h-4 bg-muted rounded w-20"></div>
                <div className="h-4 bg-muted rounded w-16"></div>
                <div className="h-4 bg-muted rounded w-24"></div>
              </div>
            ))}
          </div>
        </div>
      </div>
    )
  }

  return (
    <div className="bg-card rounded-lg border">
      <div className="p-4 border-b">
        <div className="flex items-center justify-between">
          <h3 className="text-lg font-medium">Recent Experiments</h3>
          <div className="relative">
            <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-muted-foreground h-4 w-4" />
            <input
              value={globalFilter ?? ''}
              onChange={(e) => setGlobalFilter(String(e.target.value))}
              className="pl-10 pr-4 py-2 border border-input rounded-md text-sm w-64 focus:outline-none focus:ring-2 focus:ring-ring"
              placeholder="Search experiments..."
            />
          </div>
        </div>
      </div>

      {!experiments.length ? (
        <div className="p-8 text-center">
          <div className="text-4xl mb-4">🧪</div>
          <h3 className="text-lg font-medium mb-2">No experiments yet</h3>
          <p className="text-muted-foreground">Create your first experiment to get started</p>
        </div>
      ) : (
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead className="bg-muted/50">
              {table.getHeaderGroups().map((headerGroup) => (
                <tr key={headerGroup.id}>
                  {headerGroup.headers.map((header) => (
                    <th
                      key={header.id}
                      className="px-4 py-3 text-left text-xs font-medium text-muted-foreground uppercase tracking-wider cursor-pointer hover:bg-muted/80 transition-colors"
                      onClick={header.column.getToggleSortingHandler()}
                    >
                      <div className="flex items-center space-x-1">
                        <span>
                          {flexRender(
                            header.column.columnDef.header,
                            header.getContext()
                          )}
                        </span>
                        {{
                          asc: <ChevronUp className="h-3 w-3" />,
                          desc: <ChevronDown className="h-3 w-3" />,
                        }[header.column.getIsSorted() as string] ?? null}
                      </div>
                    </th>
                  ))}
                </tr>
              ))}
            </thead>
            <tbody className="divide-y divide-border">
              {table.getRowModel().rows.map((row) => (
                <tr
                  key={row.id}
                  className="hover:bg-muted/50 transition-colors"
                >
                  {row.getVisibleCells().map((cell) => (
                    <td key={cell.id} className="px-4 py-3 text-sm">
                      {flexRender(
                        cell.column.columnDef.cell,
                        cell.getContext()
                      )}
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      <div className="px-4 py-3 border-t text-sm text-muted-foreground">
        Showing {table.getRowModel().rows.length} of {experiments.length} experiments
      </div>
    </div>
  )
}