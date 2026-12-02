import { Link } from 'react-router'
import { Panel } from '@/components/Panel'
import { Button } from '@/components/ui/button'
import { useHabitSticker } from '@/features/habits/use-habit-sticker'
import type { DashboardHabit } from '../types'
import { HabitRow } from './HabitRow'

type Props = {
  habits: readonly DashboardHabit[]
  onToggle: (habit: DashboardHabit, done: boolean) => void
}

export function TodayCard({ habits, onToggle }: Props) {
  const stickerOf = useHabitSticker()
  const done = habits.filter((habit) => habit.is_completed).length
  const percent = habits.length === 0 ? 0 : Math.round((done / habits.length) * 100)

  if (habits.length === 0) {
    return (
      <Panel title="Today">
        <p className="mb-3 text-muted-foreground text-pretty">
          Nothing to tick today. A habit you add shows up here on the days it is due.
        </p>
        <Button asChild variant="outline" size="sm">
          <Link to="/habits/new">Add a habit</Link>
        </Button>
      </Panel>
    )
  }

  return (
    <Panel title="Today" aside={<span className="num text-sm text-muted-foreground">{done} of {habits.length} habits done</span>}>
      <div
        role="progressbar"
        aria-label="Habits done today"
        aria-valuemin={0}
        aria-valuemax={100}
        aria-valuenow={percent}
        className="mb-2 h-2 overflow-hidden rounded-full bg-muted"
      >
        <i className="block h-full rounded-full bg-go transition-[width] duration-500 ease-out" style={{ width: `${percent}%` }} />
      </div>
      <ul>
        {habits.map((habit) => (
          <HabitRow
            key={habit.id}
            name={habit.name}
            stickerKey={stickerOf(habit)}
            done={habit.is_completed}
            onToggle={(next) => onToggle(habit, next)}
          />
        ))}
      </ul>
      <Link
        to="/habits"
        className="mt-1 flex min-h-11 items-center justify-center border-t-2 border-muted pt-1 font-extrabold text-muted-foreground hover:text-foreground"
      >
        Open habits
      </Link>
    </Panel>
  )
}
