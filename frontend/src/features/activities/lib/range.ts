import { addDays, startOfWeek, toIso } from '@/lib/dates'

export type RangePreset = 'all' | 'week' | 'month' | 'last30'

export const RANGE_LABELS: Record<RangePreset, string> = {
  all: 'All time',
  week: 'This week',
  month: 'This month',
  last30: 'Last 30 days',
}

/** The `start_date` and `end_date` the API takes for a preset; both stay open for all time. */
export function rangeFor(preset: RangePreset, today: Date): { startDate?: string; endDate?: string } {
  switch (preset) {
    case 'week': {
      const monday = startOfWeek(today)
      return { startDate: toIso(monday), endDate: toIso(addDays(monday, 6)) }
    }
    case 'month':
      return {
        startDate: toIso(new Date(today.getFullYear(), today.getMonth(), 1)),
        endDate: toIso(new Date(today.getFullYear(), today.getMonth() + 1, 0)),
      }
    case 'last30':
      return { startDate: toIso(addDays(today, -29)), endDate: toIso(today) }
    default:
      return {}
  }
}
