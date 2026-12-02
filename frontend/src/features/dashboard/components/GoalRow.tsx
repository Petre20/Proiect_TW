import { Link } from 'react-router'
import { usePlayEffect } from '@/components/stickers/use-play-effect'
import { GoalChip } from '@/features/goals/components/GoalChip'
import { GoalRing } from '@/features/goals/components/GoalRing'
import type { GoalCard } from '@/features/goals/lib/cards'
import { formatNumber, UNITS } from '@/features/goals/lib/draft'

export function GoalRow({ card }: { card: GoalCard }) {
  const { goal, state } = card
  const { fxProps } = usePlayEffect()

  return (
    <li className="border-t-2 border-muted first:border-t-0">
      <Link
        to="/goals"
        {...fxProps}
        className="grid grid-cols-[auto_minmax(0,1fr)] items-center gap-3.5 rounded-2xl py-2.5 hover:bg-muted"
      >
        <GoalRing
          percent={card.percent}
          source={card.source}
          tone={state === 'risk' ? 'risk' : 'go'}
          dashed={state === 'soon'}
          className="size-16"
        />
        <span className="grid min-w-0 justify-items-start gap-0.5">
          <b className="line-clamp-2 text-base leading-tight font-extrabold wrap-anywhere">{goal.name}</b>
          <span className="num text-sm font-semibold text-muted-foreground">
            <b className="font-display text-base font-extrabold tracking-tight text-foreground">{formatNumber(card.current)}</b>
            {' / '}
            {formatNumber(card.target)} {UNITS[goal.target_unit].short}
          </span>
          <GoalChip card={card} className="mt-0.5" />
        </span>
      </Link>
    </li>
  )
}
