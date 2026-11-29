import { MonogramSticker } from '@/components/stickers/MonogramSticker'
import { Sticker } from '@/components/stickers/Sticker'
import { usePlayEffect } from '@/components/stickers/use-play-effect'
import {
  ACTIVITY_STICKER_KEYS,
  HABIT_STICKER_KEYS,
  STICKER_ART,
  type StickerKey,
} from '@/components/stickers/sticker-data'

function Tile({ name, index }: { name: StickerKey; index: number }) {
  const { play, fxProps } = usePlayEffect()
  const art = STICKER_ART[name]
  return (
    <button
      type="button"
      onClick={play}
      {...fxProps}
      style={
        {
          '--soft': art.soft,
          '--deep': art.deep,
          '--tilt': `${index % 2 ? 4 : -5}deg`,
        } as React.CSSProperties
      }
      className="grid cursor-pointer justify-items-center gap-2 rounded-lg bg-(--soft) px-3 pt-5 pb-3 text-(--deep) dark:bg-[color-mix(in_srgb,var(--soft)_17%,var(--card))] dark:text-foreground"
    >
      <Sticker name={name} className="size-16" />
      <span className="text-label font-extrabold">{art.name}</span>
    </button>
  )
}

export function StickerSection() {
  return (
    <div className="grid gap-6">
      <div className="grid gap-3">
        <h3 className="text-base">Activity types</h3>
        <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-6">
          {ACTIVITY_STICKER_KEYS.map((key, i) => (
            <Tile key={key} name={key} index={i} />
          ))}
        </div>
      </div>
      <div className="grid gap-3">
        <h3 className="text-base">Habits</h3>
        <div className="grid grid-cols-2 gap-3 sm:grid-cols-4 lg:grid-cols-6">
          {HABIT_STICKER_KEYS.map((key, i) => (
            <Tile key={key} name={key} index={i} />
          ))}
        </div>
      </div>
      <div className="grid gap-3">
        <h3 className="text-base">States and sizes</h3>
        <div className="flex flex-wrap items-end gap-6">
          <figure className="grid justify-items-center gap-2">
            <Sticker name="yoga" ghost className="size-14" />
            <figcaption className="text-caption text-muted-foreground">Planned</figcaption>
          </figure>
          <figure className="grid justify-items-center gap-2">
            <MonogramSticker label="Climbing" className="size-14" />
            <figcaption className="text-caption text-muted-foreground">No drawing</figcaption>
          </figure>
          {([56, 40, 28] as const).map((px) => (
            <figure key={px} className="grid justify-items-center gap-2">
              <Sticker name="running" style={{ width: px, height: px }} />
              <figcaption className="text-caption text-muted-foreground">{px}px</figcaption>
            </figure>
          ))}
        </div>
      </div>
    </div>
  )
}
