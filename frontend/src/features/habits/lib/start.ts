import { addDays, formatDay, toIso } from '@/lib/dates'

/** How many days from today a new habit can start. */
export const START_CHOICES = [
  { value: 0, label: 'Today' },
  { value: 1, label: 'Tomorrow' },
  { value: 7, label: 'In a week' },
] as const

export function startLabel(startInDays: number, today: Date): string {
  if (startInDays === 0) return 'Starts today'
  if (startInDays === 1) return 'Starts tomorrow'
  return `Starts ${formatDay(toIso(addDays(today, startInDays)))}`
}
