import { cn } from '@/lib/utils'
import type { Intensity } from '../types'
import './intensity-picker.css'

const BOLT = 'M7.4 1.2 2 9.1h3.5L4.6 14.8 10 6.9H6.5z'

/** The same colours and lettering as the intensity picker, so a level looks the same wherever it appears. */
const LEVELS: Record<Intensity, { n: number; label: string; face: string; edge: string }> = {
  light: { n: 1, label: 'Light', face: '#5BD08A', edge: '#15803D' },
  moderate: { n: 2, label: 'Moderate', face: '#FFC23D', edge: '#A87800' },
  hard: { n: 3, label: 'Hard', face: '#FF7F3F', edge: '#B24A15' },
}

function MiniBolt({ face, edge }: { face: string; edge: string }) {
  return (
    <svg viewBox="0 0 12 17" aria-hidden="true" focusable="false" className="-mx-px h-5 w-3.5 overflow-visible">
      <path d={BOLT} transform="translate(.5 .9)" fill={edge} stroke={edge} strokeWidth="1" strokeLinejoin="round" />
      <path d={BOLT} fill={face} stroke={edge} strokeWidth=".8" strokeLinejoin="round" />
      <path d="M7.4 1.2 2 9.1h3.5l1-2.2z" fill="#fff" opacity=".55" />
      <path d="M5.5 9.1 4.6 14.8 10 6.9H6.5z" fill="#000" opacity=".14" />
    </svg>
  )
}

type Props = {
  level: Intensity | null
  /** Hides the word, keeping it for screen readers. */
  compact?: boolean
  className?: string
}

/**
 * One, two or three bolts in the level's colour, with its name lettered beside them. Nothing is drawn without a level.
 * The page must render `BevelDefs` once for the bevel on the word.
 */
export function IntensityBars({ level, compact, className }: Props) {
  if (!level) return null
  const { n, label, face, edge } = LEVELS[level]
  return (
    <span title={compact ? label : undefined} className={cn('inline-flex items-center gap-2.5', className)}>
      <span aria-hidden="true" className="inline-flex items-center">
        {Array.from({ length: n }, (_, i) => (
          <MiniBolt key={i} face={face} edge={edge} />
        ))}
      </span>
      {compact ? (
        <span className="sr-only">{label}</span>
      ) : (
        <span className="ip-nm ip-word" data-n={n} data-t={label}>
          {label}
        </span>
      )}
    </span>
  )
}
