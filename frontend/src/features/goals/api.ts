import { http } from '@/lib/http'
import type { Goal, GoalInput } from './types'

export const goalsApi = {
  list: (isActive?: boolean) =>
    http.get<Goal[]>('/goals', { params: { is_active: isActive } }).then((r) => r.data),
  create: (input: GoalInput) => http.post<Goal>('/goals', input).then((r) => r.data),
}
