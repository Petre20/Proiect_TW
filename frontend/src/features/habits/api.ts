import { http } from '@/lib/http'
import type { CompletionRange, Habit, HabitCompletion, HabitInput, HabitPatch } from './types'

export const habitsApi = {
  list: (isActive?: boolean) =>
    http.get<Habit[]>('/habits', { params: { is_active: isActive } }).then((r) => r.data),
  create: (input: HabitInput) => http.post<Habit>('/habits', input).then((r) => r.data),
  update: (id: number, patch: HabitPatch) =>
    http.patch<Habit>(`/habits/${id}`, patch).then((r) => r.data),

  completions: (id: number, range: CompletionRange = {}, signal?: AbortSignal) =>
    http
      .get<HabitCompletion[]>(`/habits/${id}/completions`, {
        signal,
        params: { start_date: range.startDate, end_date: range.endDate },
      })
      .then((r) => r.data),
  complete: (id: number, date: string) =>
    http.put<HabitCompletion>(`/habits/${id}/completions/${date}`).then((r) => r.data),
  uncomplete: (id: number, date: string) =>
    http.delete<void>(`/habits/${id}/completions/${date}`).then(() => undefined),
}
