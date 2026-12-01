import { useEffect, useRef, type CSSProperties } from 'react'
import { cn } from '@/lib/utils'
import { MonogramSticker } from './MonogramSticker'
import { Sticker } from './Sticker'
import type { StickerKey } from './sticker-data'
import { usePlayEffect } from './use-play-effect'

type Props = {
  /** The sticker on show, or null for the first letter of `label`. */
  stickerKey: StickerKey | null
  label: string
  /** How much of the ring is filled, 0 to 100. */
  arc: number
  className?: string
}

/** A big sticker inside a ring that fills as `arc` grows. A new sticker pops in and plays its effect. */
export function StickerStage({ stickerKey, label, arc, className }: Props) {
  const { play, fxProps } = usePlayEffect()
  const first = useRef(true)
  useEffect(() => {
    if (first.current) first.current = false
    else play()
  }, [stickerKey, play])

  return (
    <div
      className={cn('relative aspect-square', className)}
      style={{ '--arc': arc } as CSSProperties}
    >
      <svg
        viewBox="0 0 220 220"
        aria-hidden="true"
        focusable="false"
        className="absolute inset-0 size-full overflow-visible"
      >
        <circle
          cx="110"
          cy="110"
          r="101"
          pathLength="100"
          className="fill-none stroke-white/15"
          strokeWidth="8"
        />
        <circle
          cx="110"
          cy="110"
          r="101"
          pathLength="100"
          strokeWidth="8"
          strokeLinecap="round"
          className="origin-center -rotate-90 fill-none stroke-volt transition-[stroke-dasharray] duration-700 ease-[var(--spring)] [stroke-dasharray:var(--arc)_100] [transform-box:fill-box] [filter:drop-shadow(0_0_6px_color-mix(in_srgb,var(--volt)_65%,transparent))]"
        />
      </svg>
      <div {...fxProps} aria-hidden="true" className="absolute inset-0 grid place-items-center">
        <div
          key={stickerKey ?? 'none'}
          className="grid size-[62%] animate-in place-items-center duration-500 fade-in-0 zoom-in-75"
        >
          {stickerKey ? (
            <Sticker
              name={stickerKey}
              className="size-full drop-shadow-[0_5px_0_rgb(0_0_0/0.32)]"
            />
          ) : (
            <MonogramSticker
              label={label}
              className="size-full drop-shadow-[0_5px_0_rgb(0_0_0/0.32)]"
            />
          )}
        </div>
      </div>
    </div>
  )
}
