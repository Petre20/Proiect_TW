import type { ComponentProps } from 'react'
import { cn } from '@/lib/utils'
import { KEYCAP } from './keycap'

/** A square keycap holding an icon: the month arrows and the minute plus and minus. */
export function NavKey({ className, ...props }: Omit<ComponentProps<'button'>, 'type'>) {
  return (
    <button
      type="button"
      className={cn(
        KEYCAP,
        'grid size-11 shrink-0 place-items-center rounded-[14px] disabled:opacity-40 [&_svg]:size-5 [&_svg]:fill-none [&_svg]:stroke-current [&_svg]:stroke-[3.2] [&_svg]:[stroke-linecap:round] [&_svg]:[stroke-linejoin:round]',
        className,
      )}
      {...props}
    />
  )
}
