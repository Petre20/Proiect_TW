import { Controller, useWatch, type UseFormReturn } from 'react-hook-form'
import { Collapse } from '@/components/Collapse'
import { SegmentedControl } from '@/components/SegmentedControl'
import { Field, FieldError } from '@/components/ui/field'
import type { HabitFormValues } from '../schemas'
import type { HabitFrequency } from '../types'
import { WeekdayPicker } from './WeekdayPicker'

const FREQUENCY_OPTIONS: { value: HabitFrequency; label: string }[] = [
  { value: 'daily', label: 'Every day' },
  { value: 'selected_days', label: 'Specific days' },
]

/** How often the habit shows up, and on which days when it is not every day. */
export function ScheduleFields({ form }: { form: UseFormReturn<HabitFormValues> }) {
  const frequency = useWatch({ control: form.control, name: 'frequency' })

  return (
    <div className="grid gap-5">
      <Field>
        <span id="habit-frequency" className="text-label font-bold">
          How often
        </span>
        <Controller
          control={form.control}
          name="frequency"
          render={({ field }) => (
            <SegmentedControl
              value={field.value}
              onChange={field.onChange}
              options={FREQUENCY_OPTIONS}
              labelledBy="habit-frequency"
            />
          )}
        />
      </Field>

      <Collapse open={frequency === 'selected_days'} gap="1.25rem">
        <Field>
          <span id="habit-days" className="text-label font-bold">
            Which days
          </span>
          <Controller
            control={form.control}
            name="weekdays"
            render={({ field }) => (
              <WeekdayPicker
                value={field.value}
                onChange={field.onChange}
                labelledBy="habit-days"
              />
            )}
          />
          <FieldError>{form.formState.errors.weekdays?.message}</FieldError>
        </Field>
      </Collapse>
    </div>
  )
}
