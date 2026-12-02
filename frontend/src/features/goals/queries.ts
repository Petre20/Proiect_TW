import { queryOptions } from '@tanstack/react-query'
import { goalsApi } from './api'

export const goalKeys = {
  all: ['goals'] as const,
  list: () => [...goalKeys.all, 'list'] as const,
}

export const goalsQuery = queryOptions({
  queryKey: goalKeys.list(),
  queryFn: () => goalsApi.list(),
})
