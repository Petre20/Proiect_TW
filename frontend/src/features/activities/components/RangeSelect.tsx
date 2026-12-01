import { CalendarDays, ChevronDown } from 'lucide-react'
import { cn } from '@/lib/utils'
import { RANGE_LABELS, type RangePreset } from '../lib/range'

type Props = { value: RangePreset; onChange: (value: RangePreset) => void; className?: string }

export function RangeSelect({ value, onChange, className }: Props) {
  return (
    <label className={cn('relative inline-flex items-center text-muted-foreground', className)}>
      <CalendarDays aria-hidden="true" className="pointer-events-none absolute left-3.5 size-5" />
      <span className="sr-only">Date range</span>
      <select
        value={value}
        onChange={(event) => onChange(event.target.value as RangePreset)}
        className="min-h-11.5 w-full cursor-pointer appearance-none rounded-[14px] border-2 border-border bg-field py-2 pr-10 pl-11 text-base font-bold text-foreground shadow-[0_3px_0_var(--muted)] outline-none hover:border-control-edge focus-visible:border-ring focus-visible:shadow-[0_0_0_4px_var(--volt)] lg:w-auto lg:min-w-44"
      >
        {(Object.keys(RANGE_LABELS) as RangePreset[]).map((preset) => (
          <option key={preset} value={preset}>
            {RANGE_LABELS[preset]}
          </option>
        ))}
      </select>
      <ChevronDown aria-hidden="true" className="pointer-events-none absolute right-3.5 size-5" />
    </label>
  )
}
