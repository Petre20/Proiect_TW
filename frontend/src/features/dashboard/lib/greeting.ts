import { formatLongDay, parseDate } from '@/lib/dates'
import type { Dashboard } from '../types'

export function greeting(hour: number, name: string): string {
  const word = hour < 12 ? 'Good morning' : hour < 18 ? 'Good afternoon' : 'Good evening'
  return `${word}, ${name}`
}

/** Days since the latest logged session, or null when nothing was ever logged. */
export function daysSinceLast(data: Dashboard): number | null {
  const last = data.recent_activities[0]?.activity_date
  if (!last) return null
  return Math.round((parseDate(data.date).getTime() - parseDate(last).getTime()) / 864e5)
}

export function subtitle(data: Dashboard): string {
  const date = formatLongDay(parseDate(data.date))
  const habits = data.today_habits
  if (habits.length === 0) return date
  const done = habits.filter((habit) => habit.is_completed).length
  return `${date} · ${done} of ${habits.length} habits done`
}

/** A nudge for the lane when the week is still empty; null once there is a session to talk about. */
export function laneNote(data: Dashboard): string | null {
  if ((data.weekly_summary.activity_count ?? 0) > 0) return null
  const days = daysSinceLast(data)
  if (days === null) return 'Your first session clears the first hurdle.'
  if (days <= 1) return 'Your week is open. A short one counts too.'
  return `${days} days since your last workout. A short one counts too.`
}
