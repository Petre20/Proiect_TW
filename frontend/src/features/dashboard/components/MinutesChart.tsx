import type { CSSProperties } from 'react'
import { cn } from '@/lib/utils'
import type { DailyMetrics } from '../types'

const DAY_NAMES = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

type Props = {
  /** Seven days, Monday first. */
  days: readonly DailyMetrics[]
  /** The week before, same shape. Without it the chart shows only this week. */
  previous?: readonly DailyMetrics[]
  todayIso: string
}

const label = (days: readonly DailyMetrics[]) => days.map((day) => day.duration_minutes ?? 0).join(', ')

export function MinutesChart({ days, previous, todayIso }: Props) {
  const minutes = days.map((day) => day.duration_minutes ?? 0)
  const before = days.map((_, i) => previous?.[i]?.duration_minutes ?? 0)
  const top = Math.max(60, ...minutes, ...before)
  const pct = (value: number) => `${(value / top) * 100}%`

  return (
    <div
      role="img"
      aria-label={`Active minutes per day this week: ${label(days)}.${previous ? ` Last week: ${label(previous)}.` : ''}`}
    >
      <div className="grid grid-cols-7 gap-1.5 border-b-[3px] border-foreground pt-5">
        {days.map((day, i) => {
          const now = day.date === todayIso
          const value = minutes[i]
          return (
            <div
              key={day.date}
              style={{ '--h': pct(value), '--p': pct(before[i]) } as CSSProperties}
              className={cn('relative flex h-33 items-end justify-center rounded-t-xl lg:h-37', now && 'bg-linear-to-b from-transparent to-volt/25')}
            >
              {value > 0 && (
                <>
                  <i className="block h-(--h) w-[min(100%,2.125rem)] rounded-t-[9px] bg-go shadow-[inset_0_2px_0_rgb(255_255_255/0.25)] transition-[height] duration-500 ease-out" />
                  <span className="num absolute bottom-[calc(var(--h)+6px)] font-display text-xs leading-none font-extrabold">{value}</span>
                </>
              )}
              {before[i] > 0 && (
                <i className="absolute inset-x-[8%] bottom-(--p) z-10 border-t-[3px] border-dashed border-muted-foreground/70" />
              )}
            </div>
          )
        })}
      </div>
      <div aria-hidden="true" className="mt-1.5 grid grid-cols-7 gap-1.5 text-center text-caption font-bold text-muted-foreground">
        {days.map((day, i) => (
          <span key={day.date} className={cn(day.date === todayIso && 'text-foreground')}>
            {DAY_NAMES[i]}
          </span>
        ))}
      </div>
      {previous && (
        <p aria-hidden="true" className="mt-3 flex gap-4 text-sm font-semibold text-muted-foreground">
          <span className="inline-flex items-center gap-1.5">
            <i className="block h-2.5 w-3.5 rounded-[3px] bg-go" />
            This week
          </span>
          <span className="inline-flex items-center gap-1.5">
            <i className="block w-4 border-t-[3px] border-dashed border-muted-foreground/70" />
            Last week
          </span>
        </p>
      )}
    </div>
  )
}
