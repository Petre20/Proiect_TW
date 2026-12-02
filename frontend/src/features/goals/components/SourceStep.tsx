import { useId, useState } from 'react'
import { Link } from 'react-router'
import { SegmentedControl } from '@/components/SegmentedControl'
import { STICKER_ART } from '@/components/stickers/sticker-data'
import { StickerTile } from '@/components/stickers/StickerTile'
import type { SourceKind, SourceOption } from '../lib/draft'
import { SourceArt } from './SourceArt'

const TILTS = [-4, 3, -3, 4]
const GROUPS = [
  { value: 'any', label: 'Everything' },
  { value: 'type', label: 'Activity type' },
  { value: 'habit', label: 'Habit' },
] as const

type Props = {
  options: SourceOption[]
  value: SourceOption
  onChange: (key: string) => void
}

export function SourceStep({ options, value, onChange }: Props) {
  const groupId = useId()
  const radioName = useId()
  const [group, setGroup] = useState(value.kind)

  function pickGroup(kind: SourceKind) {
    setGroup(kind)
    const first = options.find((option) => option.kind === kind)
    if (first) onChange(first.key)
  }

  const shown = options.filter((option) => option.kind === group)

  return (
    <>
      <span id={groupId} className="sr-only">
        Count by
      </span>
      <SegmentedControl value={group} onChange={pickGroup} options={GROUPS} labelledBy={groupId} />

      {group === 'any' ? (
        <div className="grid grid-cols-[minmax(0,8rem)_minmax(0,1fr)] items-center gap-4">
          <div className="grid justify-items-center gap-1.5 rounded-[18px] border-2 border-brand-ink bg-[#F1FAD0] px-1 pt-2.5 pb-2 text-xs font-bold text-brand-ink shadow-[0_4px_0_var(--brand-ink)] dark:border-volt dark:bg-[color-mix(in_srgb,#F1FAD0_20%,var(--card))] dark:text-foreground dark:shadow-[0_4px_0_var(--volt-edge)]">
            <SourceArt source={value} className="size-12" />
            <span>{value.label}</span>
          </div>
          <p className="font-semibold text-muted-foreground">
            Every session you log counts, whatever the type. Good for goals like moving 150 minutes a week.
          </p>
        </div>
      ) : shown.length ? (
        <div role="radiogroup" aria-label={group === 'type' ? 'Activity type' : 'Habit'} className="grid grid-cols-3 gap-2">
          {shown.map((option, index) => (
            <StickerTile
              key={option.key}
              name={radioName}
              value={option.key}
              checked={option.key === value.key}
              onSelect={() => onChange(option.key)}
              label={option.label}
              soft={option.stickerKey ? STICKER_ART[option.stickerKey].soft : 'var(--muted)'}
              tilt={TILTS[index % TILTS.length]}
              art={<SourceArt source={option} className="size-12 group-has-checked:scale-110" />}
            />
          ))}
        </div>
      ) : (
        <p className="rounded-2xl bg-muted p-3 font-semibold text-muted-foreground">
          You have no active habits yet.{' '}
          <Link to="/habits/new" className="text-foreground underline underline-offset-4">
            Make one first
          </Link>
          .
        </p>
      )}

      <p className="min-h-[1.3em] text-sm text-muted-foreground">
        {group === 'type' && 'Only sessions of this type add to the goal.'}
        {group === 'habit' && 'Only the days you tick this habit add to the goal.'}
      </p>
    </>
  )
}
