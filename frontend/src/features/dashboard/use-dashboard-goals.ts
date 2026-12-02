import { useQuery } from '@tanstack/react-query'
import { typesQuery } from '@/features/activities/queries'
import { byUrgency, makeCard, sourceOf, type GoalCard } from '@/features/goals/lib/cards'
import { habitsQuery } from '@/features/habits/queries'
import { useHabitSticker } from '@/features/habits/use-habit-sticker'
import { parseDate } from '@/lib/dates'
import type { Dashboard } from './types'

/** The goals the server sent, worded like the Goals screen, the ones that need a push first. */
export function useDashboardGoals(data: Dashboard): GoalCard[] {
  const types = useQuery(typesQuery)
  const habits = useQuery(habitsQuery)
  const stickerOf = useHabitSticker()

  const sources = { types: types.data ?? [], habits: habits.data ?? [], stickerOf }
  const today = parseDate(data.date)
  return byUrgency(data.active_goals.map(({ goal, progress }) => makeCard(goal, progress, sourceOf(goal, sources), today)))
}
