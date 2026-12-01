import { useQueries, useQuery, useQueryClient } from '@tanstack/react-query'
import { useMemo } from 'react'
import { isUnsaved } from './lib/habits'
import { makeTrack } from './lib/track'
import { completionsQuery, habitKeys, habitsQuery } from './queries'

/** Every habit with its ticks. A habit still being saved has none to fetch yet. */
export function useHabitTracks() {
  const queryClient = useQueryClient()
  const habits = useQuery(habitsQuery)

  const completions = useQueries({
    queries: (habits.data ?? []).map((habit) => ({
      ...completionsQuery(habit.id),
      enabled: !isUnsaved(habit),
    })),
    combine: (results) => ({
      data: results.map((result) => result.data),
      loading: results.some((result) => result.isLoading),
      failed: results.some((result) => result.isError),
      fetching: results.some((result) => result.isFetching),
    }),
  })

  const tracks = useMemo(
    () => (habits.data ?? []).map((habit, i) => makeTrack(habit, completions.data[i] ?? [])),
    [habits.data, completions.data],
  )

  return {
    tracks,
    loading: habits.isPending || completions.loading,
    failed: habits.isError || completions.failed,
    fetching: habits.isFetching || completions.fetching,
    refetch: () => queryClient.refetchQueries({ queryKey: habitKeys.all }),
  }
}
