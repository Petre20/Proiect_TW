import { useMutation, useQueryClient, type QueryClient } from '@tanstack/react-query'
import { toast } from 'sonner'
import { optimistic } from '@/lib/optimistic'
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

const changeList = (queryClient: QueryClient, update: (goals: Goal[]) => Goal[]) =>
  optimistic<Goal[]>(queryClient, goalKeys.list(), (list = []) => update(list))

export function useCreateGoal() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: (input: GoalInput) => goalsApi.create(input),
    // a list nobody opened yet is fetched fresh, so there is nothing to patch
    onMutate: (input) =>
      optimistic<Goal[]>(queryClient, goalKeys.list(), (list) => list && [draftGoal(input, -Date.now()), ...list]),
    onError: (error, _input, rollback) => {
      rollback?.()
      toast.error(`Could not create the goal. ${errorMessage(error)}`)
    },
    onSettled: () => queryClient.invalidateQueries({ queryKey: goalKeys.list() }),
  })
}

export function useUpdateGoal() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: ({ id, input }: { id: number; input: GoalInput }) => goalsApi.update(id, input),
    onMutate: ({ id, input }) =>
      changeList(queryClient, (list) =>
        list.map((goal) =>
          goal.id === id ? { ...draftGoal(input, id), is_active: goal.is_active, created_at: goal.created_at } : goal,
        ),
      ),
    onError: (error, _variables, rollback) => {
      rollback?.()
      toast.error(`Could not save the goal. ${errorMessage(error)}`)
    },
    onSettled: () => queryClient.invalidateQueries({ queryKey: goalKeys.all }),
  })
}

function useSetActive() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: ({ id, active }: { id: number; active: boolean }) => goalsApi.update(id, { is_active: active }),
    onMutate: ({ id, active }) =>
      changeList(queryClient, (list) => list.map((goal) => (goal.id === id ? { ...goal, is_active: active } : goal))),
    onError: (error, _variables, rollback) => {
      rollback?.()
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
    onError: (error, _goal, rollback) => {
      rollback?.()
      toast.error(`Could not delete the goal. ${errorMessage(error)}`)
    },
    onSettled: () => queryClient.invalidateQueries({ queryKey: goalKeys.list() }),
  })
}
