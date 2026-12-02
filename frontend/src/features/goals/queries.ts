import { queryOptions } from '@tanstack/react-query'
import { goalsApi } from './api'

export const goalKeys = {
  all: ['goals'] as const,
  list: () => [...goalKeys.all, 'list'] as const,
  progress: (id: number) => [...goalKeys.all, 'progress', id] as const,
}

export const goalsQuery = queryOptions({
  queryKey: goalKeys.list(),
  queryFn: () => goalsApi.list(),
})

// activities and ticks change it from other screens, so it is fetched again on every visit
export const goalProgressQuery = (id: number) =>
  queryOptions({
    queryKey: goalKeys.progress(id),
    queryFn: ({ signal }) => goalsApi.progress(id, signal),
    staleTime: 0,
  })
