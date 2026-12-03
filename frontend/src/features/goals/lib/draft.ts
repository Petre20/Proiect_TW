import type { StickerKey } from '@/components/stickers/sticker-data'
import { fieldsFor } from '@/features/activities/lib/type-fields'
import { addDays, formatDay, toIso } from '@/lib/dates'
import { formatMinutes } from '@/lib/format'
import type { GoalInput, GoalPeriod, GoalUnit } from '../types'

export const NAME_MAX = 50
export const TARGET_MAX = 99999
const LABEL_MAX = 18

function clip(text: string, max: number): string {
  return text.length > max ? `${text.slice(0, max).trimEnd()}…` : text
}

export const UNITS: Record<GoalUnit, { short: string; step: number }> = {
  sessions: { short: 'sessions', step: 1 },
  minutes: { short: 'min', step: 15 },
  km: { short: 'km', step: 1 },
  days: { short: 'days', step: 1 },
}

const DEFAULT_TARGET: Record<GoalUnit, Record<GoalPeriod, number>> = {
  minutes: { daily: 30, weekly: 150, monthly: 600, custom: 600 },
  sessions: { daily: 1, weekly: 3, monthly: 12, custom: 12 },
  km: { daily: 5, weekly: 20, monthly: 60, custom: 60 },
  days: { daily: 1, weekly: 5, monthly: 20, custom: 14 },
}

const QUICK_TARGETS: Record<GoalUnit, Record<GoalPeriod, number[]>> = {
  minutes: { daily: [15, 30, 45, 60], weekly: [60, 150, 300, 420], monthly: [300, 600, 900, 1200], custom: [300, 600, 900, 1200] },
  sessions: { daily: [1, 2, 3], weekly: [2, 3, 5, 7], monthly: [8, 12, 16, 20], custom: [5, 10, 15, 20] },
  km: { daily: [2, 5, 10, 15], weekly: [10, 20, 30, 50], monthly: [30, 60, 100, 150], custom: [30, 60, 100, 150] },
  days: { daily: [1], weekly: [3, 5, 7], monthly: [10, 15, 20, 25], custom: [3, 7, 14, 30] },
}

export function formatAmount(unit: GoalUnit, value: number): string {
  if (unit === 'minutes') return formatMinutes(value)
  const n = String(Math.round(value * 100) / 100)
  if (unit === 'km') return `${n} km`
  const noun = unit === 'sessions' ? 'session' : 'day'
  return `${n} ${noun}${value === 1 ? '' : 's'}`
}

export const PERIOD_LABEL: Record<GoalPeriod, string> = {
  daily: 'Every day',
  weekly: 'Every week',
  monthly: 'Every month',
  custom: 'One period',
}

const PER: Record<Exclude<GoalPeriod, 'custom'>, string> = {
  daily: 'a day',
  weekly: 'a week',
  monthly: 'a month',
}

export function unitsFor(source: SourceOption): GoalUnit[] {
  if (source.kind === 'habit') return ['days']
  if (source.kind === 'type' && !fieldsFor(source.label).distance) return ['sessions', 'minutes']
  return ['sessions', 'minutes', 'km']
}

/** Picking another source keeps the unit when it still fits, otherwise falls back to one that does. */
export function sourcePatch(draft: Draft, source: SourceOption): Partial<Draft> {
  const units = unitsFor(source)
  if (units.includes(draft.unit)) return { sourceKey: source.key }
  return { sourceKey: source.key, unit: units.includes('minutes') ? 'minutes' : units[0], target: null }
}

export type SourceKind = 'any' | 'type' | 'habit'

export type SourceOption = {
  key: string
  kind: SourceKind
  id: number | null
  label: string
  stickerKey: StickerKey | null
  // the days a habit shows up, 1 for Monday; it can only be ticked on those
  weekdays?: number[]
}

// null means the person has not typed their own yet, so the default or suggestion shows
export type Draft = {
  sourceKey: string
  unit: GoalUnit
  period: GoalPeriod
  startInDays: number
  endInDays: number
  target: string | null
  name: string | null
}

