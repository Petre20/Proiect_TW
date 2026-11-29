import { http, ApiError, toApiError } from '@/lib/http'
import { ACTIVITY_STICKER_KEYS, STICKER_ART } from '@/components/stickers/sticker-data'
import type { Activity, ActivityFilters, ActivityInput, ActivityPage, ActivityType } from './types'

export const DEFAULT_TYPE_NAMES = ACTIVITY_STICKER_KEYS.map((key) => STICKER_ART[key].name)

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

/** A new user has no types yet, so the first load creates the six drawn ones. */
export async function loadTypesWithDefaults(): Promise<ActivityType[]> {
  const existing = await activitiesApi.types()
  if (existing.length > 0) return existing
  for (const name of DEFAULT_TYPE_NAMES) {
    try {
      await activitiesApi.createType(name)
    } catch (e) {
      const error = toApiError(e)
      if (!(error instanceof ApiError && error.status === 409)) throw error
    }
  }
  return activitiesApi.types()
}
