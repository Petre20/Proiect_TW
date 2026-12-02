import { useMutation, useQueryClient } from '@tanstack/react-query'
import { toast } from 'sonner'
import { goalsApi } from './api'
import { errorMessage } from './lib/error-message'
import { goalKeys } from './queries'
import type { Goal, GoalInput } from './types'

function draftGoal(input: GoalInput, id: number): Goal {
  return {
    id,
    name: input.name,
    activity_type_id: input.activity_type_id ?? null,
    habit_id: input.habit_id ?? null,
    target_value: String(input.target_value),
    target_unit: input.target_unit,
    period: input.period,
    start_date: input.start_date,
    end_date: input.end_date ?? null,
    is_active: input.is_active ?? true,
    created_at: new Date().toISOString(),
  }
}

export function useCreateGoal() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: (input: GoalInput) => goalsApi.create(input),
    onMutate: async (input) => {
      await queryClient.cancelQueries({ queryKey: goalKeys.list() })
      const previous = queryClient.getQueryData<Goal[]>(goalKeys.list())
      // a list nobody opened yet is fetched fresh, so there is nothing to patch
      if (previous) {
        queryClient.setQueryData<Goal[]>(goalKeys.list(), [draftGoal(input, -Date.now()), ...previous])
      }
      return { previous }
    },
    onError: (error, _input, context) => {
      if (context?.previous) queryClient.setQueryData(goalKeys.list(), context.previous)
      toast.error(`Could not create the goal. ${errorMessage(error)}`)
    },
    onSettled: () => queryClient.invalidateQueries({ queryKey: goalKeys.list() }),
  })
}
