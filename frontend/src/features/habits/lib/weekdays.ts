import type { Habit } from '../types'

export const WEEKDAY_NAMES = [
  'Monday',
  'Tuesday',
  'Wednesday',
  'Thursday',
  'Friday',
  'Saturday',
  'Sunday',
]
export const WEEKDAY_SHORT = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

export const ALL_WEEKDAYS = [1, 2, 3, 4, 5, 6, 7]
export const WORKWEEK = [1, 2, 3, 4, 5]
export const WEEKEND = [6, 7]

/** "Every day", "Mon to Fri", "Weekends", "Sundays", or the short names. */
export function frequencyLabel(weekdays: readonly number[]): string {
  const days = [...weekdays].sort((a, b) => a - b)
  if (days.length === 0 || days.length === 7) return 'Every day'
  const key = days.join()
  if (key === WORKWEEK.join()) return 'Mon to Fri'
  if (key === WEEKEND.join()) return 'Weekends'
  if (days.length === 1) return `${WEEKDAY_NAMES[days[0] - 1]}s`
  return days.map((day) => WEEKDAY_SHORT[day - 1]).join(', ')
}

export const habitFrequency = (habit: Habit) => frequencyLabel(habit.weekdays)

/** A sentence for the preview: "Shows up every day." or "Shows up 5 days a week. Mon to Fri." */
export function scheduleCaption(weekdays: readonly number[]): string {
  if (weekdays.length === 0) return 'Pick at least one day.'
  if (weekdays.length === 7) return 'Shows up every day.'
  const count = `${weekdays.length} ${weekdays.length === 1 ? 'day' : 'days'} a week`
  return `Shows up ${count}. ${frequencyLabel(weekdays)}.`
}
