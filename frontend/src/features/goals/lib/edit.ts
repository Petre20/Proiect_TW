import { parseDate } from '@/lib/dates'
import type { Goal } from '../types'
import { daysBetween } from './cards'
import { formatNumber, initialDraft, type Draft } from './draft'

export function draftFrom(goal: Goal, today: Date): Draft {
  const start = parseDate(goal.start_date)
  const source = goal.habit_id ? `habit:${goal.habit_id}` : goal.activity_type_id ? `type:${goal.activity_type_id}` : 'any'
  return {
    sourceKey: source,
    unit: goal.target_unit,
    period: goal.period,
    startInDays: daysBetween(today, start),
    endInDays: goal.end_date ? daysBetween(start, parseDate(goal.end_date)) : initialDraft.endInDays,
    target: formatNumber(Number(goal.target_value)),
    name: goal.name,
  }
}
