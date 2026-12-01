export type Intensity = 'light' | 'moderate' | 'hard'

export type ActivityType = { id: number; name: string; created_at: string }

export type Activity = {
  id: number
  activity_type_id: number
  activity_date: string
  start_time: string | null
  duration_minutes: number | null
  /** A decimal, so the API sends it as a string. */
  distance_km: string | null
  intensity: Intensity | null
  notes: string | null
  created_at: string
}

export type ActivityPage = { items: Activity[]; total: number; page: number; page_size: number }

export type ActivityInput = {
  activity_type_id: number
  activity_date: string
  start_time?: string | null
  duration_minutes?: number | null
  distance_km?: number | null
  intensity?: Intensity | null
  notes?: string | null
}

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
