import { formatDay } from '@/lib/dates'
import { dayState, type HabitTrack } from '../lib/track'
import type { WeekDay } from '../lib/week'
import { WEEKDAY_SHORT } from '../lib/weekdays'
import { DayTick } from './DayTick'

type Props = {
  track: HabitTrack
  days: readonly WeekDay[]
  todayIso: string
  disabled?: boolean
  onToggle: (iso: string, done: boolean) => void
}

/** The seven days of one habit. Tapping a day ticks it, tapping again takes the tick back. */
export function WeekTicks({ track, days, todayIso, disabled, onToggle }: Props) {
  return (
    <div
      role="group"
      aria-label={`${track.habit.name}, this week`}
      className="grid grid-cols-7 gap-1"
    >
      {days.map((day) => (
        <DayTick
          key={day.iso}
          state={dayState(track, day.iso, todayIso)}
          letter={WEEKDAY_SHORT[day.weekday - 1][0]}
          isToday={day.isToday}
          label={`${track.habit.name}, ${formatDay(day.iso)}`}
          disabled={disabled}
          onToggle={() => onToggle(day.iso, !track.done.has(day.iso))}
        />
      ))}
    </div>
  )
}
