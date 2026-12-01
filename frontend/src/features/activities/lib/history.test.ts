import { activity, SUNDAY, WEEK } from './fixtures'
import { groupByWeek } from './history'

const ROWS = [
  ...WEEK,
  activity('2026-11-21', 38, '5.40'),
  activity('2026-11-16', 35),
  activity('2026-11-15', 40),
  activity('2026-10-29', 30),
]

describe('groupByWeek', () => {
  it('labels this week, last week and older weeks', () => {
    expect(groupByWeek(ROWS, SUNDAY).map((g) => [g.label, g.items.length])).toEqual([
      ['This week', 5],
      ['Last week', 2],
      ['9 to 15 Nov', 1],
      ['26 Oct to 1 Nov', 1],
    ])
  })

  it('keeps the incoming order and handles an empty list', () => {
    expect(groupByWeek(ROWS, SUNDAY)[0].items[0]).toBe(WEEK[0])
    expect(groupByWeek([], SUNDAY)).toEqual([])
  })
})
