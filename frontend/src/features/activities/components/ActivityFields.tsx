import { Minus, Plus } from 'lucide-react'
import { Controller, useWatch, type UseFormReturn } from 'react-hook-form'
import { Collapse } from '@/components/Collapse'
import { DatePicker } from '@/components/pickers/DatePicker'
import { TimePicker } from '@/components/pickers/TimePicker'
import { Button } from '@/components/ui/button'
import { Field, FieldError, FieldLabel } from '@/components/ui/field'
import { Input } from '@/components/ui/input'
import { Textarea } from '@/components/ui/textarea'
import { addDays, toIso } from '@/lib/dates'
import { cn } from '@/lib/utils'
import { fieldsFor } from '../lib/type-fields'
import { DURATION_MAX, NOTES_MAX, type ActivityFormValues } from '../schemas'
import { IntensityPicker } from './IntensityPicker'

const QUICK = [15, 30, 45, 60]
const CHIP =
  'inline-flex min-h-10 cursor-pointer items-center rounded-[14px] border-2 border-border bg-control px-3.5 text-sm font-bold text-foreground shadow-[0_3px_0_var(--border)] outline-offset-2 transition-transform hover:-translate-y-px active:translate-y-0.5 active:shadow-none aria-pressed:border-brand-ink aria-pressed:bg-volt aria-pressed:text-brand-ink aria-pressed:shadow-[0_3px_0_var(--brand-ink)]'

type Props = {
  form: UseFormReturn<ActivityFormValues>
  /** The chosen type decides which fields show. */
  typeName: string
  today: Date
  /** Keeps ids unique when two forms share a page. */
  idPrefix?: string
}

function Optional() {
  return <span className="text-sm font-semibold text-muted-foreground"> optional</span>
}

