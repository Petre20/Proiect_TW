import { Link } from 'react-router'
import { Panel, PanelLink } from '@/components/Panel'
import { Button } from '@/components/ui/button'
import type { GoalCard } from '@/features/goals/lib/cards'
import { GoalRow } from './GoalRow'

const SHOWN = 3

export function GoalsCard({ cards }: { cards: readonly GoalCard[] }) {
  if (cards.length === 0) {
    return (
      <Panel title="Goals">
        <p className="mb-3 text-muted-foreground text-pretty">Pick a number to chase and we will keep score.</p>
        <Button asChild variant="outline" size="sm">
          <Link to="/goals/new">Set a goal</Link>
        </Button>
      </Panel>
    )
  }

  return (
    <Panel title="Goals" aside={<PanelLink to="/goals">{cards.length > SHOWN ? `All ${cards.length}` : 'Manage'}</PanelLink>}>
      <ul>
        {cards.slice(0, SHOWN).map((card) => (
          <GoalRow key={card.goal.id} card={card} />
        ))}
      </ul>
    </Panel>
  )
}
