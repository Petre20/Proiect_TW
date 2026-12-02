import type { components } from '@/api/schema'

type Schemas = components['schemas']

export type ActivityType = Schemas['ActivityTypeOutput']
export type Activity = Schemas['ActivityOutput']
export type ActivityPage = Schemas['ActivityListOutput']
export type ActivityInput = Schemas['ActivityCreate']

export type Intensity = NonNullable<Activity['intensity']>

export type ActivityFilters = {
  page?: number
  pageSize?: number
  typeId?: number
  startDate?: string
  endDate?: string
}

/** A session set for a later day. The backend cannot store these yet, so the page has none to show. */
export type PlannedSession = {
  id: number
  activity_type_id: number
  activity_date: string
  start_time: string | null
  duration_minutes: number | null
}
