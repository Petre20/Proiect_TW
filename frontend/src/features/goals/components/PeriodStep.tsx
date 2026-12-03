import { useId } from 'react'
import { ChoiceChip } from '@/components/ChoiceChip'
import { Collapse } from '@/components/Collapse'
import { SegmentedControl } from '@/components/SegmentedControl'
import { Field } from '@/components/ui/field'
import { START_CHOICES } from '@/features/habits/lib/start'
import type { GoalPeriod } from '../types'

const PERIODS = [
  { value: 'daily', label: 'Day' },
  { value: 'weekly', label: 'Week' },
  { value: 'monthly', label: 'Month' },
  { value: 'custom', label: 'Custom' },
] as const

const END_CHOICES = [
  { value: 14, label: 'In 2 weeks' },
  { value: 30, label: 'In a month' },
  { value: 90, label: 'In 3 months' },
]

type Props = {
  period: GoalPeriod
  startInDays: number
  endInDays: number
  note: string
  onPeriod: (period: GoalPeriod) => void
  /** Leave it out to keep the start date as it is. */
  onStart?: (days: number) => void
  onEnd: (days: number) => void
}

export function PeriodStep({ period, startInDays, endInDays, note, onPeriod, onStart, onEnd }: Props) {
  const periodId = useId()
  const startId = useId()
  const endId = useId()

  return (
    <>
      <Field>
        <span id={periodId} className="text-label font-bold">
          Period
        </span>
        <SegmentedControl value={period} onChange={onPeriod} options={PERIODS} labelledBy={periodId} />
      </Field>

      {onStart && (
        <Field>
          <span id={startId} className="text-label font-bold">
            Starts
          </span>
          <div role="group" aria-labelledby={startId} className="flex flex-wrap gap-2">
            {START_CHOICES.map((choice) => (
              <ChoiceChip key={choice.value} pressed={startInDays === choice.value} onClick={() => onStart(choice.value)}>
                {choice.label}
              </ChoiceChip>
            ))}
          </div>
        </Field>
      )}

      <Collapse open={period === 'custom'} gap="0.75rem">
        <Field>
          <span id={endId} className="text-label font-bold">
            Ends
          </span>
          <div role="group" aria-labelledby={endId} className="flex flex-wrap gap-2">
            {END_CHOICES.map((choice) => (
              <ChoiceChip key={choice.value} pressed={endInDays === choice.value} onClick={() => onEnd(choice.value)}>
                {choice.label}
              </ChoiceChip>
            ))}
          </div>
        </Field>
      </Collapse>

      <p className="rounded-2xl bg-muted p-3 text-label font-semibold text-muted-foreground">{note}</p>
    </>
  )
}
