import { Link } from 'react-router'
import { Panel, PanelLink } from '@/components/Panel'
import { TypeSticker } from '@/components/stickers/TypeSticker'
import { Button } from '@/components/ui/button'
import { formatDay } from '@/lib/dates'
import { formatMinutes } from '@/lib/format'
import type { RecentActivity } from '../types'

const SHOWN = 3

function amount(activity: RecentActivity): string {
  const parts = []
  if (activity.duration_minutes) parts.push(formatMinutes(activity.duration_minutes))
  if (activity.distance_km && Number(activity.distance_km) > 0) parts.push(`${Number(activity.distance_km)} km`)
  return parts.join(' · ')
}

export function RecentCard({ activities }: { activities: readonly RecentActivity[] }) {
  if (activities.length === 0) {
    return (
      <Panel title="Recent">
        <p className="mb-3 text-muted-foreground text-pretty">Everything you log shows up here.</p>
        <Button asChild variant="outline" size="sm">
          <Link to="/activities/log">Log your first session</Link>
        </Button>
      </Panel>
    )
  }

  return (
    <Panel title="Recent" aside={<PanelLink to="/activities">See all</PanelLink>}>
      <ul>
        {activities.slice(0, SHOWN).map((activity) => (
          <li key={activity.id} className="border-t-2 border-muted first:border-t-0">
            <Link
              to="/activities"
              data-fx=""
              className="grid grid-cols-[auto_minmax(0,1fr)_auto] items-center gap-3.5 rounded-2xl py-2.5 hover:bg-muted"
            >
              <TypeSticker typeName={activity.activity_type_name} className="size-10" />
              <span className="grid min-w-0">
                <b className="truncate text-lg leading-tight font-extrabold">{activity.activity_type_name}</b>
                <span className="num text-sm font-semibold text-muted-foreground">
                  {formatDay(activity.activity_date)}
                  {activity.start_time && ` · ${activity.start_time.slice(0, 5)}`}
                </span>
              </span>
              <span className="num text-right font-bold whitespace-nowrap text-muted-foreground">{amount(activity)}</span>
            </Link>
          </li>
        ))}
      </ul>
    </Panel>
  )
}
