import { useId } from 'react'
import { Field, FieldError, FieldLabel } from '@/components/ui/field'
import { Input } from '@/components/ui/input'
import { NAME_MAX } from '../lib/draft'

type Props = {
  name: string
  error: string | null
  /** The summary rows with a way back to each step. Left out when the form is not a wizard. */
  review?: { label: string; value: string; step: number }[]
  onName: (name: string) => void
  onGoTo?: (step: number) => void
}

export function NameStep({ name, error, review = [], onName, onGoTo }: Props) {
  const id = useId()
  const errorId = `${id}-error`

  return (
    <>
      <Field>
        <FieldLabel htmlFor={id}>Name</FieldLabel>
        <Input
          id={id}
          value={name}
          maxLength={NAME_MAX}
          autoComplete="off"
          onChange={(event) => onName(event.target.value)}
          aria-invalid={!!error || undefined}
          aria-describedby={error ? errorId : undefined}
        />
        <FieldError id={errorId}>{error}</FieldError>
      </Field>

      <dl className="grid gap-1.5 empty:hidden">
        {review.map((row) => (
          <div key={row.label} className="grid grid-cols-[5.2rem_minmax(0,1fr)_auto] items-start gap-2.5 rounded-2xl bg-muted px-3 py-2">
            <dt className="text-sm font-bold text-muted-foreground">{row.label}</dt>
            <dd className="min-w-0 font-extrabold wrap-anywhere">{row.value}</dd>
            <button
              type="button"
              onClick={() => onGoTo?.(row.step)}
              className="cursor-pointer rounded-lg px-1 text-sm font-bold underline decoration-2 underline-offset-4 outline-offset-2"
            >
              Change<span className="sr-only"> {row.label.toLowerCase()}</span>
            </button>
          </div>
        ))}
      </dl>
    </>
  )
}
