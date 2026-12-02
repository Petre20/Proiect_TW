import { TypeSticker } from '@/components/stickers/TypeSticker'
import { cn } from '@/lib/utils'
import { formatDay } from '@/lib/dates'
import { weekTotals, type LaneDay } from '../lib/week'
import type { Activity, ActivityType, PlannedSession } from '../types'

const DAY_NAMES = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
const CHALK =
  'bg-[repeating-linear-gradient(90deg,transparent_0,transparent_calc(100%/7-2px),var(--on-brand-faint)_calc(100%/7-2px),var(--on-brand-faint)_calc(100%/7))]'

type Props = {
  days: LaneDay[]
  types: ActivityType[]
  /** Sessions set for a later day; shown as faded stickers on days with nothing logged. */
  planned?: PlannedSession[]
  /** Sessions the person aims for this week. Without it the bib and the goal line are left out. */
  goal?: number
  /** Replaces the line under the title. */
  note?: string | null
  onOpen?: (activity: Activity) => void
  className?: string
}

function subtitle(sessions: number, goal?: number) {
  if (sessions === 0) return 'Your week is open. The first session clears the first hurdle.'
  if (!goal) return 'Your week so far.'
  if (sessions >= goal) return 'Week cleared. That was a full lap.'
  const left = goal - sessions
  return `${left} more ${left === 1 ? 'session' : 'sessions'} to clear your week.`
}

