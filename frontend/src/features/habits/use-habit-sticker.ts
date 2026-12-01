import type { StickerKey } from '@/components/stickers/sticker-data'
import { useHabitStickers } from '@/stores/habit-stickers'
import { resolveSticker } from './lib/pictures'
import type { Habit } from './types'

/** Gives the sticker for any habit, and re-renders when a choice is saved. */
export function useHabitSticker(): (habit: Habit) => StickerKey | null {
  const saved = useHabitStickers((state) => state.byHabit)
  return (habit) => resolveSticker(habit, saved)
}