export const initialDraft: Draft = {
  sourceKey: 'any',
  unit: 'minutes',
  period: 'weekly',
  startInDays: 0,
  endInDays: 30,
  target: null,
  name: null,
}

const mondayFirst = (date: Date) => (date.getDay() + 6) % 7
const dayMonth = (date: Date) => new Intl.DateTimeFormat('en-GB', { day: 'numeric', month: 'short' }).format(date)
const longDay = (date: Date) => formatDay(toIso(date))

export function formatNumber(value: number): string {
  return String(Math.round(value * 100) / 100)
}

const EVERY_DAY = [1, 2, 3, 4, 5, 6, 7]

function scheduledIn(weekdays: number[], [start, end]: [Date, Date]): number {
  let count = 0
  for (let day = start; day <= end; day = addDays(day, 1)) {
    if (weekdays.includes(mondayFirst(day) + 1)) count++
  }
  return count
}

// a habit can only be ticked on its own days, so that is as far as a days goal can go
export function maxTarget(draft: Draft, source: SourceOption, today: Date): number {
  if (draft.unit !== 'days') return TARGET_MAX
  const weekdays = source.weekdays?.length ? source.weekdays : EVERY_DAY
  const n = weekdays.length
  if (draft.period === 'daily') return 1
  if (draft.period === 'weekly') return n
  if (draft.period === 'monthly') return Math.min(31, 4 * n + Math.min(n, 3))
  return scheduledIn(weekdays, firstPeriod(draft, today))
}

export function targetText(draft: Draft, source: SourceOption, today: Date): string {
  if (draft.target !== null) return draft.target
  return String(Math.min(DEFAULT_TARGET[draft.unit][draft.period], maxTarget(draft, source, today)))
}

export function quickTargets(draft: Draft, source: SourceOption, today: Date): number[] {
  const max = maxTarget(draft, source, today)
  const fits = QUICK_TARGETS[draft.unit][draft.period].filter((value) => value <= max)
  if (draft.unit === 'days' && !fits.includes(max)) fits.push(max)
  return fits.slice(-4)
}

function parseTarget(text: string): number | null {
  const clean = text.trim().replace(',', '.')
  if (!/^\d+(\.\d+)?$/.test(clean)) return null
  const value = Number(clean)
  return value > 0 ? value : null
}

export function startDate(draft: Draft, today: Date): Date {
  return addDays(today, draft.startInDays)
}

export function endDate(draft: Draft, today: Date): Date {
  return addDays(startDate(draft, today), draft.endInDays)
}

// the first period, which may be shorter than the ones after it
export function firstPeriod(draft: Draft, today: Date): [Date, Date] {
  const start = startDate(draft, today)
  if (draft.period === 'daily') return [start, start]
  if (draft.period === 'weekly') return [start, addDays(start, 6 - mondayFirst(start))]
  if (draft.period === 'monthly') return [start, new Date(start.getFullYear(), start.getMonth() + 1, 0)]
  return [start, endDate(draft, today)]
}

export function targetError(draft: Draft, source: SourceOption, today: Date): string | null {
  const value = parseTarget(targetText(draft, source, today))
  if (value === null) return 'Enter a target above 0.'
  if (value > TARGET_MAX) return 'Use a target below 100,000.'
  if (draft.unit === 'km') {
    return Math.round(value * 100) / 100 === value ? null : 'Use at most two decimals.'
  }
  if (!Number.isInteger(value)) return 'Use a whole number.'
  if (draft.unit !== 'days') return null
  const most = maxTarget(draft, source, today)
  if (value <= most) return null
  if (draft.period === 'daily') return 'A day only has one tick, so 1 is the most.'
  const within = { weekly: 'in a week', monthly: 'in a month', custom: 'in this range' }[draft.period]
  return `${most} is the most this habit can reach ${within}.`
}

