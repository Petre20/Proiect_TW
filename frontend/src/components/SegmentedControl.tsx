import { cn } from '@/lib/utils'

type Option<T extends string> = { value: T; label: string }

type Props<T extends string> = {
  value: T
  onChange: (value: T) => void
  options: readonly Option<T>[]
  /** The id of the element that names the group. */
  labelledBy: string
  className?: string
}

/** A few choices side by side, one active at a time. */
export function SegmentedControl<T extends string>({
  value,
  onChange,
  options,
  labelledBy,
  className,
}: Props<T>) {
  return (
    <div
      role="group"
      aria-labelledby={labelledBy}
      className={cn('grid gap-1 rounded-2xl bg-muted p-1', className)}
      style={{ gridTemplateColumns: `repeat(${options.length}, minmax(0, 1fr))` }}
    >
      {options.map((option) => (
        <button
          key={option.value}
          type="button"
          aria-pressed={value === option.value}
          onClick={() => onChange(option.value)}
          className="min-h-11 cursor-pointer rounded-xl px-3 text-label font-bold text-muted-foreground outline-offset-2 transition-[background-color,color,box-shadow] hover:text-foreground aria-pressed:bg-card aria-pressed:text-foreground aria-pressed:shadow-[0_3px_0_var(--border)]"
        >
          {option.label}
        </button>
      ))}
    </div>
  )
}
