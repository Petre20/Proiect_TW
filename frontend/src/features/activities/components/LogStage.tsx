import { useEffect, useRef } from 'react'
import { Check } from 'lucide-react'
import { TypeSticker } from '@/components/stickers/TypeSticker'
import { usePlayEffect } from '@/components/stickers/use-play-effect'
import { cn } from '@/lib/utils'
import type { LaneDay } from '../lib/week'
import type { ActivityType, Intensity } from '../types'
import './intensity-picker.css'

const DAY_NAMES = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
const LEVEL_WORD: Record<Intensity, string> = { light: 'Light', moderate: 'Moderate', hard: 'Hard' }

function StageSticker({ type, active, tilt }: { type: ActivityType; active: boolean; tilt: number }) {
  const { play, fxProps } = usePlayEffect()
  const first = useRef(true)
  useEffect(() => {
    if (first.current) first.current = false
    else if (active) play()
  }, [active, play])

  return (
    <div
      {...fxProps}
      aria-hidden="true"
      style={{ rotate: active ? '0deg' : `${tilt * 3}deg` }}
      className={cn(
        'absolute inset-0 grid place-items-center transition-[opacity,scale,rotate] duration-500 ease-[var(--spring)]',
        active ? 'scale-100 opacity-100' : 'pointer-events-none scale-60 opacity-0',
      )}
    >
      <TypeSticker typeName={type.name} className="size-[62%] drop-shadow-[0_5px_0_rgb(0_0_0/0.32)]" />
    </div>
  )
}

type Props = {
  types: ActivityType[]
  typeId: number | null
  typeName: string
  minutes: number | null
  /** Shown only when the type asks for a distance and one is entered. */
  distance: string | null
  /** The chosen level, "none" for types with no intensity, "unset" while nothing is picked. */
  level: Intensity | 'none' | 'unset'
  days: LaneDay[]
}

export function LogStage({ types, typeId, typeName, minutes, distance, level, days }: Props) {
  const sessions = days.reduce((sum, day) => sum + day.sessions.length, 0)
  return (
    <section
      aria-label="Preview"
      data-level={level}
      className="lv-scope ink-panel relative isolate grid grid-cols-[auto_minmax(0,1fr)] items-center gap-x-4 gap-y-2 overflow-hidden rounded-lg p-4 before:pointer-events-none before:absolute before:inset-0 before:-z-10 before:bg-[radial-gradient(46%_78%_at_22%_50%,color-mix(in_srgb,var(--lv)_calc(var(--gl)*85%),transparent),transparent_70%)]"
    >
      <div className="relative aspect-square w-[min(38vw,156px)]">
        <svg viewBox="0 0 220 220" aria-hidden="true" focusable="false" className="absolute inset-0 size-full overflow-visible">
          <circle cx="110" cy="110" r="101" pathLength="100" className="fill-none stroke-white/15" strokeWidth="8" />
          <circle
            cx="110"
            cy="110"
            r="101"
            pathLength="100"
            strokeWidth="8"
            strokeLinecap="round"
            className="origin-center -rotate-90 fill-none stroke-(--lv) transition-[stroke-dasharray] duration-700 ease-[var(--spring)] [stroke-dasharray:var(--arc)_100] [transform-box:fill-box] [filter:drop-shadow(0_0_6px_color-mix(in_srgb,var(--lv)_65%,transparent))]"
          />
        </svg>
        {types.map((type, i) => (
          <StageSticker key={type.id} type={type} active={type.id === typeId} tilt={[-4, 3, -3, 4][i % 4]} />
        ))}
      </div>

      <div className="grid min-w-0 gap-2.5">
        <h2 aria-live="polite" className="text-[1.375rem] text-white">
          {typeName}
        </h2>
        <div className="flex flex-wrap gap-1.5 font-semibold text-[#DDEBE2]">
          <span className="rounded-full border border-white/20 bg-white/10 px-3 py-1 backdrop-blur-md">
            <b className="num font-display font-extrabold text-white">{minutes ?? '–'}</b> min
          </span>
          {distance && (
            <span className="rounded-full border border-white/20 bg-white/10 px-3 py-1 backdrop-blur-md">
              <b className="num font-display font-extrabold text-white">{distance}</b> km
            </span>
          )}
          {level !== 'none' && level !== 'unset' && (
            <span className="basis-full px-0.5 text-lg text-(--lv) [font-family:var(--lv-font)] [font-weight:var(--lv-fw)] [letter-spacing:var(--lv-ls)] [text-transform:var(--lv-tt)]">
              {LEVEL_WORD[level]}
            </span>
          )}
        </div>
      </div>

      <div className="col-span-full mt-2 grid gap-2 border-t border-dashed border-on-brand/25 pt-3.5">
        <ol className="grid w-full max-w-[360px] grid-cols-7 gap-1.5" aria-label="This week">
          {days.map((day) => {
            const done = day.sessions.length > 0
            const state = done ? 'session logged' : day.isToday ? 'this session' : 'rest'
            return (
              <li key={day.iso} className="grid justify-items-center gap-1 text-[0.6875rem] font-extrabold text-on-brand-muted">
                <i
                  className={cn(
                    'grid aspect-square w-full max-w-9.5 place-items-center rounded-xl not-italic',
                    done
                      ? 'bg-volt text-brand-ink shadow-[0_3px_0_var(--volt-edge)]'
                      : day.isToday
                        ? 'border-2 border-dashed border-volt bg-volt/10'
                        : 'border-2 border-dashed border-[#5E8D78]',
                  )}
                >
                  {done && <Check className="size-4.5" strokeWidth={3.2} aria-hidden="true" />}
                </i>
                <span aria-hidden="true">{DAY_NAMES[day.weekday][0]}</span>
                <span className="sr-only">
                  {DAY_NAMES[day.weekday]}, {state}
                </span>
              </li>
            )
          })}
        </ol>
        <p className="text-sm text-on-brand-muted">
          Saves as <b className="text-white">session {sessions + 1}</b> this week.
        </p>
      </div>
    </section>
  )
}
