import { useQueryClient } from '@tanstack/react-query'
import type { ActivityType } from '@/features/activities/types'
import { sourceOf } from './lib/cards'
import { makeReached, type ReachedGoal } from './lib/reached'
import { goalProgressQuery, goalsQuery } from './queries'
import type { Goal, GoalProgress } from './types'

export type Watched = { goal: Goal; before: GoalProgress }[]

/**
 * The server does not say which goals a log finished, so this looks before and after:
 * `watch` notes the open goals the log can count towards, `reached` asks again and returns the ones that crossed their target.
 * A failure here must never get in the way of saving, so both settle quietly.
 */
export function useReachedGoals() {
  const queryClient = useQueryClient()

  async function watch(activityTypeId: number): Promise<Watched> {
    try {
      const goals = await queryClient.query(goalsQuery)
      const counting = goals.filter(
        (goal) =>
          goal.id > 0 && goal.is_active && goal.habit_id === null && (goal.activity_type_id === null || goal.activity_type_id === activityTypeId),
      )
      const progress = await Promise.all(counting.map((goal) => queryClient.query(goalProgressQuery(goal.id))))
      return counting.flatMap((goal, i) => (progress[i].is_completed ? [] : [{ goal, before: progress[i] }]))
    } catch {
      return []
    }
  }

  async function reached(watched: Watched, types: readonly ActivityType[]): Promise<ReachedGoal[]> {
    const after = await Promise.all(
      watched.map(({ goal }) => queryClient.query(goalProgressQuery(goal.id)).catch(() => null)),
    )
    const sources = { types, habits: [], stickerOf: () => null }
    return watched.flatMap(({ goal, before }, i) => {
      const now = after[i]
      return now?.is_completed ? [makeReached(goal, sourceOf(goal, sources), before, now)] : []
    })
  }

  return { watch, reached }
}
