import { keepPreviousData, useQuery } from '@tanstack/react-query'
import { useState } from 'react'
import { Link } from 'react-router'
import { ErrorPanel } from '@/components/ErrorPanel'
import { PageSticker } from '@/components/stickers/PageSticker'
import { Button } from '@/components/ui/button'
import { addDays, startOfWeek, toIso } from '@/lib/dates'
import { EditSheet } from './components/EditSheet'
import { EmptyState } from './components/EmptyState'
import { HistoryTable } from './components/HistoryTable'
import { RangeSelect } from './components/RangeSelect'
import { TypeFilter } from './components/TypeFilter'
import { WeekLane } from './components/WeekLane'
import { groupByWeek } from './lib/history'
import { rangeFor, type RangePreset } from './lib/range'
import { buildWeek } from './lib/week'
import { activitiesQuery, typesQuery, weekQuery } from './queries'
import type { Activity } from './types'

const PAGE_SIZE = 20

function Skeleton({ className }: { className?: string }) {
  return <div aria-hidden="true" className={`animate-pulse rounded-2xl bg-muted ${className ?? ''}`} />
}

export function Component() {
  const [today] = useState(() => new Date())
  const [typeId, setTypeId] = useState<number>()
  const [range, setRange] = useState<RangePreset>('all')
  const [page, setPage] = useState(1)
  const [editing, setEditing] = useState<Activity | null>(null)

  const monday = startOfWeek(today)
  const types = useQuery(typesQuery)
  const week = useQuery(weekQuery(toIso(monday), toIso(addDays(monday, 6))))
  const { startDate, endDate } = rangeFor(range, today)
  const list = useQuery({
    ...activitiesQuery({ page, pageSize: PAGE_SIZE, typeId, startDate, endDate }),
    placeholderData: keepPreviousData,
  })

  const filtered = typeId !== undefined || range !== 'all'
  const total = list.data?.total ?? 0
  const pages = Math.max(1, Math.ceil(total / PAGE_SIZE))

  function reset() {
    setTypeId(undefined)
    setRange('all')
    setPage(1)
  }

  function renderHistory() {
    if (list.isError || types.isError) {
      return (
        <ErrorPanel
          title="Could not load your sessions"
          message="Check your connection and try again. If it keeps failing, come back in a little while."
          retrying={list.isFetching || types.isFetching}
          onRetry={() => void Promise.all([list.refetch(), types.refetch()])}
          className="mt-3"
        />
      )
    }
    if (!list.data || !types.data) {
      return (
        <div className="grid gap-2 pt-4">
          {[0, 1, 2, 3].map((i) => (
            <Skeleton key={i} className="h-14" />
          ))}
        </div>
      )
    }
    if (list.data.items.length === 0) return <EmptyState variant={filtered ? 'filtered' : 'none'} onReset={reset} />
    return (
      <HistoryTable groups={groupByWeek(list.data.items, today)} types={types.data} onOpen={setEditing} className="mt-1" />
    )
  }

  return (
    <main className="mx-auto grid max-w-page content-start gap-5 px-gutter py-6 lg:py-10">
      <header className="flex flex-wrap items-end justify-between gap-4">
        <div className="flex min-w-0 items-center gap-3 sm:gap-4">
          <PageSticker name="activities" />
          <div className="min-w-0">
            <h1 className="text-title">Activities</h1>
            <p className="mt-1 text-muted-foreground">Your week on the track, and everything you have logged.</p>
          </div>
        </div>
        <Button asChild size="lg">
          <Link to="/activities/log">Log activity</Link>
        </Button>
      </header>

      {week.data && types.data ? (
        <WeekLane days={buildWeek(week.data.items, today)} types={types.data} />
      ) : (
        <Skeleton className="h-72" />
      )}

      <section aria-labelledby="history-title" className="min-w-0 rounded-3xl border-2 border-border bg-card p-4 sm:p-5">
        <div className="mb-3 flex items-baseline justify-between gap-4">
          <h2 id="history-title" className="text-xl">
            History
          </h2>
          {list.data && (
            <span className="num text-sm font-semibold text-muted-foreground">
              {total} {total === 1 ? 'session' : 'sessions'}
            </span>
          )}
        </div>

        <div className="grid gap-2 lg:grid-cols-[minmax(0,1fr)_auto] lg:items-start lg:gap-4">
          {types.data ? (
            <TypeFilter
              types={types.data}
              value={typeId}
              onChange={(id) => {
                setTypeId(id)
                setPage(1)
              }}
            />
          ) : (
            <Skeleton className="h-12" />
          )}
          <RangeSelect
            value={range}
            onChange={(value) => {
              setRange(value)
              setPage(1)
            }}
          />
        </div>

        {renderHistory()}

        {pages > 1 && (
          <nav aria-label="History pages" className="mt-4 flex items-center justify-between gap-4 border-t-2 border-muted pt-4">
            <Button variant="outline" size="sm" disabled={page <= 1} onClick={() => setPage(page - 1)}>
              Previous
            </Button>
            <span className="num text-sm font-semibold text-muted-foreground">
              Page {page} of {pages}
            </span>
            <Button variant="outline" size="sm" disabled={page >= pages} onClick={() => setPage(page + 1)}>
              Next
            </Button>
          </nav>
        )}
      </section>

      {types.data && <EditSheet activity={editing} types={types.data} onClose={() => setEditing(null)} />}
    </main>
  )
}
