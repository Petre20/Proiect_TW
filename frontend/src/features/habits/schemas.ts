import { z } from 'zod'
import { STICKER_ART, type StickerKey } from '@/components/stickers/sticker-data'
import { addDays, toIso } from '@/lib/dates'
import type { HabitInput, HabitPatch } from './types'

export const NAME_MAX = 150

const stickerKeys = Object.keys(STICKER_ART) as [StickerKey, ...StickerKey[]]

export const habitFormSchema = z
  .object({
    name: z
      .string()
      .trim()
      .min(1, 'Give your habit a name.')
      .max(NAME_MAX, `Use ${NAME_MAX} characters or fewer.`),
    frequency: z.enum(['daily', 'selected_days']),
    /** Kept while "Every day" is on, so switching back to specific days finds the same choice. */
    weekdays: z.array(z.number().int().min(1).max(7)),
    startInDays: z.number().int().min(0),
    sticker: z.enum(stickerKeys).nullable(),
  })
  .refine((values) => values.frequency === 'daily' || values.weekdays.length > 0, {
    message: 'Pick at least one day.',
    path: ['weekdays'],
  })

export type HabitFormValues = z.input<typeof habitFormSchema>
export type HabitFormOutput = z.output<typeof habitFormSchema>

const sortedDays = (values: HabitFormOutput) =>
  values.frequency === 'daily' ? [] : [...values.weekdays].sort((a, b) => a - b)

/** What the API wants for a new habit. A daily habit sends no weekdays. */
export function toInput(values: HabitFormOutput, today: Date): HabitInput {
  return {
    name: values.name,
    frequency: values.frequency,
    weekdays: sortedDays(values),
    start_date: toIso(addDays(today, values.startInDays)),
  }
}

/** What the API wants to change on an existing habit. The start date stays as it was. */
export function toPatch(values: HabitFormOutput): HabitPatch {
  return { name: values.name, frequency: values.frequency, weekdays: sortedDays(values) }
}
