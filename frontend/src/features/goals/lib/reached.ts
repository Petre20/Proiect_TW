import { addDays, formatDay, parseDate, toIso } from '@/lib/dates'
import type { Goal, GoalProgress } from '../types'
import { formatNumber, UNITS, type SourceOption } from './draft'

export type ReachedGoal = {
  id: number
  name: string
  source: SourceOption
  /** Where the ring starts, in percent. */
  from: number
  value: string
  target: string
  unit: string
  next: string
}

export type ReachedState = {
  goals: ReachedGoal[]
  /** What was just logged, like "5.1 km". */
  what: string
}

export function isReachedState(value: unknown): value is ReachedState {
  const state = value as Partial<ReachedState> | null
  return Array.isArray(state?.goals) && state.goals.length > 0 && typeof state.what === 'string'
}

function nextText(goal: Goal, progress: GoalProgress): string {
  const next = addDays(parseDate(progress.period_end), 1)
  if (goal.period === 'custom' || (goal.end_date && toIso(next) > goal.end_date)) return 'Done for good'
  if (goal.period === 'daily') return 'Starts over tomorrow'
  if (goal.period === 'weekly') return 'Starts over Monday'
  return `Starts over ${formatDay(toIso(next))}`
}

export function makeReached(goal: Goal, source: SourceOption, before: GoalProgress, after: GoalProgress): ReachedGoal {
  return {
    id: goal.id,
    name: goal.name,
    source,
    from: Math.min(Math.floor(Number(before.progress_percent)), 99),
    value: formatNumber(Number(after.current_value)),
    target: formatNumber(Number(after.target_value)),
    unit: UNITS[goal.target_unit].short,
    next: nextText(goal, after),
  }
}
