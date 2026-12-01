import { queryOptions } from '@tanstack/react-query'
import { activitiesApi, loadTypesWithDefaults } from './api'
import { sortTypes } from './lib/type-fields'
import type { ActivityFilters } from './types'

export const activityKeys = {
  all: ['activities'] as const,
  types: () => [...activityKeys.all, 'types'] as const,
  lists: () => [...activityKeys.all, 'list'] as const,
  list: (filters: ActivityFilters) => [...activityKeys.lists(), filters] as const,
}

export const typesQuery = queryOptions({
  queryKey: activityKeys.types(),
  queryFn: loadTypesWithDefaults,
  select: sortTypes,
  staleTime: 5 * 60_000,
})

export const activitiesQuery = (filters: ActivityFilters) =>
  queryOptions({
    queryKey: activityKeys.list(filters),
    queryFn: ({ signal }) => activitiesApi.list(filters, signal),
  })

/** Everything logged inside one week; a person logs a handful, so one page of 100 is plenty. */
export const weekQuery = (startDate: string, endDate: string) =>
  activitiesQuery({ startDate, endDate, pageSize: 100 })
