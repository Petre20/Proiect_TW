import { useEffect, useMemo, useRef, useState, type KeyboardEvent } from 'react'
import { addDays, addMonths, formatLongDay, monthName, monthWeeks, parseDate, startOfWeek, toIso } from '@/lib/dates'
import { cn } from '@/lib/utils'
import { KEYCAP, KEYCAP_ON } from './keycap'
import { NavKey } from './NavKey'

const WEEKDAY_LETTERS = ['M', 'T', 'W', 'T', 'F', 'S', 'S']

type Props = {
  /** Any day of the month on show. */
  month: Date
  /** The picked day as YYYY-MM-DD, or empty. */
  value: string
  today: Date
  /** The first and last day that can be picked, as YYYY-MM-DD. */
  min?: string
  max?: string
  onPick: (iso: string) => void
  onMonthChange: (month: Date) => void
}

const firstOfMonth = (iso: string) => addMonths(parseDate(iso), 0)

export function MonthGrid({ month, value, today, min, max, onPick, onMonthChange }: Props) {
  const grid = useRef<HTMLDivElement>(null)
  const refocus = useRef<string | null>(null)
  const [rover, setRover] = useState('')
  const weeks = useMemo(() => monthWeeks(month.getFullYear(), month.getMonth()), [month])
  const todayIso = toIso(today)
  const monthKey = toIso(month).slice(0, 7)

  const blocked = (iso: string) => (max !== undefined && iso > max) || (min !== undefined && iso < min)
  const open = weeks.flat().flatMap((d) => (d ? [toIso(d)] : [])).filter((iso) => !blocked(iso))
  const tabStop = [rover, value, todayIso].find((iso) => iso.startsWith(monthKey) && !blocked(iso)) ?? open[0]

  useEffect(() => {
    if (!refocus.current) return
    grid.current?.querySelector<HTMLElement>(`[data-iso="${refocus.current}"]`)?.focus()
    refocus.current = null
  })

  function onKeyDown(event: KeyboardEvent<HTMLButtonElement>, iso: string) {
    const day = parseDate(iso)
    const target = {
      ArrowLeft: addDays(day, -1),
      ArrowRight: addDays(day, 1),
      ArrowUp: addDays(day, -7),
      ArrowDown: addDays(day, 7),
      Home: startOfWeek(day),
      End: addDays(startOfWeek(day), 6),
      PageUp: new Date(day.getFullYear(), day.getMonth() - 1, day.getDate()),
      PageDown: new Date(day.getFullYear(), day.getMonth() + 1, day.getDate()),
    }[event.key]
    if (!target) return
    event.preventDefault()
    let next = toIso(target)
    if (max !== undefined && next > max) next = max
    if (min !== undefined && next < min) next = min
    if (next === iso) return
    setRover(next)
    refocus.current = next
    if (!next.startsWith(monthKey)) onMonthChange(firstOfMonth(next))
  }

  const canGoBack = min === undefined || toIso(addDays(month, -1)) >= min
  const canGoOn = max === undefined || toIso(addMonths(month, 1)) <= max

  return (
    <div>
      <div className="mb-3 flex items-center justify-between gap-2">
        <NavKey aria-label="Previous month" disabled={!canGoBack} onClick={() => onMonthChange(addMonths(month, -1))}>
          <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">
            <path d="m14.5 6-6 6 6 6" />
          </svg>
        </NavKey>
        <p aria-live="polite" className="flex-1 text-center font-display text-[1.0625rem] leading-tight font-extrabold tracking-tight">
          {monthName(month)} <span className="font-bold text-muted-foreground">{month.getFullYear()}</span>
        </p>
        <NavKey aria-label="Next month" disabled={!canGoOn} onClick={() => onMonthChange(addMonths(month, 1))}>
          <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">
            <path d="m9.5 6 6 6-6 6" />
          </svg>
        </NavKey>
      </div>

      <div aria-hidden="true" className="mb-1.5 grid grid-cols-7 text-center text-xs font-extrabold text-muted-foreground">
        {WEEKDAY_LETTERS.map((letter, i) => (
          <span key={i}>{letter}</span>
        ))}
      </div>

      <div ref={grid} role="group" aria-label="Days" className="grid gap-1.5">
        {weeks.map((week, w) => (
          <div key={w} className="grid grid-cols-7 gap-1.5">
            {week.map((day, d) => {
              if (!day) return <span key={d} aria-hidden="true" className="aspect-square" />
              const iso = toIso(day)
              const picked = iso === value
              const now = iso === todayIso
              return (
                <button
                  key={d}
                  type="button"
                  data-iso={iso}
                  data-autofocus={iso === tabStop || undefined}
                  tabIndex={iso === tabStop ? 0 : -1}
                  disabled={blocked(iso)}
                  aria-pressed={picked}
                  aria-current={now ? 'date' : undefined}
                  aria-label={formatLongDay(day) + (now ? ', today' : '')}
                  onClick={() => onPick(iso)}
                  onKeyDown={(event) => onKeyDown(event, iso)}
                  className={cn(
                    KEYCAP,
                    'num aspect-square min-w-0 text-sm',
                    'disabled:border-2 disabled:border-dashed disabled:border-border disabled:bg-transparent disabled:text-muted-foreground disabled:opacity-55 disabled:shadow-none',
                    now && 'text-go-text shadow-[0_3px_0_var(--control-edge),inset_0_0_0_3px_var(--go)] enabled:hover:shadow-[0_4px_0_var(--control-edge),inset_0_0_0_3px_var(--go)]',
                    picked && KEYCAP_ON,
                  )}
                >
                  {day.getDate()}
                </button>
              )
            })}
          </div>
        ))}
      </div>
    </div>
  )
}
