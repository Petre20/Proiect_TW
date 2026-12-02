import { Trophy } from 'lucide-react'
import { cn } from '@/lib/utils'
import type { GoalCard } from '../lib/cards'

const TONE: Record<GoalCard['state'], string> = {
  going: 'bg-muted text-muted-foreground',
  risk: 'bg-warm-soft text-warm-soft-text',
  soon: 'bg-muted text-muted-foreground',
  ended: 'bg-muted text-muted-foreground',
  done: 'bg-sun text-sun-foreground',
}

/** The short status under a goal: what is left, or that it is reached. */
export function GoalChip({ card, className }: { card: GoalCard; className?: string }) {
  return (
    <span
      className={cn(
        'inline-flex max-w-full items-center gap-1.5 rounded-full px-2.5 py-0.5 text-sm font-bold wrap-anywhere',
        TONE[card.state],
        className,
      )}
    >
      {card.state === 'done' && <Trophy aria-hidden="true" className="size-4 shrink-0" />}
      {card.chip}
    </span>
  )
}
