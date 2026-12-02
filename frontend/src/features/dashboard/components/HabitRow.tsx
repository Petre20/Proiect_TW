import { Tick } from '@/components/brand/Tick'
import type { StickerKey } from '@/components/stickers/sticker-data'
import { usePlayEffect } from '@/components/stickers/use-play-effect'
import { HabitArt } from '@/features/habits/components/HabitArt'
import { cn } from '@/lib/utils'

type Props = {
  name: string
  stickerKey: StickerKey | null
  done: boolean
  onToggle: (done: boolean) => void
}

export function HabitRow({ name, stickerKey, done, onToggle }: Props) {
  const { play, fxProps } = usePlayEffect()

  return (
    <li className="flex min-h-17 items-center gap-3 border-t-2 border-muted py-2.5 first:border-t-0">
      <Tick
        aria-pressed={done}
        aria-label={name}
        onClick={() => {
          if (!done) play()
          onToggle(!done)
        }}
      />
      <HabitArt {...fxProps} stickerKey={stickerKey} name={name} size="sm" />
      <span
        className={cn(
          'line-clamp-2 min-w-0 flex-1 text-lg leading-tight font-extrabold wrap-anywhere transition-colors',
          done && 'text-muted-foreground',
        )}
      >
        {name}
      </span>
    </li>
  )
}
