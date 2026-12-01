import { Plus } from 'lucide-react'
import { Link } from 'react-router'
import { Sticker } from '@/components/stickers/Sticker'
import type { StickerKey } from '@/components/stickers/sticker-data'
import { Button } from '@/components/ui/button'
import { cn } from '@/lib/utils'

const PICKS: StickerKey[] = ['water', 'reading', 'yoga', 'walking', 'sleep', 'meal-prep']

type Props = {
  /** `none`: no habit yet. `archived`: every habit is archived. */
  variant: 'none' | 'archived'
}

export function HabitsEmpty({ variant }: Props) {
  const none = variant === 'none'
  return (
    <section className="grid justify-items-center gap-3 rounded-3xl border-2 border-border bg-card px-5 py-10 text-center">
      <div aria-hidden="true" className="flex flex-wrap justify-center gap-1.5">
        {PICKS.map((key, i) => (
          <Sticker
            key={key}
            name={key}
            className={cn('size-14', i % 2 ? 'rotate-6' : '-rotate-6')}
          />
        ))}
      </div>
      <h2 className="text-xl">{none ? 'No habits yet' : 'No active habits'}</h2>
      <p className="max-w-[44ch] text-muted-foreground text-pretty">
        {none
          ? 'Pick something small you want to do on repeat, like a glass of water or ten pages. Then tick it off each day.'
          : 'Everything is archived right now. Bring one back below, or start a new habit.'}
      </p>
      <Button asChild>
        <Link to="/habits/new">
          <Plus strokeWidth={3} />
          {none ? 'Create your first habit' : 'New habit'}
        </Link>
      </Button>
    </section>
  )
}
