import { addDays, startOfWeek, toIso } from '@/lib/dates'
import type { Activity } from '../types'

export type LaneDay = {
  iso: string
  /** 0 is Monday. */
  weekday: number
  isToday: boolean
  sessions: Activity[]
  minutes: number
  /** The longest session of the day, the one whose sticker stands on the podium. */
  main: Activity | null
}

/** The seven days of the week containing `today`, with what was logged on each. */
export function buildWeek(activities: Activity[], today: Date): LaneDay[] {
  const monday = startOfWeek(today)
  const todayIso = toIso(today)
  return Array.from({ length: 7 }, (_, weekday) => {
    const iso = toIso(addDays(monday, weekday))
    const sessions = activities.filter((a) => a.activity_date === iso)
    const minutes = sessions.reduce((sum, a) => sum + (a.duration_minutes ?? 0), 0)
    const main = sessions.reduce<Activity | null>(
      (best, a) => (!best || (a.duration_minutes ?? 0) > (best.duration_minutes ?? 0) ? a : best),
      null,
    )
    return { iso, weekday, isToday: iso === todayIso, sessions, minutes, main }
  })
}

export function weekTotals(days: LaneDay[]) {
  const all = days.flatMap((d) => d.sessions)
  const km = all.reduce((sum, a) => sum + Number(a.distance_km ?? 0), 0)
  return {
    sessions: all.length,
    minutes: days.reduce((sum, d) => sum + d.minutes, 0),
    km: Math.round(km * 10) / 10,
  }
}
