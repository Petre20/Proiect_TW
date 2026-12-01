import { useState } from 'react'
import { addDays, addMonths, formatDay, parseDate, toIso } from '@/lib/dates'
import { MonthGrid } from './MonthGrid'
import { PickerField } from './PickerField'
import { PickerSurface } from './PickerSurface'

type Props = {
  id?: string
  /** YYYY-MM-DD, or empty while nothing is picked. */
  value: string
  onChange: (iso: string) => void
  onBlur?: () => void
  today: Date
  /** The first and last day that can be picked, as YYYY-MM-DD. */
  min?: string
  max?: string
  invalid?: boolean
  describedBy?: string
  placeholder?: string
  title?: string
}

/** A date field that opens a month grid. Picking a day closes it. */
export function DatePicker({
  id,
  value,
  onChange,
  onBlur,
  today,
  min,
  max,
  invalid,
  describedBy,
  placeholder = 'Pick a day',
  title = 'Pick a day',
}: Props) {
  const [open, setOpen] = useState(false)
  const [month, setMonth] = useState(() => addMonths(value ? parseDate(value) : today, 0))

  function handleOpenChange(next: boolean) {
    if (next) setMonth(addMonths(value ? parseDate(value) : today, 0))
    else onBlur?.()
    setOpen(next)
  }

  const todayIso = toIso(today)
  const hint = value === todayIso ? 'Today' : value === toIso(addDays(today, -1)) ? 'Yesterday' : undefined

  return (
    <PickerSurface
      open={open}
      onOpenChange={handleOpenChange}
      title={title}
      trigger={
        <PickerField
          id={id}
          art="cal"
          value={value ? formatDay(value) : null}
          hint={hint}
          placeholder={placeholder}
          invalid={invalid}
          aria-describedby={describedBy}
        />
      }
    >
      <MonthGrid
        month={month}
        value={value}
        today={today}
        min={min}
        max={max}
        onMonthChange={setMonth}
        onPick={(iso) => {
          onChange(iso)
          handleOpenChange(false)
        }}
      />
    </PickerSurface>
  )
}
