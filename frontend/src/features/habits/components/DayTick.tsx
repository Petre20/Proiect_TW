import { Tick } from '@/components/brand/Tick'
import { cn } from '@/lib/utils'
import type { DayState } from '../lib/track'

type Props = {
  state: DayState
  /** The weekday's first letter. */
  letter: string
  isToday: boolean
  /** What a screen reader hears, such as "Read 20 pages, Mon 23 Nov". */
  label: string
  disabled?: boolean
  onToggle: () => void
}

/** One day of a habit: a key to tick it, or an empty slot on a day it does not count. */
export function DayTick({ state, letter, isToday, label, disabled, onToggle }: Props) {
  const idle = state === 'off' || state === 'future'
  return (
    <div
      className={cn(
        'grid justify-items-center gap-1.5 rounded-2xl px-0 pt-2 pb-2.5',
        isToday && 'bg-volt/45 dark:bg-volt/15',
      )}
    >
      <span
        aria-hidden="true"
        className={cn(
          'text-caption font-extrabold text-muted-foreground',
          isToday && 'text-foreground',
        )}
      >
        {letter}
      </span>
      {idle ? (
        <span
          role="img"
          aria-label={`${label}, ${state === 'future' ? 'not yet' : 'not planned'}`}
          className="aspect-square w-full max-w-12 rounded-2xl border-2 border-dashed border-border"
        />
      ) : (
        <Tick
          aria-pressed={state === 'done'}
          aria-label={label}
          data-today={isToday ? '' : undefined}
          disabled={disabled}
          onClick={onToggle}
          className="aspect-square size-auto w-full max-w-12"
        />
      )}
    </div>
  )
}
