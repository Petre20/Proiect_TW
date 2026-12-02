import { http } from '@/lib/http'
import type { Dashboard, Statistics } from './types'

export const dashboardApi = {
  get: (signal?: AbortSignal) => http.get<Dashboard>('/dashboard', { signal }).then((r) => r.data),
  week: (startDate: string, endDate: string, signal?: AbortSignal) =>
    http
      .get<Statistics>('/statistics', { signal, params: { start_date: startDate, end_date: endDate } })
      .then((r) => r.data),
}
