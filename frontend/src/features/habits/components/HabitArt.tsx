import type { ComponentProps, CSSProperties } from 'react'
import { MonogramSticker } from '@/components/stickers/MonogramSticker'
import { Sticker } from '@/components/stickers/Sticker'
import type { StickerKey } from '@/components/stickers/sticker-data'
import { cn } from '@/lib/utils'
import { lookFor } from '../lib/pictures'

const SIZES = {
  sm: { tile: 'size-12 rounded-2xl', art: 'size-9' },
  md: { tile: 'size-16 rounded-[20px]', art: 'size-12' },
} as const

type Props = ComponentProps<'div'> & {
  /** The habit's sticker, or null to show its first letter. */
  stickerKey: StickerKey | null
  name: string
  size?: keyof typeof SIZES
  /** Faded and grey, for a habit that is archived. */
  muted?: boolean
}

/** A habit's sticker on a tile tinted with the sticker's own colour. */
export function HabitArt({
  stickerKey,
  name,
  size = 'md',
  muted,
  className,
  style,
  ...props
}: Props) {
  const look = lookFor(stickerKey)
  const { tile, art } = SIZES[size]
  return (
    <div
      aria-hidden="true"
      style={{ '--c': look.color, '--soft': look.soft, ...style } as CSSProperties}
      className={cn(
        'grid shrink-0 place-items-center bg-(--soft) ring-2 ring-[color-mix(in_srgb,var(--c)_30%,transparent)] ring-inset dark:bg-[color-mix(in_srgb,var(--soft)_20%,var(--card))]',
        tile,
        muted && 'opacity-80 grayscale-[0.65]',
        className,
      )}
      {...props}
    >
      {stickerKey ? (
        <Sticker
          name={stickerKey}
          className={cn(art, 'drop-shadow-[0_3px_0_rgb(15_61_46/0.26)]')}
        />
      ) : (
        <MonogramSticker label={name} className={art} />
      )}
    </div>
  )
}
