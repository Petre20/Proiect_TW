import { http, ApiError, toApiError } from '@/lib/http'
import { DEFAULT_TYPE_NAMES } from './lib/type-fields'
import type { Activity, ActivityFilters, ActivityInput, ActivityPage, ActivityType } from './types'

export const activitiesApi = {
  types: () => http.get<ActivityType[]>('/activity-types').then((r) => r.data),
  createType: (name: string) =>
    http.post<ActivityType>('/activity-types', { name }).then((r) => r.data),

  list: (filters: ActivityFilters, signal?: AbortSignal) =>
    http
      .get<ActivityPage>('/activities', {
        signal,
        params: {
          page: filters.page,
          page_size: filters.pageSize,
          activity_type_id: filters.typeId,
          start_date: filters.startDate,
          end_date: filters.endDate,
        },
      })
      .then((r) => r.data),
  create: (input: ActivityInput) => http.post<Activity>('/activities', input).then((r) => r.data),
  update: (id: number, input: Partial<ActivityInput>) =>
    http.patch<Activity>(`/activities/${id}`, input).then((r) => r.data),
  remove: (id: number) => http.delete<void>(`/activities/${id}`).then(() => undefined),
}

/** Every account gets the drawn types; any that are missing are created on the first load. */
export async function loadTypesWithDefaults(): Promise<ActivityType[]> {
  const existing = await activitiesApi.types()
  const have = new Set(existing.map((type) => type.name.trim().toLowerCase()))
  const missing = DEFAULT_TYPE_NAMES.filter((name) => !have.has(name.toLowerCase()))
  if (missing.length === 0) return existing
  for (const name of missing) {
    try {
      await activitiesApi.createType(name)
    } catch (e) {
      const error = toApiError(e)
      if (!(error instanceof ApiError && error.status === 409)) throw error
    }
  }
  return activitiesApi.types()
}
