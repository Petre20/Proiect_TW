import type { ComponentProps } from 'react'
import { cn } from '@/lib/utils'
import type { PickerArtKey } from './picker-art'
import { PickerSticker } from './PickerSticker'

type Props = Omit<ComponentProps<'button'>, 'type' | 'children' | 'value'> & {
  art: PickerArtKey
  /** The chosen value as text, or null while nothing is chosen. */
  value: string | null
  /** A second, quieter line under the value, such as "Today". */
  hint?: string
  placeholder: string
  invalid?: boolean
}

/** The form field that opens a picker. It takes the place of a native date or time input. */
export function PickerField({ art, value, hint, placeholder, invalid, className, ...props }: Props) {
  return (
    <button
      type="button"
      data-invalid={invalid || undefined}
      className={cn(
        'group grid min-h-15 w-full cursor-pointer grid-cols-[auto_minmax(0,1fr)_auto] items-center gap-3 rounded-field border-2 border-border bg-field py-1.5 pr-3.5 pl-2.5 text-left text-base font-semibold text-foreground shadow-[0_3px_0_var(--muted)] outline-none transition-[border-color,box-shadow,transform] duration-150 hover:border-control-edge active:translate-y-0.5 active:shadow-none',
        'focus-visible:border-ring focus-visible:shadow-[0_0_0_4px_var(--volt)] dark:focus-visible:shadow-[0_0_0_4px_rgb(216_244_90/0.25)]',
        'data-[state=open]:border-ring data-[state=open]:shadow-[0_0_0_4px_var(--volt)] dark:data-[state=open]:shadow-[0_0_0_4px_rgb(216_244_90/0.25)]',
        'data-invalid:border-destructive data-invalid:shadow-[0_0_0_4px_var(--destructive-soft)]',
        className,
      )}
      {...props}
    >
      <PickerSticker name={art} className="size-10 [--tilt:0deg] group-hover:[--tilt:-6deg]" />
      <span className="grid min-w-0 leading-tight">
        {value ? (
          <>
            <b className="num font-display text-[1.0625rem] font-extrabold tracking-tight">{value}</b>
            {hint && <span className="text-sm font-semibold text-muted-foreground">{hint}</span>}
          </>
        ) : (
          <span className="font-semibold text-muted-foreground">{placeholder}</span>
        )}
      </span>
      <svg
        viewBox="0 0 24 24"
        aria-hidden="true"
        focusable="false"
        className="size-5 fill-none stroke-muted-foreground stroke-3 transition-transform duration-200 [stroke-linecap:round] [stroke-linejoin:round] group-data-[state=open]:rotate-180 group-data-[state=open]:stroke-foreground"
      >
        <path d="m6.5 9.5 5.5 5.5 5.5-5.5" />
      </svg>
    </button>
  )
}