export function WeekLane({ days, types, planned = [], goal, note, onOpen, className }: Props) {
  const totals = weekTotals(days)
  // bars are scaled to the longest day; an hour is the floor so a short week does not fill the lane
  const longest = Math.max(60, ...days.map((day) => day.minutes))
  const nameOf = (id: number) => types.find((t) => t.id === id)?.name ?? 'Activity'

  return (
    <section
      aria-labelledby="week-lane"
      className={cn(
        'ink-panel grid content-start gap-3.5 rounded-lg p-4.5 sm:px-6 sm:py-5',
        '[--bar-h:5.5rem] [--sk:2.75rem] sm:[--bar-h:7rem] sm:[--sk:3.625rem]',
        className,
      )}
    >
      <div className="flex items-start justify-between gap-4">
        <div>
          <h2 id="week-lane" className="text-[1.375rem]">
            This week
          </h2>
          <p className="mt-1.5 max-w-[30ch] text-label text-on-brand-muted text-pretty">
            {note ?? subtitle(totals.sessions, goal)}
          </p>
        </div>
        {goal ? (
          <div
            role="img"
            aria-label={`${totals.sessions} of ${goal} sessions this week`}
            className="num relative shrink-0 rotate-2 rounded-[10px] bg-on-brand px-2.5 py-1.5 font-display text-xl leading-none font-extrabold text-brand-ink shadow-[0_3px_0_#A9A596] before:absolute before:top-[5px] before:left-[5px] before:size-[5px] before:rounded-full before:bg-[#A9A596] after:absolute after:top-[5px] after:right-[5px] after:size-[5px] after:rounded-full after:bg-[#A9A596]"
          >
            {totals.sessions}/{goal}
          </div>
        ) : null}
      </div>

      <ol
        aria-label="Days of this week"
        className={cn('grid grid-cols-7', CHALK)}
      >
        {days.map((day) => {
          const plan = day.main ? undefined : planned.find((p) => p.activity_date === day.iso)
          const name = DAY_NAMES[day.weekday]
          return (
            <li
              key={day.iso}
              className={cn(
                'relative grid min-w-0 content-start justify-items-center gap-1 pb-2.5',
                day.isToday && 'bg-linear-to-b from-volt/20 to-transparent to-90%',
              )}
            >
              <div className="flex h-(--bar-h) w-full items-end justify-center pt-2.5">
                {day.main && (
                  <span
                    aria-hidden="true"
                    style={{ '--r': day.minutes / longest } as React.CSSProperties}
                    className="h-[max(4px,calc(var(--r)*(var(--bar-h)-0.625rem)))] w-[min(74%,66px)] rounded-t-[11px] bg-linear-to-b from-[#34906B] to-[#1E6A4D] shadow-[inset_0_2px_0_rgb(255_255_255/0.3)]"
                  />
                )}
              </div>
              <div className="grid min-h-(--sk) w-full place-items-center pt-2 pb-1">
                {day.main ? (
                  <Slot
                    label={`${formatDay(day.iso)}, ${nameOf(day.main.activity_type_id)}, ${day.minutes} min. Edit`}
                    onClick={() => onOpen?.(day.main!)}
                  >
                    <TypeSticker
                      typeName={nameOf(day.main.activity_type_id)}
                      className="size-(--sk)"
                    />
                  </Slot>
                ) : plan ? (
                  <Slot
                    label={`${formatDay(day.iso)}, ${nameOf(plan.activity_type_id)} planned`}
                    className="rounded-2xl border-[3px] border-dashed border-volt bg-volt/10"
                  >
                    <TypeSticker
                      typeName={nameOf(plan.activity_type_id)}
                      ghost
                      className="size-[calc(var(--sk)-10px)]"
                    />
                  </Slot>
                ) : (
                  <span
                    role="img"
                    aria-label={`${formatDay(day.iso)}, no session`}
                    className="block size-8 rounded-[10px] border-[3px] border-dashed border-[#5E8D78] sm:size-10"
                  />
                )}
              </div>
              <span
                className={cn(
                  'text-caption font-extrabold text-on-brand-muted',
                  day.isToday && 'text-volt',
                )}
              >
                {day.isToday ? (
                  'Today'
                ) : (
                  <>
                    <span className="hidden sm:inline">{name}</span>
                    <span aria-hidden="true" className="sm:hidden">
                      {name[0]}
                    </span>
                  </>
                )}
              </span>
              <span
                className={cn(
                  'num text-caption font-semibold whitespace-nowrap text-[#DDEBE2]',
                  !day.main && 'text-[#8FB5A1]',
                  day.isToday && 'text-volt',
                )}
              >
                {day.main ? (
                  <>
                    <b className="font-extrabold text-white">{day.minutes}</b>
                    <span className="hidden sm:inline"> min</span>
                  </>
                ) : plan?.start_time ? (
                  plan.start_time.slice(0, 5)
                ) : (
                  'rest'
                )}
              </span>
            </li>
          )
        })}
      </ol>

      {totals.sessions > 0 && (
        <div className="flex flex-wrap gap-x-2 gap-y-1.5 font-semibold text-[#DDEBE2]">
          <Chip value={totals.sessions} label={totals.sessions === 1 ? 'session' : 'sessions'} />
          <Chip value={totals.minutes} label="min" long="active " />
          {totals.km > 0 && <Chip value={totals.km} label="km" />}
        </div>
      )}
    </section>
  )
}

function Slot({
  label,
  onClick,
  className,
  children,
}: {
  label: string
  onClick?: () => void
  className?: string
  children: React.ReactNode
}) {
  return (
    <button
      type="button"
      data-fx=""
      aria-label={label}
      onClick={onClick}
      className={cn(
        'grid size-(--sk) cursor-pointer place-items-center rounded-2xl outline-offset-2 focus-visible:outline-volt',
        className,
      )}
    >
      {children}
    </button>
  )
}

function Chip({ value, label, long }: { value: number; label: string; long?: string }) {
  return (
    <span className="inline-flex items-center gap-1.5 rounded-full border border-white/20 bg-white/10 px-3 py-1 backdrop-blur-md max-sm:px-2.5">
      <b className="num font-display font-extrabold text-white">{value}</b>
      <span>
        {long && <span className="max-sm:hidden">{long}</span>}
        {label}
      </span>
    </span>
  )
}
