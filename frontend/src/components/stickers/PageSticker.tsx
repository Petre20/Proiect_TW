import { useEffect } from 'react'
import { cn } from '@/lib/utils'
import { Sticker } from './Sticker'
import type { PageStickerKey } from './sticker-data'
import { usePlayEffect } from './use-play-effect'

type Props = { name: PageStickerKey; className?: string }

/** The big sticker beside a screen's title. It plays its effect once on arrival and again on hover. */
export function PageSticker({ name, className }: Props) {
  const { play, fxProps } = usePlayEffect()
  useEffect(() => play(), [play])

  return (
    <span {...fxProps} className="shrink-0">
      <Sticker
        name={name}
        className={cn('size-14 [--tilt:-6deg] sm:size-[4.75rem]', className)}
      />
    </span>
  )
}
