import { useEffect, useRef, type CSSProperties, type ReactNode } from 'react'
import { cn } from '@/lib/utils'
import { usePlayEffect } from './use-play-effect'

type Props = {
  /** The radio group's name; every tile of one group shares it. */
  name: string
  value: string
  checked: boolean
  onSelect: () => void
  label: string
  /** The sticker, drawn by the caller so a tile can hold any kind of sticker. */
  art: ReactNode
  /** The tint behind the tile once it is picked. */
  soft: string
  /** How far the tile leans, in degrees. */
  tilt?: number
}

/** A sticker with its name, picked like a radio button. Picking it plays the sticker's effect. */
export function StickerTile({ name, value, checked, onSelect, label, art, soft, tilt = 0 }: Props) {
  const { play, fxProps } = usePlayEffect()
  const first = useRef(true)
  useEffect(() => {
    if (first.current) first.current = false
    else if (checked) play()
  }, [checked, play])

  return (
    <label
      {...fxProps}
      style={{ '--soft': soft, '--tilt': `${tilt}deg` } as CSSProperties}
      className={cn(
        'group relative grid cursor-pointer justify-items-center gap-1.5 rounded-[18px] border-2 border-border bg-control px-1 pt-2.5 pb-2 text-xs font-bold tracking-tight shadow-[0_4px_0_var(--control-edge)] transition-[transform,box-shadow,background-color,border-color] duration-150 hover:-translate-y-px',
        'has-checked:-translate-y-0.5 has-checked:border-brand-ink has-checked:bg-(--soft) has-checked:text-brand-ink has-checked:shadow-[0_4px_0_var(--brand-ink)]',
        'dark:has-checked:border-volt dark:has-checked:bg-[color-mix(in_srgb,var(--soft)_20%,var(--card))] dark:has-checked:text-foreground dark:has-checked:shadow-[0_4px_0_var(--volt-edge)]',
        'has-focus-visible:outline-3 has-focus-visible:outline-offset-2 has-focus-visible:outline-ring',
      )}
    >
      <input
        type="radio"
        name={name}
        value={value}
        checked={checked}
        onChange={onSelect}
        className="absolute inset-0 m-0 size-full cursor-pointer opacity-0"
      />
      {art}
      <span className="max-w-full text-center leading-tight wrap-anywhere">{label}</span>
    </label>
  )
}
