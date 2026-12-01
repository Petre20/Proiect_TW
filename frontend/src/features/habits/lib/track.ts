import { parseDate } from '@/lib/dates'
import type { Habit, HabitCompletion } from '../types'

/** A habit with every day it was ticked, which is all the screens need to work out the rest. */
export type HabitTrack = {
  habit: Habit
  done: ReadonlySet<string>
  /** The last day an archived habit still counted; null while it is active. Empty when it never counted. */
  until: string | null
}

export type DayState = 'done' | 'missed' | 'today' | 'off' | 'future'

export function makeTrack(habit: Habit, completions: readonly HabitCompletion[]): HabitTrack {
  const done = new Set(completions.map((completion) => completion.completion_date))
  const until = habit.is_active ? null : ([...done].sort().at(-1) ?? '')
  return { habit, done, until }
}

/** 1 is Monday and 7 is Sunday, as the API counts them. */
export function isoWeekday(date: Date): number {
  return ((date.getDay() + 6) % 7) + 1
}

export function isScheduled({ habit, until }: HabitTrack, iso: string): boolean {
  if (iso < habit.start_date) return false
  if (until !== null && iso > until) return false
  return habit.frequency === 'daily' || habit.weekdays.includes(isoWeekday(parseDate(iso)))
}

/** A tick always shows, even on a day the schedule no longer covers; the history keeps it. */
export function dayState(track: HabitTrack, iso: string, todayIso: string): DayState {
  if (track.done.has(iso)) return 'done'
  if (iso > todayIso) return 'future'
  if (!isScheduled(track, iso)) return 'off'
  return iso === todayIso ? 'today' : 'missed'
}
