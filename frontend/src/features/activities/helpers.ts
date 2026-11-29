import type { Activity } from './types'

const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

/** The API sends plain dates; read them as local dates so a session never slides to another day. */
export function parseDate(iso: string): Date {
  const [y, m, d] = iso.split('-').map(Number)
  return new Date(y, m - 1, d)
}

export function toIso(date: Date): string {
  const pad = (n: number) => String(n).padStart(2, '0')
  return `${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())}`
}

export function addDays(date: Date, days: number): Date {
  return new Date(date.getFullYear(), date.getMonth(), date.getDate() + days)
}

/** Weeks run Monday to Sunday. */
export function startOfWeek(date: Date): Date {
  return addDays(date, -((date.getDay() + 6) % 7))
}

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

function weekLabel(monday: Date, thisMonday: Date): string {
  const diff = Math.round((thisMonday.getTime() - monday.getTime()) / (7 * 86_400_000))
  if (diff === 0) return 'This week'
  if (diff === 1) return 'Last week'
  const sunday = addDays(monday, 6)
  const from = `${monday.getDate()} ${MONTHS[monday.getMonth()]}`
  const to = `${sunday.getDate()} ${MONTHS[sunday.getMonth()]}`
  return monday.getMonth() === sunday.getMonth()
    ? `${monday.getDate()} to ${to}`
    : `${from} to ${to}`
}

export type HistoryGroup = { label: string; items: Activity[] }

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
