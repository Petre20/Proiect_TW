import type { Activity } from '../types'

let nextId = 1

/** A bare activity for tests. */
export function activity(date: string, minutes: number | null, km: string | null = null): Activity {
  return {
    id: nextId++,
    activity_type_id: 1,
    activity_date: date,
    start_time: null,
    duration_minutes: minutes,
    distance_km: km,
    intensity: null,
    notes: null,
    created_at: '2026-11-29T10:00:00Z',
  }
}

/** Sunday 29 Nov 2026 and the five sessions the mockups show for that week. */
export const SUNDAY = new Date(2026, 10, 29)
export const WEEK = [
  activity('2026-11-28', 42, '6.20'),
  activity('2026-11-27', 42),
  activity('2026-11-25', 55, '12.20'),
  activity('2026-11-24', 30),
  activity('2026-11-23', 45),
]
