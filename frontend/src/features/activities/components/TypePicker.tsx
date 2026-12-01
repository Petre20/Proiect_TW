import { useEffect, useId, useRef, type CSSProperties } from 'react'
import { stickerKeyFor } from '@/components/stickers/lookup'
import { STICKER_ART } from '@/components/stickers/sticker-data'
import { TypeSticker } from '@/components/stickers/TypeSticker'
import { usePlayEffect } from '@/components/stickers/use-play-effect'
import { cn } from '@/lib/utils'
import type { ActivityType } from '../types'

const TILTS = [-4, 3, -3, 4]

function Tile({
  type,
  index,
  name,
  checked,
  onSelect,
}: {
  type: ActivityType
  index: number
  name: string
  checked: boolean
  onSelect: () => void
}) {
  const { play, fxProps } = usePlayEffect()
  const key = stickerKeyFor(type.name)
  const soft = key ? STICKER_ART[key].soft : 'var(--muted)'
  const first = useRef(true)
  useEffect(() => {
    if (first.current) first.current = false
    else if (checked) play()
  }, [checked, play])

  return (
    <label
      {...fxProps}
      style={{ '--soft': soft, '--tilt': `${TILTS[index % TILTS.length]}deg` } as CSSProperties}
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
        value={type.id}
        checked={checked}
        onChange={onSelect}
        className="absolute inset-0 m-0 size-full cursor-pointer opacity-0"
      />
      <TypeSticker typeName={type.name} className="size-12 group-has-checked:scale-110" />
      <span>{type.name}</span>
    </label>
  )
}

type Props = {
  types: ActivityType[]
  value: number | null
  onChange: (typeId: number) => void
  labelledBy?: string
  className?: string
}

/** The types as sticker tiles, one choice, like a radio group. */
export function TypePicker({ types, value, onChange, labelledBy, className }: Props) {
  const name = useId()
  return (
    <div role="radiogroup" aria-labelledby={labelledBy} className={cn('grid grid-cols-4 gap-2', className)}>
      {types.map((type, index) => (
        <Tile key={type.id} type={type} index={index} name={name} checked={value === type.id} onSelect={() => onChange(type.id)} />
      ))}
    </div>
  )
}
