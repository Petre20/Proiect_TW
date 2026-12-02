import type { ComponentProps } from 'react'
import { cn } from '@/lib/utils'
import { PAGE_STICKER_ART, STICKER_ART, type PageStickerKey, type StickerKey } from './sticker-data'
import './stickers.css'
import './sticker-effects.css'

const ART = { ...STICKER_ART, ...PAGE_STICKER_ART }

export type StickerProps = Omit<ComponentProps<'svg'>, 'name'> & {
  name: StickerKey | PageStickerKey
  /** Planned, not done yet: faded and grey. */
  ghost?: boolean
  /** Gives the sticker an accessible name. Without it the art is decorative. */
  title?: string
}

export function Sticker({ name, ghost, title, className, ...props }: StickerProps) {
  // The art strings are constants from the generated sticker-data.ts; no user input reaches them.
  const art = ART[name]
  return (
    <svg
      viewBox="0 0 96 96"
      focusable="false"
      role={title ? 'img' : undefined}
      aria-hidden={title ? undefined : true}
      className={cn('sticker', `st-t-${art.id}`, ghost && 'is-ghost', className)}
      {...props}
    >
      {title && <title>{title}</title>}
      {art.back && <g className="st-fxb" dangerouslySetInnerHTML={{ __html: art.back }} />}
      <g className="st-body" dangerouslySetInnerHTML={{ __html: art.body }} />
      {art.front && <g className="st-fxf" dangerouslySetInnerHTML={{ __html: art.front }} />}
    </svg>
  )
}
