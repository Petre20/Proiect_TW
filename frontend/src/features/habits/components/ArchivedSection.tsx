import type { StickerKey } from '@/components/stickers/sticker-data'
import { Button } from '@/components/ui/button'
import type { HabitTrack } from '../lib/track'
import { habitFrequency } from '../lib/weekdays'
import type { Habit } from '../types'
import { HabitArt } from './HabitArt'

type Props = {
  tracks: readonly HabitTrack[]
  stickerOf: (habit: Habit) => StickerKey | null
  onReactivate: (habit: Habit) => void
}

export function ArchivedSection({ tracks, stickerOf, onReactivate }: Props) {
  return (
    <section
      aria-labelledby="archived-title"
      className="grid gap-3 rounded-3xl border-2 border-border bg-card p-4 sm:p-5"
    >
      <div>
        <h2 id="archived-title" className="text-xl">
          Archived
        </h2>
        <p className="mt-1 text-muted-foreground">
          Archived habits keep their history. Bring one back whenever you like.
        </p>
      </div>
      {tracks.length === 0 ? (
        <p className="font-semibold text-muted-foreground">Nothing archived.</p>
      ) : (
        <ul className="grid gap-2.5">
          {tracks.map(({ habit }) => (
            <li
              key={habit.id}
              className="flex items-center gap-3.5 rounded-2xl border-2 border-dashed border-border p-3"
            >
              <HabitArt stickerKey={stickerOf(habit)} name={habit.name} size="sm" muted />
              <div className="min-w-0 flex-1">
                <p className="line-clamp-2 font-display text-lg font-extrabold tracking-tight text-pretty wrap-anywhere">
                  {habit.name}
                </p>
                <p className="text-sm font-semibold text-muted-foreground">
                  {habitFrequency(habit)}
                </p>
              </div>
              <Button variant="outline" size="sm" onClick={() => onReactivate(habit)}>
                Reactivate
              </Button>
            </li>
          ))}
        </ul>
      )}
    </section>
  )
}
