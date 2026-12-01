import { zodResolver } from '@hookform/resolvers/zod'
import { useForm } from 'react-hook-form'
import type { StickerKey } from '@/components/stickers/sticker-data'
import { SUGGESTED_NAMES } from './lib/pictures'
import { WORKWEEK } from './lib/weekdays'
import { habitFormSchema, type HabitFormValues } from './schemas'
import type { Habit } from './types'

const FIRST_PICTURE: StickerKey = 'water'

/** A form for a new habit, or for editing `habit` with its current `sticker`. */
export function useHabitForm({ habit, sticker }: { habit?: Habit; sticker?: StickerKey | null }) {
  return useForm<HabitFormValues>({
    resolver: zodResolver(habitFormSchema),
    defaultValues: habit
      ? {
          name: habit.name,
          frequency: habit.frequency,
          weekdays: habit.weekdays.length ? habit.weekdays : WORKWEEK,
          startInDays: 0,
          sticker: sticker ?? null,
        }
      : {
          name: SUGGESTED_NAMES[FIRST_PICTURE],
          frequency: 'daily',
          weekdays: WORKWEEK,
          startInDays: 0,
          sticker: FIRST_PICTURE,
        },
  })
}
