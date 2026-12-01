import { stickerKeyFor } from '@/components/stickers/lookup'
import { STICKER_ART, type StickerKey } from '@/components/stickers/sticker-data'
import type { Habit } from '../types'

export const PICTURE_GROUPS: { label: string; keys: StickerKey[] }[] = [
  {
    label: 'Everyday',
    keys: [
      'reading',
      'water',
      'sleep',
      'meditation',
      'healthy-eating',
      'meal-prep',
      'journaling',
      'vitamins',
      'tidy-up',
      'study',
      'no-sugar',
      'outdoors',
      'screen-free',
    ],
  },
  { label: 'Movement', keys: ['running', 'cycling', 'swimming', 'yoga', 'gym', 'walking'] },
]

/** The name offered while the person has not typed their own. */
export const SUGGESTED_NAMES: Record<StickerKey, string> = {
  reading: 'Read 20 pages',
  water: 'Drink 8 glasses',
  sleep: 'Sleep by 23:30',
  meditation: 'Meditate for 5 minutes',
  'healthy-eating': 'Eat a piece of fruit',
  'meal-prep': 'Meal prep',
  journaling: 'Write in my journal',
  vitamins: 'Take my vitamins',
  'tidy-up': 'Tidy up for 10 minutes',
  study: 'Study session',
  'no-sugar': 'No sugar',
  outdoors: 'Go outside',
  'screen-free': 'Screen-free evening',
  running: 'Go for a run',
  cycling: 'Ride my bike',
  swimming: 'Swim some laps',
  yoga: '10-minute stretch',
  gym: 'Gym session',
  walking: 'Go for a walk',
}

export type HabitLook = { color: string; soft: string; deep: string }

const PLAIN: HabitLook = { color: 'var(--go)', soft: 'var(--muted)', deep: 'var(--foreground)' }

/** The colours of a habit's sticker, which tint its card; neutral when it has none. */
export function lookFor(key: StickerKey | null): HabitLook {
  if (!key) return PLAIN
  const { color, soft, deep } = STICKER_ART[key]
  return { color, soft, deep }
}

/** A saved choice wins; otherwise the habit's name may match a drawn sticker. */
export function resolveSticker(habit: Habit, saved: Record<number, StickerKey>): StickerKey | null {
  return saved[habit.id] ?? stickerKeyFor(habit.name)
}
