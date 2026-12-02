import type { components } from '@/api/schema'

type Schemas = components['schemas']

export type Goal = Schemas['GoalOutput']
export type GoalInput = Schemas['GoalCreate']
export type GoalPatch = Schemas['GoalUpdate']
export type GoalProgress = Schemas['GoalProgress']

export type GoalUnit = Goal['target_unit']
export type GoalPeriod = Goal['period']
