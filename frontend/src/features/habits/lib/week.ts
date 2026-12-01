import { addDays, startOfWeek, toIso } from '@/lib/dates'
import { isoWeekday } from './track'

export type WeekDay = {
  iso: string
  /** 1 is Monday. */
  weekday: number
  isToday: boolean
}

/** The seven days of the week `offset` weeks away from the one holding `today`; 0 is this week, -1 the one before. */
export function weekDays(offset: number, today: Date): WeekDay[] {
  const monday = addDays(startOfWeek(today), offset * 7)
  const todayIso = toIso(today)
  return Array.from({ length: 7 }, (_, i) => {
    const date = addDays(monday, i)
    return { iso: toIso(date), weekday: isoWeekday(date), isToday: toIso(date) === todayIso }
  })
}
