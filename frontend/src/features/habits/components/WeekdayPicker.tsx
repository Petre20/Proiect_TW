import { ChoiceChip } from '@/components/ChoiceChip'
import { WEEKDAY_SHORT, WEEKEND, WORKWEEK } from '../lib/weekdays'

type Props = {
  /** The chosen days, 1 for Monday. */
  value: number[]
  onChange: (days: number[]) => void
  /** The id of the element that names the group. */
  labelledBy: string
}

const sameDays = (a: readonly number[], b: readonly number[]) =>
  a.length === b.length && [...a].sort().join() === [...b].sort().join()

export function WeekdayPicker({ value, onChange, labelledBy }: Props) {
  function toggle(day: number) {
    onChange(
      value.includes(day) ? value.filter((d) => d !== day) : [...value, day].sort((a, b) => a - b),
    )
  }

  return (
    <div className="grid gap-2.5">
      <div role="group" aria-labelledby={labelledBy} className="flex flex-wrap gap-2">
        {WEEKDAY_SHORT.map((label, index) => (
          <ChoiceChip
            key={label}
            pressed={value.includes(index + 1)}
            onClick={() => toggle(index + 1)}
          >
            {label}
          </ChoiceChip>
        ))}
      </div>
      <div role="group" aria-label="Quick picks" className="flex flex-wrap gap-2">
        <ChoiceChip pressed={sameDays(value, WORKWEEK)} onClick={() => onChange(WORKWEEK)}>
          Weekdays
        </ChoiceChip>
        <ChoiceChip pressed={sameDays(value, WEEKEND)} onClick={() => onChange(WEEKEND)}>
          Weekends
        </ChoiceChip>
      </div>
    </div>
  )
}
