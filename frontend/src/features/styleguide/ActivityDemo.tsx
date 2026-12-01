import { useState } from 'react'
import { HistoryTable } from '@/features/activities/components/HistoryTable'
import { TypeFilter } from '@/features/activities/components/TypeFilter'
import { WeekLane } from '@/features/activities/components/WeekLane'
import { groupByWeek } from '@/features/activities/lib/history'
import { buildWeek } from '@/features/activities/lib/week'
import type { Activity, ActivityType, PlannedSession } from '@/features/activities/types'

const TYPES: ActivityType[] = ['Running', 'Cycling', 'Swimming', 'Yoga', 'Gym', 'Walking'].map(
  (name, i) => ({ id: i + 1, name, created_at: '' }),
)

function session(
  id: number,
  typeId: number,
  date: string,
  minutes: number,
  km: string | null,
): Activity {
  return {
    id,
    activity_type_id: typeId,
    activity_date: date,
    start_time: null,
    duration_minutes: minutes,
    distance_km: km,
    intensity: 'moderate',
    notes: null,
    created_at: '',
  }
}

const WEEK = [
  session(1, 5, '2026-11-23', 45, null),
  session(2, 4, '2026-11-24', 30, null),
  session(3, 2, '2026-11-25', 55, '12.20'),
  session(4, 3, '2026-11-27', 42, null),
  session(5, 1, '2026-11-28', 42, '6.20'),
]
const HISTORY: Activity[] = [
  ...[...WEEK].reverse(),
  { ...session(6, 6, '2026-11-18', 60, '4.80'), intensity: 'light', notes: 'Long walk by the river with the dog, then coffee at the corner place.', start_time: '09:15:00' },
  { ...session(7, 5, '2026-11-17', 50, null), intensity: 'hard', notes: null, start_time: '18:00:00' },
  { ...session(8, 4, '2026-11-11', 25, null), intensity: null, notes: 'Stretching', start_time: null },
]
const PLANNED: PlannedSession[] = [
  {
    id: 1,
    activity_type_id: 4,
    activity_date: '2026-11-29',
    start_time: '18:30:00',
    duration_minutes: 30,
  },
]
const TODAY = new Date(2026, 10, 29)

export function ActivityDemo() {
  const [opened, setOpened] = useState<string>()
  const [typeId, setTypeId] = useState<number>()
  const rows = HISTORY.filter((a) => typeId === undefined || a.activity_type_id === typeId)
  return (
    <div className="grid gap-4">
      <WeekLane
        days={buildWeek(WEEK, TODAY)}
        types={TYPES}
        planned={PLANNED}
        goal={6}
        onOpen={(a) => setOpened(a.activity_date)}
        className="xl:[--ppm:2.35px]"
      />
      <WeekLane days={buildWeek([], TODAY)} types={TYPES} goal={3} />
      <div className="rounded-xl border bg-card p-4 sm:p-5">
        <TypeFilter types={TYPES} value={typeId} onChange={setTypeId} />
        <HistoryTable
          groups={groupByWeek(rows, TODAY)}
          types={TYPES}
          onOpen={(a) => setOpened(a.activity_date)}
        />
      </div>
      {opened && <p className="text-sm text-muted-foreground">Opened the session of {opened}.</p>}
    </div>
  )
}
