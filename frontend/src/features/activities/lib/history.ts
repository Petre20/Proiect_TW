import { addDays, formatRange, parseDate, startOfWeek, toIso } from '@/lib/dates'
import type { Activity } from '../types'

export type HistoryGroup = { label: string; items: Activity[] }

function weekLabel(monday: Date, thisMonday: Date): string {
  const weeksAgo = Math.round((thisMonday.getTime() - monday.getTime()) / (7 * 86_400_000))
  if (weeksAgo === 0) return 'This week'
  if (weeksAgo === 1) return 'Last week'
  return formatRange(monday, addDays(monday, 6))
}

/** Groups newest-first rows by calendar week, keeping the order they arrive in. */
export function groupByWeek(activities: Activity[], today: Date): HistoryGroup[] {
  const thisMonday = startOfWeek(today)
  const groups = new Map<string, HistoryGroup>()
  for (const activity of activities) {
    const monday = startOfWeek(parseDate(activity.activity_date))
    const key = toIso(monday)
    const group = groups.get(key) ?? { label: weekLabel(monday, thisMonday), items: [] }
    group.items.push(activity)
    groups.set(key, group)
  }
  return [...groups.values()]
}
