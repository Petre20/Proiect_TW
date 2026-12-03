import type { ComponentProps } from 'react'
import '@/components/stickers/stickers.css'
import { cn } from '@/lib/utils'
import { SETTINGS_ART, type SettingsArtKey } from '../art'

type Props = Omit<ComponentProps<'svg'>, 'name'> & { name: SettingsArtKey }

export function SectionSticker({ name, className, ...props }: Props) {
  return (
    <svg
      viewBox="0 0 96 96"
      focusable="false"
      aria-hidden="true"
      className={cn('sticker', className)}
      // The art strings are constants from the generated art.ts; no user input reaches them.
      dangerouslySetInnerHTML={{ __html: SETTINGS_ART[name] }}
      {...props}
    />
  )
}
