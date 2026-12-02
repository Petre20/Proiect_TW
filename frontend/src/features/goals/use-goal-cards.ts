import { useQueries, useQuery, useQueryClient } from '@tanstack/react-query'
import { useState } from 'react'
import { typesQuery } from '@/features/activities/queries'
import { habitsQuery } from '@/features/habits/queries'
import { useHabitSticker } from '@/features/habits/use-habit-sticker'
import { makeCard, sourceOf } from './lib/cards'
import { goalKeys, goalProgressQuery, goalsQuery } from './queries'

/** Every goal with its progress from the server, its picture and the words that go on its card. */
export function useGoalCards() {
  const queryClient = useQueryClient()
  const [today] = useState(() => new Date())
  const goals = useQuery(goalsQuery)
  const types = useQuery(typesQuery)
  const habits = useQuery(habitsQuery)
  const stickerOf = useHabitSticker()

  const progress = useQueries({
    queries: (goals.data ?? []).map((goal) => ({ ...goalProgressQuery(goal.id), enabled: goal.id > 0 })),
    combine: (results) => ({
      data: results.map((result) => result.data),
      loading: results.some((result) => result.isLoading),
      failed: results.some((result) => result.isError),
      fetching: results.some((result) => result.isFetching),
    }),
  })

  const sources = { types: types.data ?? [], habits: habits.data ?? [], stickerOf }
  const cards = (goals.data ?? []).map((goal, i) => makeCard(goal, progress.data[i], sourceOf(goal, sources), today))

  return {
    cards,
    loading: goals.isPending || types.isPending || habits.isPending || progress.loading,
    failed: goals.isError || progress.failed,
    fetching: goals.isFetching || progress.fetching,
    refetch: () => queryClient.refetchQueries({ queryKey: goalKeys.all }),
  }
}
