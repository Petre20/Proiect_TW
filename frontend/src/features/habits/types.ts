export type HabitFrequency = 'daily' | 'selected_days'

/** Mirrors HabitOutput in backend/app/schemas/habits.py. */
export type Habit = {
  id: number
  name: string
  frequency: HabitFrequency
  /** Plain date, YYYY-MM-DD. */
  start_date: string
  is_active: boolean
  /** 1 is Monday and 7 is Sunday. Empty for a daily habit. */
  weekdays: number[]
  created_at: string
}

/** Mirrors HabitCompletionOutput. */
export type HabitCompletion = {
  id: number
  habit_id: number
  /** Plain date, YYYY-MM-DD. */
  completion_date: string
  created_at: string
}

/** Mirrors HabitCreate. A daily habit sends no weekdays; selected_days needs at least one. */
export type HabitInput = {
  name: string
  frequency: HabitFrequency
  start_date: string
  weekdays: number[]
  is_active?: boolean
}

/** Mirrors HabitUpdate. The backend validates the schedule after merging with the stored habit. */
export type HabitPatch = Partial<HabitInput>

/** Mirrors HabitCompletionQuery. */
export type CompletionRange = { startDate?: string; endDate?: string }
