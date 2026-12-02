import { useEffect, useRef, type CSSProperties } from 'react'
import { usePlayEffect } from '@/components/stickers/use-play-effect'
import { SourceArt } from './SourceArt'
import type { SourceOption } from '../lib/draft'

type Props = {
  source: SourceOption
  name: string
  amount: string
  period: string
  start: string
  caption: string
  step: number
  steps: number
  saved: boolean
}

export function GoalPreview({ source, name, amount, period, start, caption, step, steps, saved }: Props) {
  const { play, fxProps } = usePlayEffect()
  const first = useRef(true)
  useEffect(() => {
    if (first.current) first.current = false
    else play()
  }, [source.key, saved, play])

  const chip = 'rounded-full border border-white/20 bg-white/10 px-3 py-1 backdrop-blur-md'

  return (
    <section
      aria-label="Preview"
      className="ink-panel relative isolate grid justify-items-center gap-3 overflow-hidden rounded-lg p-5 text-center before:pointer-events-none before:absolute before:inset-0 before:-z-10 before:bg-[radial-gradient(52%_40%_at_50%_30%,color-mix(in_srgb,var(--volt)_34%,transparent),transparent_72%)]"
    >
      <div className="relative aspect-square w-[min(48vw,200px)]" style={{ '--arc': saved ? 100 : Math.round((step / (steps + 1)) * 100) } as CSSProperties}>
        <svg viewBox="0 0 220 220" aria-hidden="true" focusable="false" className="absolute inset-0 size-full overflow-visible">
          <circle cx="110" cy="110" r="101" pathLength="100" className="fill-none stroke-white/15" strokeWidth="8" />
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
          <div key={source.key} className="grid size-[62%] animate-in place-items-center duration-500 fade-in-0 zoom-in-75">
            <SourceArt source={source} className="size-full drop-shadow-[0_5px_0_rgb(0_0_0/0.32)]" />
          </div>
        </div>
      </div>

      <div className="grid w-full min-w-0 justify-items-center gap-2.5">
        <h2 aria-live="polite" className="max-w-full text-[1.375rem] text-pretty text-white wrap-anywhere">
          {name || 'Your goal'}
        </h2>
        <div className="flex flex-wrap justify-center gap-1.5 font-semibold text-[#DDEBE2]">
          <span className={chip}>
            <b className="num font-display font-extrabold text-white">{amount}</b>
          </span>
          <span className={chip}>{period}</span>
          <span className={chip}>{start}</span>
        </div>
      </div>

      <p className="w-full border-t border-dashed border-on-brand/25 pt-3.5 text-sm text-on-brand-muted text-balance wrap-anywhere">{caption}</p>
    </section>
  )
}
