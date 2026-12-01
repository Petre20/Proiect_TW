import { zodResolver } from '@hookform/resolvers/zod'
import { useForm } from 'react-hook-form'
import { toIso } from '@/lib/dates'
import { activityFormSchema, type ActivityFormValues } from './schemas'
import type { Activity } from './types'

/** A form for a new session, or for editing `activity`. */
export function useActivityForm({ activity, typeId, today }: { activity?: Activity; typeId?: number; today: Date }) {
  return useForm<ActivityFormValues>({
    resolver: zodResolver(activityFormSchema),
    defaultValues: activity
      ? {
          typeId: activity.activity_type_id,
          date: activity.activity_date,
          time: activity.start_time?.slice(0, 5) ?? '',
          duration: String(activity.duration_minutes ?? ''),
          distance: activity.distance_km ? String(Number(activity.distance_km)) : '',
          intensity: activity.intensity,
          notes: activity.notes ?? '',
        }
      : { typeId, date: toIso(today), time: '', duration: '30', distance: '', intensity: 'moderate', notes: '' },
  })
}
