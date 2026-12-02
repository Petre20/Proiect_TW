import type { components } from '@/api/schema'

type Schemas = components['schemas']

export type Dashboard = Schemas['DashboardOutput']
export type DashboardHabit = Schemas['TodayHabit']
export type DashboardGoal = Schemas['DashboardGoal']
export type RecentActivity = Schemas['RecentActivity']
export type DailyMetrics = Schemas['DailyMetrics']
export type Statistics = Schemas['StatisticsOutput']
