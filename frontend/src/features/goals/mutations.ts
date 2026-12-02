import { useMutation, useQueryClient, type QueryClient } from '@tanstack/react-query'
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

/** Shows the change in the list at once and hands back what to put there if the server says no. */
async function changeList(queryClient: QueryClient, update: (goals: Goal[]) => Goal[]) {
  await queryClient.cancelQueries({ queryKey: goalKeys.list() })
  const previous = queryClient.getQueryData<Goal[]>(goalKeys.list())
  queryClient.setQueryData<Goal[]>(goalKeys.list(), (list = []) => update(list))
  return previous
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

function useSetActive() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: ({ id, active }: { id: number; active: boolean }) => goalsApi.update(id, { is_active: active }),
    onMutate: ({ id, active }) =>
      changeList(queryClient, (list) => list.map((goal) => (goal.id === id ? { ...goal, is_active: active } : goal))),
    onError: (error, _variables, previous) => {
      if (previous) queryClient.setQueryData(goalKeys.list(), previous)
      toast.error(`Could not change the goal. ${errorMessage(error)}`)
    },
    onSettled: () => queryClient.invalidateQueries({ queryKey: goalKeys.list() }),
  })
}

/** Pauses or resumes a goal straight away. A pause offers a way back. */
export function usePauseGoal() {
  const { mutate } = useSetActive()

  function setActive(goal: Goal, active: boolean) {
    mutate({ id: goal.id, active })
    if (active) {
      toast.success(`${goal.name} is back on.`)
    } else {
      toast(`${goal.name} paused.`, {
        description: 'It keeps its place, and you can resume it any time.',
        action: { label: 'Undo', onClick: () => setActive(goal, true) },
      })
    }
  }

  return { pause: (goal: Goal) => setActive(goal, false), resume: (goal: Goal) => setActive(goal, true) }
}

export function useDeleteGoal() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: (goal: Goal) => goalsApi.remove(goal.id),
    onMutate: (goal) => changeList(queryClient, (list) => list.filter((item) => item.id !== goal.id)),
    onSuccess: (_data, goal) => {
      queryClient.removeQueries({ queryKey: goalKeys.progress(goal.id) })
      toast.success(`${goal.name} deleted.`)
    },
    onError: (error, _goal, previous) => {
      if (previous) queryClient.setQueryData(goalKeys.list(), previous)
      toast.error(`Could not delete the goal. ${errorMessage(error)}`)
    },
    onSettled: () => queryClient.invalidateQueries({ queryKey: goalKeys.list() }),
  })
}
