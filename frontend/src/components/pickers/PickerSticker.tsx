import type { ComponentProps } from 'react'
import '@/components/stickers/stickers.css'
import { cn } from '@/lib/utils'
import { PICKER_ART, type PickerArtKey } from './picker-art'

type Props = Omit<ComponentProps<'svg'>, 'name'> & { name: PickerArtKey }

/** The small drawn icons of the date and time pickers: calendar, stopwatch and the parts of the day. */
export function PickerSticker({ name, className, ...props }: Props) {
  return (
    <svg
      viewBox="0 0 96 96"
      focusable="false"
      aria-hidden="true"
      className={cn('sticker', className)}
      // The art strings are constants from the generated picker-art.ts; no user input reaches them.
      dangerouslySetInnerHTML={{ __html: PICKER_ART[name] }}
      {...props}
    />
  )
}
