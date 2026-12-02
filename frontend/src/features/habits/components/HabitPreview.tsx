import { Check } from 'lucide-react'
import type { StickerKey } from '@/components/stickers/sticker-data'
import { StickerStage } from '@/components/stickers/StickerStage'
import { cn } from '@/lib/utils'
import { NAME_MAX } from '../schemas'
import { EditableName } from './EditableName'
import {
  ALL_WEEKDAYS,
  frequencyLabel,
  scheduleCaption,
  WEEKDAY_NAMES,
  WEEKDAY_SHORT,
} from '../lib/weekdays'

type Props = {
  stickerKey: StickerKey | null
  name: string
  /** The days it shows up, 1 for Monday. */
  weekdays: readonly number[]
  /** "Starts today", or "Started Mon 15 Jun". */
  startText: string
  nameError?: string
  onNameChange: (name: string) => void
  onNameCommit: () => void
  className?: string
}

/** The habit as it is being made: its sticker, name, schedule and the days it shows up. */
export function HabitPreview({ stickerKey, name, weekdays, startText, nameError, onNameChange, onNameCommit, className }: Props) {
  const title = name.trim() || 'Your habit'
  return (
    <section
      aria-label="Preview"
      className={cn(
        'ink-panel relative isolate grid justify-items-center gap-3 overflow-hidden rounded-lg p-5 text-center before:pointer-events-none before:absolute before:inset-0 before:-z-10 before:bg-[radial-gradient(52%_40%_at_50%_30%,color-mix(in_srgb,var(--volt)_34%,transparent),transparent_72%)]',
        className,
      )}
    >
      <StickerStage
        stickerKey={stickerKey}
        label={title}
        arc={(weekdays.length / 7) * 100}
        className="w-[min(60vw,224px)]"
      />

      <div className="grid w-full min-w-0 justify-items-center gap-2.5">
        <h2 className="w-full text-[1.375rem] text-pretty text-white">
          <EditableName
            value={name}
            placeholder="Your habit"
            maxLength={NAME_MAX}
            onChange={onNameChange}
            onCommit={onNameCommit}
          />
        </h2>
        {nameError && (
          <p role="alert" className="text-sm font-semibold text-[#FFB3A7]">
            {nameError}
          </p>
        )}
        <div className="flex flex-wrap justify-center gap-1.5 font-semibold text-[#DDEBE2]">
          <span className="rounded-full border border-white/20 bg-white/10 px-3 py-1 backdrop-blur-md">
            {frequencyLabel(weekdays)}
          </span>
          <span className="rounded-full border border-white/20 bg-white/10 px-3 py-1 backdrop-blur-md">
            {startText}
          </span>
        </div>
      </div>

      <div className="grid w-full justify-items-center gap-2 border-t border-dashed border-on-brand/25 pt-3.5">
        <ol aria-label="Days it shows up" className="grid w-full max-w-[360px] grid-cols-7 gap-1.5">
          {ALL_WEEKDAYS.map((day) => {
            const on = weekdays.includes(day)
            return (
              <li
                key={day}
                className="grid justify-items-center gap-1 text-[0.6875rem] font-extrabold text-on-brand-muted"
              >
                <i
                  className={cn(
                    'grid aspect-square w-full max-w-9.5 place-items-center rounded-xl not-italic',
                    on
                      ? 'bg-volt text-brand-ink shadow-[0_3px_0_var(--volt-edge)]'
                      : 'border-2 border-dashed border-[#5E8D78]',
                  )}
                >
                  {on && <Check className="size-4.5" strokeWidth={3.2} aria-hidden="true" />}
                </i>
                <span aria-hidden="true">{WEEKDAY_SHORT[day - 1][0]}</span>
                <span className="sr-only">
                  {WEEKDAY_NAMES[day - 1]}, {on ? 'shows up' : 'rest'}
                </span>
              </li>
            )
          })}
        </ol>
        <p className="text-sm text-on-brand-muted">{scheduleCaption(weekdays)}</p>
      </div>
    </section>
  )
}
