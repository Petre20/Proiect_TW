import { stickerKeyFor } from '@/components/stickers/lookup'
import type { ActivityType } from '@/features/activities/types'
import type { Habit } from '@/features/habits/types'
import { withParams } from '@/hooks/use-query-params'
import { formatDay, formatRange, parseDate, toIso } from '@/lib/dates'
import type { Goal, GoalProgress } from '../types'
import { formatNumber, UNITS, type SourceOption } from './draft'

export type CardState = 'going' | 'risk' | 'soon' | 'done' | 'ended'

export type GoalCard = {
  goal: Goal
  source: SourceOption
  unsaved: boolean
  current: number
  target: number
  percent: number
  state: CardState
  chip: string
  when: string
}

export type Sources = {
  types: readonly ActivityType[]
  habits: readonly Habit[]
  stickerOf: (habit: Habit) => SourceOption['stickerKey']
}

const ANY: SourceOption = { key: 'any', kind: 'any', id: null, label: 'Any activity', stickerKey: null }

export function sourceOf(goal: Goal, { types, habits, stickerOf }: Sources): SourceOption {
  const type = types.find((item) => item.id === goal.activity_type_id)
  if (type) return { key: `type:${type.id}`, kind: 'type', id: type.id, label: type.name, stickerKey: stickerKeyFor(type.name) }
  const habit = habits.find((item) => item.id === goal.habit_id)
  if (habit) return { key: `habit:${habit.id}`, kind: 'habit', id: habit.id, label: habit.name, stickerKey: stickerOf(habit) }
  return ANY
}

const PERIOD_WORD = { daily: 'Today', weekly: 'This week', monthly: 'This month', custom: 'This period' }

export const daysBetween = (from: Date, to: Date) => Math.round((to.getTime() - from.getTime()) / 864e5)

// until the server answers, a new goal shows as untouched
function fallbackProgress(goal: Goal): GoalProgress {
  return {
    goal_id: goal.id,
    period_start: goal.start_date,
    period_end: goal.end_date ?? goal.start_date,
    current_value: '0',
    target_value: goal.target_value,
    target_unit: goal.target_unit,
    progress_percent: '0',
    is_completed: false,
  }
}

function leftText(daysLeft: number): string {
  return daysLeft <= 1 ? 'ends tonight' : `${daysLeft} days left`
}

export function makeCard(goal: Goal, progress: GoalProgress | undefined, source: SourceOption, today: Date): GoalCard {
  const unsaved = goal.id < 0
  const shown = progress ?? fallbackProgress(goal)
  const current = Number(shown.current_value)
  const target = Number(shown.target_value)
  const start = parseDate(shown.period_start)
  const end = parseDate(shown.period_end)
  const todayIso = toIso(today)
  const daysLeft = daysBetween(today, end) + 1
  const unit = UNITS[goal.target_unit].short
  const toGo = `${formatNumber(Math.max(target - current, 0))} ${unit} to go`

  const base = { goal, source, unsaved, current, target }
  const percent = shown.is_completed ? 100 : Math.min(Math.floor(Number(shown.progress_percent)), 99)

  if (goal.start_date > todayIso) {
    const length = daysBetween(start, end) + 1
    const range = length === 1 ? formatDay(shown.period_start) : formatRange(start, end)
    return { ...base, percent: 0, state: 'soon', chip: `Starts ${formatDay(goal.start_date)}`, when: `${range} · ${length} ${length === 1 ? 'day' : 'days'}` }
  }
  if (shown.is_completed) {
    const when = goal.period === 'custom' ? `Until ${formatDay(shown.period_end)}` : `${PERIOD_WORD[goal.period]} · cleared`
    return { ...base, percent, state: 'done', chip: 'Reached', when }
  }
  if (goal.end_date && goal.end_date < todayIso) {
    return { ...base, percent, state: 'ended', chip: 'Ended', when: `Ended ${formatDay(goal.end_date)} · ${toGo}` }
  }

  const word = goal.period === 'custom' ? `Until ${formatDay(shown.period_end)}` : PERIOD_WORD[goal.period]
  const when = `${word} · ${leftText(daysLeft)}`
  const risky = goal.period !== 'daily' && daysLeft <= 2
  const chip = daysLeft === 1 && goal.period !== 'daily' ? `Last day · ${toGo}` : toGo
  return { ...base, percent, state: risky ? 'risk' : 'going', chip, when }
}

const URGENCY: Record<CardState, number> = { risk: 0, going: 1, soon: 2, ended: 3, done: 4 }

/** Goals that need a push come first; the sort keeps the server's order inside a group. */
export function byUrgency(cards: readonly GoalCard[]): GoalCard[] {
  return [...cards].sort((a, b) => URGENCY[a.state] - URGENCY[b.state])
}

/** The unfinished goal that is furthest along. */
export function pickFocus(cards: readonly GoalCard[]): GoalCard | undefined {
  const candidates = cards.filter((card) => card.goal.is_active && !card.unsaved && (card.state === 'going' || card.state === 'risk') && card.percent > 0)
  return candidates.reduce<GoalCard | undefined>((best, card) => (!best || card.percent > best.percent ? card : best), undefined)
}

export function summary(cards: readonly GoalCard[]): string {
  const active = cards.filter((card) => card.goal.is_active)
  const count = (states: CardState[]) => active.filter((card) => states.includes(card.state)).length
  return [
    [count(['done']), 'reached'],
    [count(['going', 'risk']), 'in progress'],
    [count(['soon']), 'starting soon'],
    [count(['ended']), 'ended'],
  ]
    .filter(([n]) => n)
    .map(([n, label]) => `${n} ${label}`)
    .join(' · ')
}

export type Cta = { label: string; to: string; log: boolean }

export function ctaFor(card: GoalCard): Cta {
  const { source } = card
  if (source.kind === 'habit') return { label: 'Open habit', to: '/habits', log: false }
  const label = card.state === 'done' ? 'Log more' : source.kind === 'type' ? `Log ${source.label.toLowerCase()}` : 'Log activity'
  return { label, to: withParams('/activities/log', { type: source.kind === 'type' ? source.id : null }), log: true }
}
