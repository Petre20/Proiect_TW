import { MoreHorizontal, Pause, Pencil, Play, Trash2 } from 'lucide-react'
import { DropdownMenu } from 'radix-ui'
import { Link } from 'react-router'
import { cn } from '@/lib/utils'

const ITEM =
  'flex w-full cursor-pointer items-center gap-2.5 rounded-xl px-3 py-2.5 text-label font-bold outline-none data-[highlighted]:bg-muted [&_svg]:size-4.5'

type Props = {
  goalId: number
  goalName: string
  paused: boolean
  onToggle: () => void
  onDelete: () => void
}

export function GoalMenu({ goalId, goalName, paused, onToggle, onDelete }: Props) {
  return (
    <DropdownMenu.Root>
      <DropdownMenu.Trigger
        aria-label={`More for ${goalName}`}
        className="-mt-1.5 -mr-1.5 grid size-11 shrink-0 cursor-pointer place-items-center rounded-xl text-muted-foreground outline-offset-2 hover:bg-muted hover:text-foreground data-[state=open]:bg-muted data-[state=open]:text-foreground"
      >
        <MoreHorizontal aria-hidden="true" className="size-5" />
      </DropdownMenu.Trigger>
      <DropdownMenu.Portal>
        <DropdownMenu.Content
          align="end"
          sideOffset={6}
          className={cn(
            'z-50 min-w-44 rounded-2xl border-2 border-border bg-card p-1.5 shadow-[0_4px_0_var(--border),0_18px_30px_-14px_rgb(15_61_46/0.5)]',
            'data-[state=open]:animate-in data-[state=open]:fade-in-0 data-[state=open]:zoom-in-95',
          )}
        >
          <DropdownMenu.Item asChild className={ITEM}>
            <Link to={`/goals/${goalId}/edit`}>
              <Pencil aria-hidden="true" />
              Edit
            </Link>
          </DropdownMenu.Item>
          <DropdownMenu.Item onSelect={onToggle} className={ITEM}>
            {paused ? <Play aria-hidden="true" /> : <Pause aria-hidden="true" />}
            {paused ? 'Resume' : 'Pause'}
          </DropdownMenu.Item>
          <DropdownMenu.Item onSelect={onDelete} className={cn(ITEM, 'text-destructive-text')}>
            <Trash2 aria-hidden="true" />
            Delete
          </DropdownMenu.Item>
        </DropdownMenu.Content>
      </DropdownMenu.Portal>
    </DropdownMenu.Root>
  )
}
