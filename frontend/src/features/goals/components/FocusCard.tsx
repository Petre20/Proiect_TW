import { Link } from 'react-router'
import { Button } from '@/components/ui/button'
import { ctaFor, type GoalCard } from '../lib/cards'
import { formatAmount, formatNumber, UNITS } from '../lib/draft'
import { GoalRing } from './GoalRing'

export function FocusCard({ card }: { card: GoalCard }) {
  const { goal } = card
  const cta = ctaFor(card)
  const left = Math.max(card.target - card.current, 0)

  return (
    <section
      aria-labelledby="focus-title"
      className="ink-panel grid grid-cols-[auto_minmax(0,1fr)] items-center gap-x-4 gap-y-4 rounded-3xl p-4 sm:grid-cols-[auto_minmax(0,1fr)_auto] sm:gap-x-6 sm:p-6"
    >
      <GoalRing percent={card.percent} source={card.source} tone="ink" className="size-22 sm:size-32" />
      <div className="min-w-0">
        <span className="text-xs font-extrabold tracking-widest text-volt uppercase">Closest to clearing</span>
        <h2 id="focus-title" className="mt-1 line-clamp-2 text-xl text-pretty text-white wrap-anywhere sm:text-2xl">
          {goal.name}
        </h2>
        <p className="mt-1.5 text-pretty text-on-brand-muted wrap-anywhere">
          <b className="num font-display text-white">
            {formatNumber(card.current)} of {formatNumber(card.target)}
          </b>{' '}
          {UNITS[goal.target_unit].short}. {formatAmount(goal.target_unit, left)} to go.
        </p>
        <div className="mt-3 flex flex-wrap gap-1.5 text-sm font-bold text-[#DDEBE2]">
          <span className="num rounded-full border border-white/20 bg-white/10 px-3 py-0.5">{card.percent}%</span>
          <span className="rounded-full border border-white/20 bg-white/10 px-3 py-0.5 wrap-anywhere">{card.when}</span>
        </div>
      </div>
      <Button asChild className="col-span-full sm:col-auto">
        <Link to={cta.to}>
          <span className="truncate">{cta.label}</span>
        </Link>
      </Button>
    </section>
  )
}
