export type GoalUnit = 'sessions' | 'minutes' | 'km' | 'days'
export type GoalPeriod = 'daily' | 'weekly' | 'monthly' | 'custom'

export type Goal = {
  id: number
  name: string
  activity_type_id: number | null
  habit_id: number | null
  // a decimal, so the API sends it as a string
  target_value: string
  target_unit: GoalUnit
  period: GoalPeriod
  start_date: string
  end_date: string | null
  is_active: boolean
  created_at: string
}

export type GoalProgress = {
  goal_id: number
  period_start: string
  period_end: string
  // decimals, so the API sends them as strings
  current_value: string
  target_value: string
  target_unit: GoalUnit
  progress_percent: string
  is_completed: boolean
}

export type GoalInput = {
  name: string
  activity_type_id?: number | null
  habit_id?: number | null
  target_value: number
  target_unit: GoalUnit
  period: GoalPeriod
  start_date: string
  end_date?: string | null
  is_active?: boolean
}
