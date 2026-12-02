import { useQuery } from '@tanstack/react-query'
import { Panel, PanelLink } from '@/components/Panel'
import { addDays, parseDate, toIso } from '@/lib/dates'
import { weekStatsQuery } from '../queries'
import type { Dashboard } from '../types'
import { MinutesChart } from './MinutesChart'

function comparison(now: number, before: number): string {
  if (now === before) return 'same as last week.'
  return `${Math.abs(now - before)} ${now > before ? 'more' : 'fewer'} than last week.`
}

export function MinutesCard({ data }: { data: Dashboard }) {
  const lastStart = toIso(addDays(parseDate(data.week_start), -7))
  const lastEnd = toIso(addDays(parseDate(data.week_start), -1))
  const last = useQuery(weekStatsQuery(lastStart, lastEnd)).data

  const total = data.weekly_summary.duration_minutes ?? 0
  const before = last?.summary.duration_minutes ?? 0
  const note = last && before > 0 ? comparison(total, before) : null

  return (
    <Panel title="Active minutes" aside={<PanelLink to="/statistics">Statistics</PanelLink>}>
      <p className="num -mt-1 mb-3.5 text-sm text-muted-foreground">
        <b className="font-display text-base font-extrabold text-foreground">{total}</b>{' '}
        {total === 0 ? 'minutes so far this week.' : `min so far${note ? `, ${note}` : ' this week.'}`}
      </p>
      <MinutesChart days={data.weekly_series} previous={last?.daily} todayIso={data.date} />
    </Panel>
  )
}
