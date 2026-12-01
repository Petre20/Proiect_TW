import { addDays, formatDay, formatRange, parseDate, startOfWeek, toIso } from './dates'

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

  it('writes short labels', () => {
    expect(formatDay('2026-11-28')).toBe('Sat 28 Nov')
    expect(formatRange(new Date(2026, 10, 9), new Date(2026, 10, 15))).toBe('9 to 15 Nov')
    expect(formatRange(new Date(2026, 9, 26), new Date(2026, 10, 1))).toBe('26 Oct to 1 Nov')
  })
})
