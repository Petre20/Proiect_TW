import { useId } from 'react'
import { STICKER_ART, type StickerKey } from '@/components/stickers/sticker-data'
import { Sticker } from '@/components/stickers/Sticker'
import { StickerTile } from '@/components/stickers/StickerTile'
import { PICTURE_GROUPS } from '../lib/pictures'

const TILTS = [-4, 3, -3, 4]

type Props = {
  value: StickerKey | null
  onChange: (key: StickerKey) => void
}

/** Every sticker a habit can wear, in groups. The picture only decorates; ticking a habit never logs an activity. */
export function PicturePicker({ value, onChange }: Props) {
  const name = useId()
  const legendId = useId()
  return (
    <fieldset className="grid min-w-0 gap-3 rounded-3xl border-2 border-border bg-card p-4">
      <legend id={legendId} className="float-left w-full text-label font-bold">
        Picture
      </legend>
      <p className="clear-both text-sm text-muted-foreground">
        It only decorates the habit. Ticking it never logs an activity.
      </p>
      {PICTURE_GROUPS.map((group) => (
        <PictureGroup
          key={group.label}
          name={name}
          label={group.label}
          keys={group.keys}
          value={value}
          onChange={onChange}
        />
      ))}
    </fieldset>
  )
}

type GroupProps = Props & { name: string; label: string; keys: StickerKey[] }

function PictureGroup({ name, label, keys, value, onChange }: GroupProps) {
  const labelId = useId()
  return (
    <div className="grid gap-2">
      <span id={labelId} className="text-caption font-extrabold text-muted-foreground">
        {label}
      </span>
      <div role="radiogroup" aria-labelledby={labelId} className="grid grid-cols-4 gap-2">
        {keys.map((key, index) => (
          <StickerTile
            key={key}
            name={name}
            value={key}
            checked={value === key}
            onSelect={() => onChange(key)}
            label={STICKER_ART[key].name}
            soft={STICKER_ART[key].soft}
            tilt={TILTS[index % TILTS.length]}
            art={<Sticker name={key} className="size-12 group-has-checked:scale-110" />}
          />
        ))}
      </div>
    </div>
  )
}
