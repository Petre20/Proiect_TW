import { stickerKeyFor } from '@/components/stickers/lookup'
import type { ActivityType } from '@/features/activities/types'
import { isUnsaved } from '@/features/habits/lib/habits'
import type { Habit } from '@/features/habits/types'
import type { SourceOption } from './draft'

/** What a goal can count. An archived habit stays in the list only when `keep` names it. */
export function sourceOptions(
  types: ActivityType[],
  habits: Habit[],
  stickerOf: (habit: Habit) => SourceOption['stickerKey'],
  keep?: number | null,
): SourceOption[] {
  return [
    { key: 'any', kind: 'any', id: null, label: 'Any activity', stickerKey: null },
    ...types.map((type) => ({
      key: `type:${type.id}`,
      kind: 'type' as const,
      id: type.id,
      label: type.name,
      stickerKey: stickerKeyFor(type.name),
    })),
    ...habits
      .filter((habit) => (habit.is_active || habit.id === keep) && !isUnsaved(habit))
      .map((habit) => ({
        key: `habit:${habit.id}`,
        kind: 'habit' as const,
        id: habit.id,
        label: habit.name,
        stickerKey: stickerOf(habit),
        weekdays: habit.weekdays,
      })),
  ]
}
