import { Plus } from 'lucide-react'
import { useState } from 'react'
import { Link } from 'react-router'
import { ErrorPanel } from '@/components/ErrorPanel'
import { Skeleton } from '@/components/Skeleton'
import { PageSticker } from '@/components/stickers/PageSticker'
import { Button } from '@/components/ui/button'
import { formatRange, parseDate, startOfWeek, toIso } from '@/lib/dates'
import { ArchivedSection } from './components/ArchivedSection'
import { HabitCard } from './components/HabitCard'
import { HabitsEmpty } from './components/HabitsEmpty'
import { WeekNav } from './components/WeekNav'
import { weekDays } from './lib/week'
import { useArchiveHabit, useToggleCompletion } from './mutations'
import { useHabitSticker } from './use-habit-sticker'
import { useHabitTracks } from './use-habit-tracks'

export function Component() {
  const [today] = useState(() => new Date())
  const todayIso = toIso(today)
  const [offset, setOffset] = useState(0)
  const [showArchived, setShowArchived] = useState(false)

  const { tracks, loading, failed, fetching, refetch } = useHabitTracks()
  const stickerOf = useHabitSticker()
  const toggle = useToggleCompletion()
  const { archive, reactivate } = useArchiveHabit()

  const active = tracks.filter((track) => track.habit.is_active)
  const archived = tracks.filter((track) => !track.habit.is_active)
  const days = weekDays(offset, today)

  const earliest = active.map((track) => track.habit.start_date).sort()[0]
  const canGoBack = earliest !== undefined && days[0].iso > toIso(startOfWeek(parseDate(earliest)))
  const dates = formatRange(parseDate(days[0].iso), parseDate(days[6].iso))

  function renderBoard() {
    if (failed) {
      return (
        <ErrorPanel
          title="Could not load your habits"
          message="Check your connection and try again. If it keeps failing, come back in a little while."
          retrying={fetching}
          onRetry={() => void refetch()}
        />
      )
    }
    if (loading) {
      return (
        <div className="grid gap-4">
          {[0, 1, 2].map((i) => (
            <Skeleton key={i} className="h-48 rounded-3xl" />
          ))}
        </div>
      )
    }
    if (tracks.length === 0) return <HabitsEmpty variant="none" />
    if (active.length === 0) return <HabitsEmpty variant="archived" />
    return (
      <>
        <WeekNav
          title={offset === 0 ? 'This week' : dates}
          dates={offset === 0 ? dates : undefined}
          canGoBack={canGoBack}
          canGoForward={offset < 0}
          onBack={() => setOffset(offset - 1)}
          onForward={() => setOffset(Math.min(0, offset + 1))}
        />
        <ul className="grid gap-4">
          {active.map((track) => (
            <li key={track.habit.id}>
              <HabitCard
                track={track}
                stickerKey={stickerOf(track.habit)}
                days={days}
                todayIso={todayIso}
                onToggle={(iso, done) =>
                  toggle.mutate({ habitId: track.habit.id, date: iso, done })
                }
                onArchive={() => archive(track.habit)}
              />
            </li>
          ))}
        </ul>
      </>
    )
  }

  return (
    <main className="mx-auto grid max-w-3xl content-start gap-5 px-gutter py-6 lg:py-10">
      <header className="flex flex-wrap items-end justify-between gap-4">
        <div className="flex min-w-0 items-center gap-3 sm:gap-4">
          <PageSticker name="habits" />
          <div className="min-w-0">
            <h1 className="text-title">Habits</h1>
            <p className="mt-1 text-muted-foreground">Tap a day to tick it off.</p>
          </div>
        </div>
        <Button asChild size="lg">
          <Link to="/habits/new">
            <Plus strokeWidth={3} />
            New habit
          </Link>
        </Button>
      </header>

      {renderBoard()}

      {archived.length > 0 && (
        <>
          <Button
            variant="ghost"
            aria-expanded={showArchived}
            onClick={() => setShowArchived(!showArchived)}
            className="justify-self-center"
          >
            {showArchived ? 'Hide archived' : 'Show archived'} ({archived.length})
          </Button>
          {showArchived && (
            <ArchivedSection tracks={archived} stickerOf={stickerOf} onReactivate={reactivate} />
          )}
        </>
      )}
    </main>
  )
}
