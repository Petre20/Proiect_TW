import { http } from '@/lib/http'
import type { Goal, GoalInput, GoalProgress } from './types'

export const goalsApi = {
  list: (isActive?: boolean) =>
    http.get<Goal[]>('/goals', { params: { is_active: isActive } }).then((r) => r.data),
  create: (input: GoalInput) => http.post<Goal>('/goals', input).then((r) => r.data),
  update: (id: number, patch: Partial<GoalInput>) =>
    http.patch<Goal>(`/goals/${id}`, patch).then((r) => r.data),
  remove: (id: number) => http.delete<void>(`/goals/${id}`).then(() => undefined),
  progress: (id: number, signal?: AbortSignal) =>
    http.get<GoalProgress>(`/goals/${id}/progress`, { signal }).then((r) => r.data),
}
