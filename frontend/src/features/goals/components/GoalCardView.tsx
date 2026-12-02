import { Play, Plus, Trophy } from 'lucide-react'
import { useEffect } from 'react'
import { Link } from 'react-router'
import { usePlayEffect } from '@/components/stickers/use-play-effect'
import { Button } from '@/components/ui/button'
import { cn } from '@/lib/utils'
import { ctaFor, type CardState, type GoalCard } from '../lib/cards'
import { formatNumber, UNITS } from '../lib/draft'
import { GoalMenu } from './GoalMenu'
import { GoalRing } from './GoalRing'

const CHIP: Record<CardState, string> = {
  going: 'bg-muted text-muted-foreground',
  risk: 'bg-warm-soft text-warm-soft-text',
  soon: 'bg-muted text-muted-foreground',
  ended: 'bg-muted text-muted-foreground',
  done: 'bg-sun text-sun-foreground',
}

type Props = {
  card: GoalCard
  onToggle: () => void
  onDelete: () => void
}

export function GoalCardView({ card, onToggle, onDelete }: Props) {
  const { goal, state, unsaved } = card
  const paused = !goal.is_active
  const { play, fxProps } = usePlayEffect()
  const cta = ctaFor(card)

  useEffect(() => {
    if (state === 'done' && !paused) play()
  }, [state, paused, play])

  return (
    <article
      aria-label={goal.name}
      data-state={paused ? 'paused' : state}
      className="grid min-w-0 gap-3.5 rounded-3xl border-2 border-border bg-card p-4 transition-colors hover:border-foreground/35 data-[state=done]:border-go/35 data-[state=done]:bg-[color-mix(in_srgb,var(--go)_7%,var(--card))] data-[state=paused]:border-dashed data-[state=paused]:bg-muted sm:p-5"
    >
      <div className="flex items-start gap-3.5">
        <div {...fxProps} className={cn('relative shrink-0 pb-2.5', paused && 'opacity-75 grayscale')}>
          <GoalRing
            percent={card.percent}
            source={card.source}
            tone={state === 'risk' ? 'risk' : 'go'}
            dashed={state === 'soon'}
            className="size-[4.5rem] sm:size-20"
          />
          {state !== 'soon' && (
            <b className="num absolute bottom-0 left-1/2 -translate-x-1/2 rounded-full bg-foreground px-2 font-display text-xs font-extrabold text-background shadow-[0_2px_0_rgb(0_0_0/0.2)]">
              {card.percent}%
            </b>
          )}
        </div>

        <div className="grid min-w-0 flex-1 justify-items-start gap-1">
          <h2 className="line-clamp-2 text-lg leading-tight text-pretty wrap-anywhere">{goal.name}</h2>
          <p className="num font-semibold text-muted-foreground wrap-anywhere">
            <b className="font-display text-2xl font-extrabold tracking-tight text-foreground">{formatNumber(card.current)}</b>
            {' / '}
            {formatNumber(card.target)} {UNITS[goal.target_unit].short}
          </p>
          {!paused && (
            <span className={cn('inline-flex max-w-full items-center gap-1.5 rounded-full px-2.5 py-0.5 text-sm font-bold wrap-anywhere', CHIP[state])}>
              {state === 'done' && <Trophy aria-hidden="true" className="size-4 shrink-0" />}
              {card.chip}
            </span>
          )}
          <p className="text-sm font-semibold text-muted-foreground wrap-anywhere">
            {paused ? 'Paused · off your dashboard' : card.when}
          </p>
        </div>

        {!unsaved && <GoalMenu goalName={goal.name} paused={paused} onToggle={onToggle} onDelete={onDelete} />}
      </div>

      {!unsaved &&
        (paused ? (
          <Button variant="outline" size="sm" onClick={onToggle}>
            <Play aria-hidden="true" />
            Resume
          </Button>
        ) : (
          <Button asChild variant="outline" size="sm">
            <Link to={cta.to}>
              {cta.log && <Plus aria-hidden="true" strokeWidth={3} />}
              <span className="truncate">{cta.label}</span>
            </Link>
          </Button>
        ))}
    </article>
  )
}
