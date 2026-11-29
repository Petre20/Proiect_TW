import { cn } from '@/lib/utils'
import type { StickerProps } from './Sticker'
import './stickers.css'

type Props = Omit<StickerProps, 'name'> & { label: string }

/** Stand-in for a type that has no drawn sticker: the same die-cut look with its first letter. */
export function MonogramSticker({ label, ghost, title, className, ...props }: Props) {
  const letter =
    label
      .trim()
      .match(/[\p{L}\p{N}]/u)?.[0]
      .toUpperCase() ?? '?'
  return (
    <svg
      viewBox="0 0 96 96"
      focusable="false"
      role={title ? 'img' : undefined}
      aria-hidden={title ? undefined : true}
      className={cn('sticker', ghost && 'is-ghost', className)}
      {...props}
    >
      {title && <title>{title}</title>}
      <circle cx="48" cy="48" r="43" fill="#fff" />
      <circle cx="48" cy="48" r="38.5" fill="#FFF4DE" stroke="#0F3D2E" strokeWidth="3.5" />
      <circle
        cx="48"
        cy="48"
        r="32"
        fill="none"
        stroke="#0F3D2E"
        strokeOpacity=".35"
        strokeWidth="2"
        strokeDasharray="4 3.2"
      />
      <text
        x="48"
        y="48"
        textAnchor="middle"
        dominantBaseline="central"
        fill="#0F3D2E"
        fontFamily="var(--font-display)"
        fontWeight="800"
        fontSize="38"
      >
        {letter}
      </text>
    </svg>
  )
}