export function ActivityFields({ form, typeName, today, idPrefix = 'af' }: Props) {
  const { register, control, setValue, formState } = form
  const { errors } = formState
  const fields = fieldsFor(typeName)
  const todayIso = toIso(today)
  const yesterdayIso = toIso(addDays(today, -1))
  const [date, duration, notes] = useWatch({ control, name: ['date', 'duration', 'notes'] })

  function setField(name: 'date' | 'duration', value: string) {
    setValue(name, value, { shouldDirty: true, shouldValidate: true })
  }

  function bump(delta: number) {
    setField('duration', String(Math.min(DURATION_MAX, Math.max(1, (parseInt(duration, 10) || 0) + delta))))
  }

  return (
    <div className="grid gap-5">
      <Field>
        <span id={`${idPrefix}-when`} className="text-label font-bold">
          When
        </span>
        <div role="group" aria-labelledby={`${idPrefix}-when`} className="flex flex-wrap gap-2">
          {[
            { label: 'Today', iso: todayIso },
            { label: 'Yesterday', iso: yesterdayIso },
          ].map((chip) => (
            <button key={chip.iso} type="button" aria-pressed={date === chip.iso} onClick={() => setField('date', chip.iso)} className={CHIP}>
              {chip.label}
            </button>
          ))}
        </div>
      </Field>

      <div className="grid grid-cols-2 gap-3">
        <Field>
          <FieldLabel htmlFor={`${idPrefix}-date`}>Date</FieldLabel>
          <Controller
            control={control}
            name="date"
            render={({ field }) => (
              <DatePicker
                id={`${idPrefix}-date`}
                value={field.value}
                onChange={field.onChange}
                onBlur={field.onBlur}
                today={today}
                max={todayIso}
                invalid={!!errors.date}
                describedBy={errors.date ? `${idPrefix}-date-error` : undefined}
              />
            )}
          />
          <FieldError id={`${idPrefix}-date-error`}>{errors.date?.message}</FieldError>
        </Field>
        <Field>
          <FieldLabel htmlFor={`${idPrefix}-time`}>
            Start time
            <Optional />
          </FieldLabel>
          <Controller
            control={control}
            name="time"
            render={({ field }) => (
              <TimePicker id={`${idPrefix}-time`} value={field.value} onChange={field.onChange} onBlur={field.onBlur} optional />
            )}
          />
        </Field>
      </div>

      <Field>
        <FieldLabel htmlFor={`${idPrefix}-duration`}>Duration</FieldLabel>
        <div className="grid grid-cols-[auto_minmax(0,1fr)_auto] items-center gap-2.5">
          <Button type="button" variant="outline" size="icon" aria-label="5 minutes less" onClick={() => bump(-5)}>
            <Minus strokeWidth={3} />
          </Button>
          <div className="relative">
            <Input
              id={`${idPrefix}-duration`}
              inputMode="numeric"
              autoComplete="off"
              aria-invalid={!!errors.duration || undefined}
              aria-describedby={errors.duration ? `${idPrefix}-duration-error` : undefined}
              className="num h-16 px-14 text-center font-display text-3xl font-extrabold tracking-tight"
              {...register('duration')}
            />
            <span aria-hidden="true" className="pointer-events-none absolute top-1/2 right-4 -translate-y-1/2 font-bold text-muted-foreground">
              min
            </span>
          </div>
          <Button type="button" variant="outline" size="icon" aria-label="5 minutes more" onClick={() => bump(5)}>
            <Plus strokeWidth={3} />
          </Button>
        </div>
        <div role="group" aria-label="Quick durations" className="mt-1 flex flex-wrap gap-2">
          {QUICK.map((minutes) => (
            <button
              key={minutes}
              type="button"
              aria-pressed={parseInt(duration, 10) === minutes}
              onClick={() => setField('duration', String(minutes))}
              className={cn(CHIP, 'num min-h-9')}
            >
              {minutes}
            </button>
          ))}
        </div>
        <FieldError id={`${idPrefix}-duration-error`}>{errors.duration?.message}</FieldError>
      </Field>

      <Collapse open={fields.distance} gap="1.25rem">
        <Field>
          <FieldLabel htmlFor={`${idPrefix}-distance`}>
            Distance
            <Optional />
          </FieldLabel>
          <div className="relative">
            <Input
              id={`${idPrefix}-distance`}
              inputMode="decimal"
              autoComplete="off"
              aria-invalid={!!errors.distance || undefined}
              className="num pr-12"
              {...register('distance')}
            />
            <span aria-hidden="true" className="pointer-events-none absolute top-1/2 right-4 -translate-y-1/2 font-bold text-muted-foreground">
              km
            </span>
          </div>
          <FieldError>{errors.distance?.message}</FieldError>
        </Field>
      </Collapse>

      <Collapse open={fields.intensity} gap="1.25rem">
        <Field>
          <span id={`${idPrefix}-intensity`} className="text-label font-bold">
            Intensity
            <Optional />
          </span>
          <Controller
            control={control}
            name="intensity"
            render={({ field }) => (
              <IntensityPicker value={field.value} onChange={field.onChange} labelledBy={`${idPrefix}-intensity`} allowClear />
            )}
          />
        </Field>
      </Collapse>

      <Field>
        <FieldLabel htmlFor={`${idPrefix}-notes`}>
          Notes
          <Optional />
        </FieldLabel>
        <Textarea
          id={`${idPrefix}-notes`}
          rows={2}
          maxLength={NOTES_MAX}
          placeholder={fields.notesHint}
          aria-invalid={!!errors.notes || undefined}
          {...register('notes')}
        />
        {notes.length >= NOTES_MAX * 0.8 && (
          <p aria-live="polite" className={cn('num text-right text-sm font-semibold', notes.length >= NOTES_MAX ? 'text-destructive-text' : 'text-muted-foreground')}>
            {notes.length} / {NOTES_MAX}
          </p>
        )}
        <FieldError>{errors.notes?.message}</FieldError>
      </Field>
    </div>
  )
}
