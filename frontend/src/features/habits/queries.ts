import { queryOptions } from '@tanstack/react-query'
import { habitsApi } from './api'

export const habitKeys = {
  all: ['habits'] as const,
  list: () => [...habitKeys.all, 'list'] as const,
  completions: (habitId: number) => [...habitKeys.all, 'completions', habitId] as const,
}

export const habitsQuery = queryOptions({
  queryKey: habitKeys.list(),
  queryFn: () => habitsApi.list(),
})

/** Every tick of one habit. A person ticks at most once a day, so the whole list stays small. */
export const completionsQuery = (habitId: number) =>
  queryOptions({
    queryKey: habitKeys.completions(habitId),
    queryFn: ({ signal }) => habitsApi.completions(habitId, {}, signal),
  })
