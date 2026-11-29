import { buildWeek, groupByWeek, startOfWeek, toIso, weekTotals } from './helpers'
import type { Activity } from './types'

let nextId = 1
function activity(date: string, minutes: number | null, km: string | null = null): Activity {
  return {
    id: nextId++,
    activity_type_id: 1,
    activity_date: date,
    start_time: null,
    duration_minutes: minutes,
    distance_km: km,
    intensity: null,
    notes: null,
    created_at: '2026-11-29T10:00:00Z',
  }
}

// The story the mockups tell: Sunday 29 Nov 2026, five sessions this week.
const SUNDAY = new Date(2026, 10, 29)
const WEEK = [
  activity('2026-11-28', 42, '6.20'),
  activity('2026-11-27', 42),
  activity('2026-11-25', 55, '12.20'),
  activity('2026-11-24', 30),
  activity('2026-11-23', 45),
]

describe('startOfWeek', () => {
  it('runs Monday to Sunday', () => {
    expect(toIso(startOfWeek(SUNDAY))).toBe('2026-11-23')
    expect(toIso(startOfWeek(new Date(2026, 10, 23)))).toBe('2026-11-23')
    expect(toIso(startOfWeek(new Date(2026, 11, 2)))).toBe('2026-11-30')
  })
})

describe('buildWeek', () => {
  const days = buildWeek(WEEK, SUNDAY)

  it('returns Monday to Sunday and marks today', () => {
    expect(days.map((d) => d.iso)).toEqual([
      '2026-11-23',
      '2026-11-24',
      '2026-11-25',
      '2026-11-26',
      '2026-11-27',
      '2026-11-28',
      '2026-11-29',
    ])
    expect(days.filter((d) => d.isToday).map((d) => d.weekday)).toEqual([6])
  })

  it('leaves a rest day empty', () => {
    expect(days[3]).toMatchObject({ sessions: [], minutes: 0, main: null })
  })

  it('uses the longest session of a busy day and adds the minutes', () => {
    const busy = buildWeek(
      [activity('2026-11-23', 20), activity('2026-11-23', 50), activity('2026-11-23', null)],
      SUNDAY,
    )[0]
    expect(busy.minutes).toBe(70)
    expect(busy.main?.duration_minutes).toBe(50)
  })

  it('totals the week', () => {
    expect(weekTotals(days)).toEqual({ sessions: 5, minutes: 214, km: 18.4 })
  })
})

describe('groupByWeek', () => {
  const rows = [
    ...WEEK,
    activity('2026-11-21', 38, '5.40'),
    activity('2026-11-16', 35),
    activity('2026-11-15', 40),
    activity('2026-10-29', 30),
  ]

  it('labels this week, last week and older weeks', () => {
    expect(groupByWeek(rows, SUNDAY).map((g) => [g.label, g.items.length])).toEqual([
      ['This week', 5],
      ['Last week', 2],
      ['9 to 15 Nov', 1],
      ['26 Oct to 1 Nov', 1],
    ])
  })

  it('keeps the incoming order and handles an empty list', () => {
    expect(groupByWeek(rows, SUNDAY)[0].items[0]).toBe(WEEK[0])
    expect(groupByWeek([], SUNDAY)).toEqual([])
  })
})
