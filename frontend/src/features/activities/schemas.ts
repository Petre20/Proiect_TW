import { z } from 'zod'
import { toIso } from '@/lib/dates'
import { fieldsFor } from './lib/type-fields'
import type { ActivityInput, Intensity } from './types'

export const DURATION_MAX = 600
export const NOTES_MAX = 2000
const DISTANCE_MAX = 9999.99

export const activityFormSchema = z.object({
  typeId: z.number({ message: 'Pick a type.' }),
  date: z
    .string()
    .min(1, 'Pick a day.')
    .refine((value) => value <= toIso(new Date()), 'The day cannot be in the future.'),
  time: z.string(),
  duration: z
    .string()
    .trim()
    .refine((value) => /^\d+$/.test(value) && +value >= 1 && +value <= DURATION_MAX, `Enter a duration between 1 and ${DURATION_MAX} minutes.`),
  distance: z
    .string()
    .trim()
    .refine(
      (value) => value === '' || (/^\d+([.,]\d{1,2})?$/.test(value) && +value.replace(',', '.') > 0 && +value.replace(',', '.') <= DISTANCE_MAX),
      'Enter a distance above 0, with at most two decimals.',
    ),
  intensity: z.enum(['light', 'moderate', 'hard']).nullable(),
  notes: z.string().max(NOTES_MAX, `Notes can be up to ${NOTES_MAX} characters.`),
})

export type ActivityFormValues = z.input<typeof activityFormSchema>
export type ActivityFormOutput = z.output<typeof activityFormSchema>

/** What goes to the API: fields the chosen type does not use are sent empty, so switching type cannot leave stale values behind. */
export function toInput(values: ActivityFormOutput, typeName: string): ActivityInput {
  const fields = fieldsFor(typeName)
  const distance = values.distance.replace(',', '.')
  return {
    activity_type_id: values.typeId,
    activity_date: values.date,
    start_time: values.time || null,
    duration_minutes: Number(values.duration),
    distance_km: fields.distance && distance ? Number(distance) : null,
    intensity: fields.intensity ? (values.intensity as Intensity | null) : null,
    notes: values.notes.trim() || null,
  }
}
