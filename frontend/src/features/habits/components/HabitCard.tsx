import { Link } from 'react-router'
import type { StickerKey } from '@/components/stickers/sticker-data'
import { usePlayEffect } from '@/components/stickers/use-play-effect'
import { isUnsaved } from '../lib/habits'
import type { HabitTrack } from '../lib/track'
import type { WeekDay } from '../lib/week'
import { habitFrequency } from '../lib/weekdays'
import { HabitArt } from './HabitArt'
import { HabitMenu } from './HabitMenu'
import { WeekTicks } from './WeekTicks'

type Props = {
  track: HabitTrack
  stickerKey: StickerKey | null
  days: readonly WeekDay[]
  todayIso: string
  onToggle: (iso: string, done: boolean) => void
  onArchive: () => void
}

export function HabitCard({ track, stickerKey, days, todayIso, onToggle, onArchive }: Props) {
  const { habit } = track
  const { play, fxProps } = usePlayEffect()
  const unsaved = isUnsaved(habit)

  function toggle(iso: string, done: boolean) {
    if (done) play()
    onToggle(iso, done)
  }

  return (
    <article
      aria-label={habit.name}
      className="grid gap-3 rounded-3xl border-2 border-border bg-card p-4 shadow-[0_4px_0_var(--border)] sm:p-5"
    >
      <header className="flex items-center gap-3.5">
        <HabitArt {...fxProps} stickerKey={stickerKey} name={habit.name} />
        <div className="min-w-0 flex-1">
          {unsaved ? (
            <h2 className="line-clamp-2 text-xl text-pretty wrap-anywhere">{habit.name}</h2>
          ) : (
            <h2 className="line-clamp-2 text-xl text-pretty wrap-anywhere">
              <Link
                to={`/habits/${habit.id}/edit`}
                className="hover:underline hover:decoration-2 hover:underline-offset-4"
              >
                {habit.name}
              </Link>
            </h2>
          )}
          <p className="mt-1 font-semibold text-muted-foreground">{habitFrequency(habit)}</p>
        </div>
        {!unsaved && (
          <HabitMenu
            habitName={habit.name}
            editTo={`/habits/${habit.id}/edit`}
            onArchive={onArchive}
          />
        )}
      </header>
      <WeekTicks
        track={track}
        days={days}
        todayIso={todayIso}
        disabled={unsaved}
        onToggle={toggle}
      />
    </article>
  )
}
