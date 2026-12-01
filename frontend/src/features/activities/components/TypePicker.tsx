import { useId } from 'react'
import { stickerKeyFor } from '@/components/stickers/lookup'
import { STICKER_ART } from '@/components/stickers/sticker-data'
import { StickerTile } from '@/components/stickers/StickerTile'
import { TypeSticker } from '@/components/stickers/TypeSticker'
import { cn } from '@/lib/utils'
import type { ActivityType } from '../types'

const TILTS = [-4, 3, -3, 4]

type Props = {
  types: ActivityType[]
  value: number | null
  onChange: (typeId: number) => void
  labelledBy?: string
  className?: string
}

/** The types as sticker tiles, one choice, like a radio group. */
export function TypePicker({ types, value, onChange, labelledBy, className }: Props) {
  const name = useId()
  return (
    <div
      role="radiogroup"
      aria-labelledby={labelledBy}
      className={cn('grid grid-cols-4 gap-2', className)}
    >
      {types.map((type, index) => {
        const key = stickerKeyFor(type.name)
        return (
          <StickerTile
            key={type.id}
            name={name}
            value={String(type.id)}
            checked={value === type.id}
            onSelect={() => onChange(type.id)}
            label={type.name}
            soft={key ? STICKER_ART[key].soft : 'var(--muted)'}
            tilt={TILTS[index % TILTS.length]}
            art={
              <TypeSticker typeName={type.name} className="size-12 group-has-checked:scale-110" />
            }
          />
        )
      })}
    </div>
  )
}
