import { ChoiceChip } from '@/components/ChoiceChip'
import { Field } from '@/components/ui/field'
import { formatDay } from '@/lib/dates'
import { START_CHOICES } from '../lib/start'

type Props = {
  /** Days from today until a new habit starts. */
  value: number
  onChange: (startInDays: number) => void
  /** The day an existing habit started. Its start is shown, not changed. */
  startedOn?: string
}

export function StartField({ value, onChange, startedOn }: Props) {
  if (startedOn) {
    return (
      <Field>
        <span className="text-label font-bold">Started</span>
        <p className="text-muted-foreground">{formatDay(startedOn)}. Every tick you made stays.</p>
      </Field>
    )
  }
  return (
    <Field>
      <span id="habit-start" className="text-label font-bold">
        Starts
      </span>
      <div role="group" aria-labelledby="habit-start" className="flex flex-wrap gap-2">
        {START_CHOICES.map((choice) => (
          <ChoiceChip
            key={choice.value}
            pressed={value === choice.value}
            onClick={() => onChange(choice.value)}
          >
            {choice.label}
          </ChoiceChip>
        ))}
      </div>
    </Field>
  )
}
