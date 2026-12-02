import { useMutation, useQueryClient } from '@tanstack/react-query'
import { toast } from 'sonner'
import { habitsApi } from '@/features/habits/api'
import { errorMessage } from '@/features/habits/lib/error-message'
import { habitKeys } from '@/features/habits/queries'
import { goalKeys } from '@/features/goals/queries'
import { optimistic } from '@/lib/optimistic'
import { dashboardKeys } from './queries'
import type { Dashboard } from './types'

type Toggle = { habitId: number; date: string; done: boolean }

/** Ticks or unticks a habit from the dashboard. The tick shows at once and is put back if the server refuses it. */
export function useToggleToday() {
  const queryClient = useQueryClient()
  const key = dashboardKeys.summary()

  return useMutation({
    mutationFn: ({ habitId, date, done }: Toggle) =>
      done ? habitsApi.complete(habitId, date) : habitsApi.uncomplete(habitId, date),
    onMutate: ({ habitId, done }) =>
      optimistic<Dashboard>(queryClient, key, (data) =>
        data && {
          ...data,
          today_habits: data.today_habits.map((habit) =>
            habit.id === habitId ? { ...habit, is_completed: done } : habit,
          ),
        },
      ),
    onError: (error, _toggle, rollback) => {
      rollback?.()
      toast.error(errorMessage(error))
    },
    onSettled: (_data, _error, { habitId }) =>
      Promise.all([
        queryClient.invalidateQueries({ queryKey: key }),
        queryClient.invalidateQueries({ queryKey: habitKeys.completions(habitId) }),
        queryClient.invalidateQueries({ queryKey: goalKeys.all }),
      ]),
  })
}
