import { Link } from 'react-router'
import { Sticker } from '@/components/stickers/Sticker'
import { Button } from '@/components/ui/button'

type Props = {
  /** `none`: nothing logged yet. `filtered`: the filters hide everything. */
  variant: 'none' | 'filtered'
  onReset?: () => void
}

export function EmptyState({ variant, onReset }: Props) {
  const none = variant === 'none'
  return (
    <div className="grid justify-items-center gap-3 px-4 py-10 text-center">
      <Sticker name={none ? 'running' : 'yoga'} ghost className="size-20" />
      <h3 className="text-xl">{none ? 'No sessions yet' : 'Nothing matches'}</h3>
      <p className="max-w-[34ch] text-muted-foreground text-pretty">
        {none
          ? 'Log your first session and it will stand on this week’s track.'
          : 'No sessions fit this type and date range. Clear the filters to see everything.'}
      </p>
      {none ? (
        <Button asChild>
          <Link to="/activities/log">Log a session</Link>
        </Button>
      ) : (
        <Button variant="outline" onClick={onReset}>
          Clear filters
        </Button>
      )}
    </div>
  )
}
