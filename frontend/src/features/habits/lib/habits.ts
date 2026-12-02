import type { Habit, HabitInput } from '../types'

/** A habit the server has not answered for yet carries a negative id. */
export const isUnsaved = (habit: Habit) => habit.id < 0

/** The list comes back ordered by name, ignoring case; the cache keeps that order too. */
export function sortHabits(habits: Habit[]): Habit[] {
  return [...habits].sort(
    (a, b) => a.name.toLowerCase().localeCompare(b.name.toLowerCase()) || a.id - b.id,
  )
}

/** What the server will answer with, for showing a new habit before it does. */
export function draftHabit(input: HabitInput, id: number): Habit {
  return {
    id,
    name: input.name,
    frequency: input.frequency,
    start_date: input.start_date,
    is_active: input.is_active ?? true,
    weekdays: input.frequency === 'daily' ? [] : [...(input.weekdays ?? [])].sort((a, b) => a - b),
    created_at: new Date().toISOString(),
  }
}