export function suggestName(draft: Draft, source: SourceOption, today: Date): string {
  const value = parseTarget(targetText(draft, source, today)) ?? DEFAULT_TARGET[draft.unit][draft.period]
  const n = formatNumber(value)
  const when = draft.period === 'custom' ? `by ${dayMonth(endDate(draft, today))}` : PER[draft.period]
  const one = value === 1
  const label = clip(source.label, LABEL_MAX)
  if (source.kind === 'habit') return `${label} ${n} ${one ? 'day' : 'days'} ${when}`
  if (source.kind === 'type') {
    if (draft.unit === 'minutes') return `${label} ${formatMinutes(value)} ${when}`
    const unit = draft.unit === 'sessions' ? (one ? 'time' : 'times') : UNITS[draft.unit].short
    return `${label} ${n} ${unit} ${when}`
  }
  if (draft.unit === 'sessions') return `${n} ${one ? 'workout' : 'workouts'} ${when}`
  if (draft.unit === 'minutes') return `Active ${formatMinutes(value)} ${when}`
  return `Cover ${n} km ${when}`
}

export function nameText(draft: Draft, source: SourceOption, today: Date): string {
  return draft.name ?? suggestName(draft, source, today)
}

export function nameError(name: string): string | null {
  if (!name.trim()) return 'Give your goal a name.'
  if (name.trim().length > NAME_MAX) return `Use ${NAME_MAX} characters or fewer.`
  return null
}

export function countsText(draft: Draft, source: SourceOption): string {
  if (source.kind === 'habit') return `Counts the days you tick “${clip(source.label, 40)}”.`
  const of = source.kind === 'any' ? 'every activity you log' : `your ${source.label.toLowerCase()} sessions`
  if (draft.unit === 'minutes') return `Adds up the minutes of ${of}.`
  if (draft.unit === 'km') return `Adds up the distance of ${of}.`
  return `Counts ${of}.`
}

export function startText(draft: Draft, today: Date): string {
  if (draft.startInDays === 0) return 'Starts today'
  if (draft.startInDays === 1) return 'Starts tomorrow'
  return `Starts ${longDay(startDate(draft, today))}`
}

export function periodText(draft: Draft, today: Date): string {
  return draft.period === 'custom' ? `Until ${dayMonth(endDate(draft, today))}` : PERIOD_LABEL[draft.period]
}

export function periodNote(draft: Draft, today: Date): string {
  const [start, end] = firstPeriod(draft, today)
  if (draft.period === 'custom') return `Counts everything from ${longDay(start)} to ${longDay(end)}, as one period.`
  if (draft.period === 'daily') return `Counts ${longDay(start)} only, then starts over every midnight.`
  const first = draft.period === 'weekly' ? 'First week' : 'First month'
  const range = start.getTime() === end.getTime() ? `${longDay(start)} only` : `${longDay(start)} to ${longDay(end)}`
  const full = draft.period === 'weekly' ? mondayFirst(start) === 0 : start.getDate() === 1
  const short = full ? '' : ' It is a short one, but the target stays the same.'
  const resets = draft.period === 'weekly' ? 'Monday' : '1st'
  return `${first}: ${range}.${short} Then it resets every ${resets}.`
}

export function reviewStart(draft: Draft, today: Date): string {
  const start = longDay(startDate(draft, today))
  return draft.period === 'custom' ? `${start} to ${longDay(endDate(draft, today))}` : start
}

export function toInput(draft: Draft, source: SourceOption, today: Date): GoalInput {
  return {
    name: nameText(draft, source, today).trim(),
    activity_type_id: source.kind === 'type' ? source.id : null,
    habit_id: source.kind === 'habit' ? source.id : null,
    target_value: Number(targetText(draft, source, today).replace(',', '.')),
    target_unit: draft.unit,
    period: draft.period,
    start_date: toIso(startDate(draft, today)),
    end_date: draft.period === 'custom' ? toIso(endDate(draft, today)) : null,
  }
}
