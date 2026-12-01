import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import type { StickerKey } from '@/components/stickers/sticker-data'

type HabitStickersState = {
  byHabit: Record<number, StickerKey>
  choose: (habitId: number, key: StickerKey | null) => void
  forget: (habitId: number) => void
}

/** The API has no picture field for a habit yet, so the chosen sticker is kept on this device. */
export const useHabitStickers = create<HabitStickersState>()(
  persist(
    (set) => ({
      byHabit: {},
      choose: (habitId, key) =>
        set(({ byHabit }) => {
          const next = { ...byHabit }
          if (key) next[habitId] = key
          else delete next[habitId]
          return { byHabit: next }
        }),
      forget: (habitId) =>
        set(({ byHabit }) => {
          const next = { ...byHabit }
          delete next[habitId]
          return { byHabit: next }
        }),
    }),
    { name: 'welltrack.habit-stickers' },
  ),
)
