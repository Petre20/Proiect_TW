import type { components } from '@/api/schema'

type Schemas = components['schemas']

export type Habit = Schemas['HabitOutput']
export type HabitCompletion = Schemas['HabitCompletionOutput']
export type HabitInput = Schemas['HabitCreate']
export type HabitPatch = Partial<HabitInput>

export type HabitFrequency = Habit['frequency']

export type CompletionRange = { startDate?: string; endDate?: string }
