import { Minus, Plus } from 'lucide-react'
import { useId } from 'react'
import { ChoiceChip } from '@/components/ChoiceChip'
import { SegmentedControl } from '@/components/SegmentedControl'
import { Button } from '@/components/ui/button'
import { Field, FieldError, FieldLabel } from '@/components/ui/field'
import { Input } from '@/components/ui/input'
import { formatMinutes } from '@/lib/format'
import { formatAmount, UNITS } from '../lib/draft'
import type { GoalUnit } from '../types'

const MEASURES = [
  { value: 'sessions', label: 'Sessions' },
  { value: 'minutes', label: 'Minutes' },
  { value: 'km', label: 'Distance' },
] as const

type Props = {
  unit: GoalUnit
  units: GoalUnit[]
  quick: number[]
  max: number
  target: string
  error: string | null
  onUnit: (unit: GoalUnit) => void
  onTarget: (text: string) => void
}

export function TargetStep({ unit, units, quick, max, target, error, onUnit, onTarget }: Props) {
  const measureId = useId()
  const inputId = useId()
  const errorId = `${inputId}-error`
  const { short, step } = UNITS[unit]

  function bump(direction: 1 | -1) {
    const next = (Number(target.replace(',', '.')) || 0) + direction * step
    onTarget(String(Math.min(max, next > 0 ? Math.round(next * 100) / 100 : step)))
  }

  const minutes = Number(target)
  const hint = unit === 'minutes' && minutes >= 60 ? formatMinutes(minutes) : null

  return (
    <>
      {units.length === 1 ? (
        <p className="rounded-2xl bg-muted p-3 font-semibold text-muted-foreground">
          Habit goals count days: one day for each tick.
        </p>
      ) : (
        <Field>
          <span id={measureId} className="text-label font-bold">
            Measured in
          </span>
          <SegmentedControl value={unit} onChange={onUnit} options={MEASURES.filter((measure) => units.includes(measure.value))} labelledBy={measureId} />
        </Field>
      )}

      <Field>
        <FieldLabel htmlFor={inputId}>Target</FieldLabel>
        <div className="grid grid-cols-[auto_minmax(0,1fr)_auto] items-center gap-2.5">
          <Button type="button" variant="outline" size="icon" aria-label="Lower the target" onClick={() => bump(-1)}>
            <Minus strokeWidth={3} />
          </Button>
          <div className="relative">
            <Input
              id={inputId}
              inputMode="decimal"
              autoComplete="off"
              maxLength={8}
              value={target}
              onChange={(event) => onTarget(event.target.value)}
              aria-invalid={!!error || undefined}
              aria-describedby={error ? errorId : undefined}
              className="num h-16 px-14 text-center font-display text-3xl font-extrabold tracking-tight"
            />
            <span aria-hidden="true" className="pointer-events-none absolute top-1/2 right-4 -translate-y-1/2 font-bold text-muted-foreground">
              {short}
            </span>
          </div>
          <Button type="button" variant="outline" size="icon" aria-label="Raise the target" onClick={() => bump(1)}>
            <Plus strokeWidth={3} />
          </Button>
        </div>
        <div role="group" aria-label="Common targets" className="mt-1 flex flex-wrap gap-2">
          {quick.map((value) => (
            <ChoiceChip key={value} pressed={Number(target) === value} onClick={() => onTarget(String(value))} className="num min-h-9">
              {formatAmount(unit, value)}
            </ChoiceChip>
          ))}
        </div>
        {hint && <p className="text-sm font-semibold text-muted-foreground">That is {hint}.</p>}
        <FieldError id={errorId}>{error}</FieldError>
      </Field>
    </>
  )
}
