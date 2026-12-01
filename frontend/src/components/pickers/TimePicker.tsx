import { useId, useState } from 'react'
import { Button } from '@/components/ui/button'
import { formatTime, parseTime } from '@/lib/dates'
import { cn } from '@/lib/utils'
import { KEYCAP, KEYCAP_ON } from './keycap'
import { NavKey } from './NavKey'
import type { PickerArtKey } from './picker-art'
import { PickerField } from './PickerField'
import { PickerSticker } from './PickerSticker'
import { PickerSurface } from './PickerSurface'
import { moveFocus } from './roving'

const PARTS: { art: PickerArtKey; name: string }[] = [
  { art: 'moon', name: 'Night' },
  { art: 'dawn', name: 'Morning' },
  { art: 'sun', name: 'Afternoon' },
  { art: 'dusk', name: 'Evening' },
]

const PRESETS: { art: PickerArtKey; name: string; hours: number; minutes: number }[] = [
  { art: 'dawn', name: 'Morning', hours: 7, minutes: 0 },
  { art: 'sun', name: 'Lunch', hours: 12, minutes: 30 },
  { art: 'dusk', name: 'Evening', hours: 18, minutes: 30 },
]

const MINUTES = Array.from({ length: 12 }, (_, i) => i * 5)
const pad = (n: number) => String(n).padStart(2, '0')

type Props = {
  id?: string
  /** HH:mm, or empty while there is no time. */
  value: string
  onChange: (time: string) => void
  onBlur?: () => void
  /** Lets the person clear the time again. */
  optional?: boolean
  invalid?: boolean
  describedBy?: string
  placeholder?: string
  title?: string
}

/** A time field that opens a panel of hour and minute keycaps. Every change applies at once. */
export function TimePicker({
  id,
  value,
  onChange,
  onBlur,
  optional,
  invalid,
  describedBy,
  placeholder = 'Add a time',
  title = 'Pick a start time',
}: Props) {
  const [open, setOpen] = useState(false)
  const hoursLabel = useId()
  const minutesLabel = useId()
  const time = parseTime(value)

  function handleOpenChange(next: boolean) {
    if (!next) onBlur?.()
    setOpen(next)
  }

  function pickHour(hours: number) {
    onChange(formatTime(hours, time?.minutes ?? 0))
  }

  function pickMinute(minutes: number) {
    onChange(formatTime(time?.hours ?? new Date().getHours(), minutes))
  }

  function nudge(delta: number) {
    if (!time) return
    const total = Math.min(1439, Math.max(0, time.hours * 60 + time.minutes + delta))
    onChange(formatTime(Math.floor(total / 60), total % 60))
  }

  const hourStop = time?.hours ?? 0
  const minuteStop = time ? Math.floor(time.minutes / 5) * 5 : 0

  return (
    <PickerSurface
      open={open}
      onOpenChange={handleOpenChange}
      title={title}
      trigger={
        <PickerField
          id={id}
          art="watch"
          value={time ? formatTime(time.hours, time.minutes) : null}
          hint={time ? PARTS[Math.floor(time.hours / 6)].name : undefined}
          placeholder={placeholder}
          invalid={invalid}
          aria-describedby={describedBy}
        />
      }
    >
      <div className="mb-3 flex items-center justify-between gap-2.5">
        <p aria-live="polite" className="num font-display text-[2.5rem] leading-none font-extrabold tracking-tighter">
          {time ? formatTime(time.hours, time.minutes) : '--:--'}
        </p>
        <div className="flex gap-2">
          <NavKey aria-label="One minute earlier" disabled={!time} onClick={() => nudge(-1)}>
            <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">
              <path d="M6 12h12" />
            </svg>
          </NavKey>
          <NavKey aria-label="One minute later" disabled={!time} onClick={() => nudge(1)}>
            <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">
              <path d="M12 5.5v13M5.5 12h13" />
            </svg>
          </NavKey>
        </div>
      </div>

      <p id={hoursLabel} className="mb-1.5 text-[0.8125rem] font-extrabold text-muted-foreground">
        Hour
      </p>
      <div role="group" aria-labelledby={hoursLabel} onKeyDown={(event) => moveFocus(event, 6)} className="grid gap-1.5">
        {PARTS.map((part, row) => (
          <div key={part.name} role="group" aria-label={part.name} className="grid grid-cols-[2rem_repeat(6,minmax(0,1fr))] items-center gap-1.5">
            <PickerSticker name={part.art} className="size-7" />
            {Array.from({ length: 6 }, (_, i) => row * 6 + i).map((hours) => (
              <button
                key={hours}
                type="button"
                aria-pressed={time?.hours === hours}
                tabIndex={hours === hourStop ? 0 : -1}
                data-autofocus={hours === hourStop || undefined}
                onClick={() => pickHour(hours)}
                className={cn(KEYCAP, 'num min-h-10 text-sm', time?.hours === hours && KEYCAP_ON)}
              >
                {pad(hours)}
              </button>
            ))}
          </div>
        ))}
      </div>

      <p id={minutesLabel} className="mt-3.5 mb-1.5 text-[0.8125rem] font-extrabold text-muted-foreground">
        Minute
      </p>
      <div role="group" aria-labelledby={minutesLabel} onKeyDown={(event) => moveFocus(event, 6)} className="grid grid-cols-6 gap-1.5">
        {MINUTES.map((minutes) => (
          <button
            key={minutes}
            type="button"
            aria-pressed={time?.minutes === minutes}
            tabIndex={minutes === minuteStop ? 0 : -1}
            onClick={() => pickMinute(minutes)}
            className={cn(KEYCAP, 'num min-h-10 text-sm', time?.minutes === minutes && KEYCAP_ON)}
          >
            {pad(minutes)}
          </button>
        ))}
      </div>

      <div role="group" aria-label="Quick times" className="mt-3.5 grid grid-cols-3 gap-2 border-t-2 border-dashed border-border pt-3.5">
        {PRESETS.map((preset) => {
          const on = time?.hours === preset.hours && time.minutes === preset.minutes
          return (
            <button
              key={preset.name}
              type="button"
              aria-pressed={on}
              onClick={() => onChange(formatTime(preset.hours, preset.minutes))}
              className={cn(
                'group grid cursor-pointer justify-items-center rounded-2xl border-2 border-border bg-control px-1 pt-2 pb-1.5 text-foreground shadow-[0_3px_0_var(--border)] outline-offset-2 transition-[transform,box-shadow] duration-100 hover:-translate-y-px active:translate-y-0.5 active:shadow-none',
                on && 'border-brand-ink bg-volt text-brand-ink shadow-[0_3px_0_var(--brand-ink)]',
              )}
            >
              <PickerSticker name={preset.art} className={cn('size-8 [--tilt:0deg] group-hover:[--tilt:-8deg]', on && 'scale-110')} />
              <span className="text-[0.8125rem] font-extrabold">{preset.name}</span>
              <span className={cn('num text-xs font-bold', on ? 'text-brand-ink' : 'text-muted-foreground')}>{formatTime(preset.hours, preset.minutes)}</span>
            </button>
          )
        })}
      </div>

      <div className="mt-3.5 flex gap-2">
        {optional && (
          <Button
            type="button"
            variant="ghost"
            size="sm"
            disabled={!time}
            onClick={() => {
              onChange('')
              handleOpenChange(false)
            }}
          >
            No time
          </Button>
        )}
        <Button type="button" variant="go" size="sm" className="ml-auto" onClick={() => handleOpenChange(false)}>
          Done
        </Button>
      </div>
    </PickerSurface>
  )
}
