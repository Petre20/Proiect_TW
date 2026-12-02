import { ChevronRight, Plus } from 'lucide-react'
import { useState } from 'react'
import { Link } from 'react-router'
import { ErrorPanel } from '@/components/ErrorPanel'
import { Skeleton } from '@/components/Skeleton'
import { PageSticker } from '@/components/stickers/PageSticker'
import { Button } from '@/components/ui/button'
import { DeleteGoalDialog } from './components/DeleteGoalDialog'
import { FocusCard } from './components/FocusCard'
import { GoalCardView } from './components/GoalCardView'
import { GoalsEmpty } from './components/GoalsEmpty'
import { byUrgency, pickFocus, summary, type GoalCard } from './lib/cards'
import { useDeleteGoal, usePauseGoal } from './mutations'
import type { Goal } from './types'
import { useGoalCards } from './use-goal-cards'

export function Component() {
  const { cards, loading, failed, fetching, refetch } = useGoalCards()
  const { pause, resume } = usePauseGoal()
  const remove = useDeleteGoal()
  const [deleting, setDeleting] = useState<{ goal: Goal; open: boolean } | null>(null)
  const [showPaused, setShowPaused] = useState(false)

  const active = cards.filter((card) => card.goal.is_active)
  const paused = cards.filter((card) => !card.goal.is_active)
  const focus = pickFocus(cards)
  const rest = byUrgency(active.filter((card) => card !== focus))

  function renderCard(card: GoalCard) {
    return (
      <li key={card.goal.id}>
        <GoalCardView
          card={card}
          onToggle={() => (card.goal.is_active ? pause(card.goal) : resume(card.goal))}
          onDelete={() => setDeleting({ goal: card.goal, open: true })}
        />
      </li>
    )
  }

  function renderBody() {
    if (failed) {
      return (
        <ErrorPanel
          title="Could not load your goals"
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
            <Skeleton key={i} className="h-44 rounded-3xl" />
          ))}
        </div>
      )
    }
    if (cards.length === 0) return <GoalsEmpty />
    return (
      <>
        {focus && <FocusCard card={focus} />}
        {rest.length > 0 && (
          <ul aria-label="Your goals" className="grid gap-4 sm:grid-cols-[repeat(auto-fill,minmax(min(100%,21.5rem),1fr))]">
            {rest.map(renderCard)}
          </ul>
        )}
        {paused.length > 0 && (
          <>
            <Button
              variant="ghost"
              aria-expanded={showPaused}
              onClick={() => setShowPaused(!showPaused)}
              className="justify-self-start text-muted-foreground"
            >
              Paused ({paused.length})
              <ChevronRight aria-hidden="true" className={showPaused ? 'rotate-90 transition-transform' : 'transition-transform'} />
            </Button>
            {showPaused && (
              <ul aria-label="Paused goals" className="grid gap-4 sm:grid-cols-[repeat(auto-fill,minmax(min(100%,21.5rem),1fr))]">
                {paused.map(renderCard)}
              </ul>
            )}
          </>
        )}
      </>
    )
  }

  const subtitle = !loading && !failed ? summary(cards) : ''

  return (
    <main className="mx-auto grid max-w-5xl content-start gap-5 px-gutter py-6 lg:py-10">
      <header className="flex flex-wrap items-end justify-between gap-4">
        <div className="flex min-w-0 items-center gap-3 sm:gap-4">
          <PageSticker name="goals" />
          <div className="min-w-0">
            <h1 className="text-title">Goals</h1>
            <p className="num mt-1 text-muted-foreground text-balance">{subtitle || 'Pick a number to chase and we will keep score.'}</p>
          </div>
        </div>
        <Button asChild size="lg">
          <Link to="/goals/new">
            <Plus strokeWidth={3} />
            New goal
          </Link>
        </Button>
      </header>

      {renderBody()}

      {deleting && (
        <DeleteGoalDialog
          goal={deleting.goal}
          open={deleting.open}
          onCancel={() => setDeleting({ ...deleting, open: false })}
          onConfirm={(goal) => {
            remove.mutate(goal)
            setDeleting({ ...deleting, open: false })
          }}
        />
      )}
    </main>
  )
}
