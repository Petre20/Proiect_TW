import { queryOptions } from '@tanstack/react-query'
import { dashboardApi } from './api'

export const dashboardKeys = {
  all: ['dashboard'] as const,
  summary: () => [...dashboardKeys.all, 'summary'] as const,
  week: (startDate: string, endDate: string) => [...dashboardKeys.all, 'week', startDate, endDate] as const,
}

// ticks and activities change it from other screens, so it is fetched again on every visit
export const dashboardQuery = queryOptions({
  queryKey: dashboardKeys.summary(),
  queryFn: ({ signal }) => dashboardApi.get(signal),
  staleTime: 0,
})

/** One finished week, for the chart's comparison with this one. */
export const weekStatsQuery = (startDate: string, endDate: string) =>
  queryOptions({
    queryKey: dashboardKeys.week(startDate, endDate),
    queryFn: ({ signal }) => dashboardApi.week(startDate, endDate, signal),
    staleTime: 5 * 60_000,
  })
