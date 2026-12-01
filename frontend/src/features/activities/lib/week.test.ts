import { activity, SUNDAY, WEEK } from './fixtures'
import { buildWeek, weekTotals } from './week'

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
