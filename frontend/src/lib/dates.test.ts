import { addDays, addMonths, formatDay, formatRange, formatTime, monthWeeks, parseDate, parseTime, startOfWeek, toIso } from './dates'

describe('dates', () => {
  it('reads and writes plain dates without shifting the day', () => {
    expect(toIso(parseDate('2026-11-28'))).toBe('2026-11-28')
    expect(toIso(addDays(parseDate('2026-11-30'), 1))).toBe('2026-12-01')
  })

  it('starts the week on Monday', () => {
    expect(toIso(startOfWeek(new Date(2026, 10, 29)))).toBe('2026-11-23')
    expect(toIso(startOfWeek(new Date(2026, 10, 23)))).toBe('2026-11-23')
    expect(toIso(startOfWeek(new Date(2026, 11, 2)))).toBe('2026-11-30')
  })

  it('lays a month out in Monday-first weeks with nulls around it', () => {
    const weeks = monthWeeks(2026, 10)
    expect(weeks).toHaveLength(6)
    expect(weeks[0].map((d) => d?.getDate() ?? null)).toEqual([null, null, null, null, null, null, 1])
    expect(weeks[5].map((d) => d?.getDate() ?? null)).toEqual([30, null, null, null, null, null, null])
    expect(monthWeeks(2026, 1)[4].map((d) => d?.getDate() ?? null)).toEqual([23, 24, 25, 26, 27, 28, null])
  })

  it('steps months from the first of the month', () => {
    expect(toIso(addMonths(new Date(2026, 0, 31), 1))).toBe('2026-02-01')
    expect(toIso(addMonths(new Date(2026, 0, 15), -1))).toBe('2025-12-01')
  })

  it('reads and writes times', () => {
    expect(parseTime('18:30')).toEqual({ hours: 18, minutes: 30 })
    expect(parseTime('07:05:00')).toEqual({ hours: 7, minutes: 5 })
    expect(parseTime('')).toBeNull()
    expect(parseTime('24:00')).toBeNull()
    expect(formatTime(7, 5)).toBe('07:05')
  })

  it('writes short labels', () => {
    expect(formatDay('2026-11-28')).toBe('Sat 28 Nov')
    expect(formatRange(new Date(2026, 10, 9), new Date(2026, 10, 15))).toBe('9 to 15 Nov')
    expect(formatRange(new Date(2026, 9, 26), new Date(2026, 10, 1))).toBe('26 Oct to 1 Nov')
  })
})
