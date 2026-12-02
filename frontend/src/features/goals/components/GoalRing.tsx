import type { CSSProperties } from 'react'
import { cn } from '@/lib/utils'
import type { SourceOption } from '../lib/draft'
import { SourceArt } from './SourceArt'
import './goal-ring.css'

const TONES = {
  go: { track: 'stroke-border', fill: 'stroke-go' },
  risk: { track: 'stroke-border', fill: 'stroke-ember' },
  ink: {
    track: 'stroke-white/15',
    fill: 'stroke-volt [filter:drop-shadow(0_0_6px_color-mix(in_srgb,var(--volt)_55%,transparent))]',
  },
}

type Props = {
  percent: number
  source: SourceOption
  tone: keyof typeof TONES
  dashed?: boolean
  className?: string
}

export function GoalRing({ percent, source, tone, dashed, className }: Props) {
  return (
    <div
      className={cn('relative grid shrink-0 place-items-center', className)}
      style={{ '--v': percent } as CSSProperties}
    >
      <svg
        viewBox="0 0 88 88"
        aria-hidden="true"
        focusable="false"
        strokeWidth="8"
        strokeLinecap="round"
        className="absolute inset-0 size-full -rotate-90 overflow-visible fill-none"
      >
        <circle
          cx="44"
          cy="44"
          r="40"
          pathLength="100"
          className={cn(TONES[tone].track, dashed && '[stroke-dasharray:3_6]')}
        />
        {percent > 0 && (
          <circle cx="44" cy="44" r="40" pathLength="100" className={cn('goal-ring-fill', TONES[tone].fill)} />
        )}
      </svg>
      <div aria-hidden="true" className="grid size-[62%] place-items-center">
        <SourceArt source={source} className="size-full [--tilt:-4deg]" />
      </div>
    </div>
  )
}
