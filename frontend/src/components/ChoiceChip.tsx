import type { ComponentProps } from 'react'
import { cn } from '@/lib/utils'

type Props = Omit<ComponentProps<'button'>, 'type' | 'aria-pressed'> & { pressed: boolean }

/** A small toggle button for picking one of a few quick options, such as "Today" or "Weekdays". */
export function ChoiceChip({ pressed, className, ...props }: Props) {
  return (
    <button
      type="button"
      aria-pressed={pressed}
      className={cn(
        'inline-flex min-h-10 cursor-pointer items-center rounded-[14px] border-2 border-border bg-control px-3.5 text-sm font-bold text-foreground shadow-[0_3px_0_var(--border)] outline-offset-2 transition-transform hover:-translate-y-px active:translate-y-0.5 active:shadow-none aria-pressed:border-brand-ink aria-pressed:bg-volt aria-pressed:text-brand-ink aria-pressed:shadow-[0_3px_0_var(--brand-ink)]',
        className,
      )}
      {...props}
    />
  )
}
