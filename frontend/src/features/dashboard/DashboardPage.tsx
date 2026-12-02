import { useQuery } from '@tanstack/react-query'
import { Plus } from 'lucide-react'
import { useState } from 'react'
import { Link } from 'react-router'
import { ErrorPanel } from '@/components/ErrorPanel'
import { Skeleton } from '@/components/Skeleton'
import { Button } from '@/components/ui/button'
import { WeekLane } from '@/features/activities/components/WeekLane'
import { buildWeek } from '@/features/activities/lib/week'
import { typesQuery, weekQuery } from '@/features/activities/queries'
import { meQuery } from '@/features/auth/queries'
import { parseDate } from '@/lib/dates'
import { GoalsCard } from './components/GoalsCard'
import { MinutesCard } from './components/MinutesCard'
import { RecentCard } from './components/RecentCard'
import { TodayCard } from './components/TodayCard'
import { greeting, laneNote, subtitle } from './lib/greeting'
import { useToggleToday } from './mutations'
import { dashboardQuery } from './queries'
import type { Dashboard } from './types'
import { useDashboardGoals } from './use-dashboard-goals'

function Loaded({ data }: { data: Dashboard }) {
  const toggle = useToggleToday()
  const goals = useDashboardGoals(data)
  const types = useQuery(typesQuery)
  const week = useQuery(weekQuery(data.week_start, data.week_end))
  const days = buildWeek(week.data?.items ?? [], parseDate(data.date))

  return (
    <>
      <WeekLane days={days} types={types.data ?? []} note={laneNote(data)} />
      <div className="grid items-start gap-5 lg:grid-cols-[minmax(0,1.1fr)_minmax(0,1fr)]">
        <div className="grid gap-5">
          <TodayCard
            habits={data.today_habits}
            onToggle={(habit, done) => toggle.mutate({ habitId: habit.id, date: data.date, done })}
          />
          <RecentCard activities={data.recent_activities} />
        </div>
        <div className="grid gap-5">
          <GoalsCard cards={goals} />
          <MinutesCard data={data} />
        </div>
      </div>
    </>
  )
}

function Loading() {
  return (
    <>
      <Skeleton className="h-64 rounded-3xl" />
      <div className="grid gap-5 lg:grid-cols-2">
        <Skeleton className="h-96 rounded-3xl" />
        <Skeleton className="h-96 rounded-3xl" />
      </div>
    </>
  )
}

export function Component() {
  const [now] = useState(() => new Date())
  const dashboard = useQuery(dashboardQuery)
  const me = useQuery(meQuery)
  const data = dashboard.data
  const firstName = me.data?.name.trim().split(/\s+/)[0] ?? ''

  return (
    <main className="mx-auto grid max-w-6xl content-start gap-5 px-gutter py-6 lg:py-10">
      <header className="flex flex-wrap items-end justify-between gap-x-4 gap-y-3">
        <div className="min-w-0">
          <h1 className="text-title wrap-anywhere">{firstName ? greeting(now.getHours(), firstName) : 'Welcome back'}</h1>
          <p className="num mt-1 min-h-6 text-muted-foreground text-balance">{data ? subtitle(data) : ''}</p>
        </div>
        <Button asChild size="lg" className="max-lg:hidden">
          <Link to="/activities/log">
            <Plus strokeWidth={3} />
            Log activity
          </Link>
        </Button>
      </header>

      {dashboard.isError && !data ? (
        <ErrorPanel
          title="Could not load your dashboard"
          message="Check your connection and try again. If it keeps failing, come back in a little while."
          retrying={dashboard.isFetching}
          onRetry={() => void dashboard.refetch()}
        />
      ) : data ? (
        <Loaded data={data} />
      ) : (
        <Loading />
      )}
    </main>
  )
}
