import type { CSSProperties, ReactNode } from 'react'
import { TypeSticker } from '@/components/stickers/TypeSticker'
import { formatDay } from '@/lib/dates'
import { cn } from '@/lib/utils'
import type { HistoryGroup } from '../lib/history'
import type { Activity, ActivityType } from '../types'
import { IntensityBars } from './IntensityBars'

const TILTS = [-3, 2.5, -2, 3]

/** Wide screens line the columns up across every row; phones stack each row into a small card. */
const SUBGRID = 'md:col-span-full md:grid-cols-subgrid'
const COLUMNS =
  'md:max-[1099px]:grid-cols-[2.75rem_auto_auto_auto_auto_auto_2.75rem] min-[1100px]:grid-cols-[2.75rem_auto_auto_auto_auto_auto_minmax(0,1fr)_2.75rem]'
const PHONE_ROW = 'grid-cols-[3.125rem_auto_auto_auto_minmax(0,1fr)_1.75rem]'
const RESET = 'md:col-auto md:row-auto md:row-span-1'

type Props = {
  groups: HistoryGroup[]
  types: ActivityType[]
  onOpen: (activity: Activity) => void
  className?: string
}

function km(value: string | null) {
  return value === null ? null : `${Number(value)} km`
}

function Dash({ why }: { why: string }) {
  return (
    <>
      <span aria-hidden="true">–</span>
      <span className="sr-only">{why}</span>
    </>
  )
}

function Head({ children, className }: { children: ReactNode; className?: string }) {
  return (
    <div
      role="columnheader"
      className={cn(
        'px-3 py-2 text-caption font-bold whitespace-nowrap text-muted-foreground',
        className,
      )}
    >
      {children}
    </div>
  )
}

export function HistoryTable({ groups, types, onOpen, className }: Props) {
  const nameOf = (id: number) => types.find((t) => t.id === id)?.name ?? 'Activity'

  return (
    <div role="table" aria-label="Logged sessions" className={cn('grid', COLUMNS, className)}>
      <div
        role="row"
        className={cn('sr-only md:not-sr-only md:grid md:border-b-2 md:border-border', SUBGRID)}
      >
        <Head className="md:col-span-2">Type</Head>
        <Head>Date</Head>
        <Head>Duration</Head>
        <Head>Distance</Head>
        <Head>Intensity</Head>
        <Head className="hidden min-[1100px]:block">Notes</Head>
        <Head className="sr-only">Edit</Head>
      </div>

      {groups.map((group) => (
        <div key={group.label} role="rowgroup" className={cn('grid', SUBGRID)}>
          <div role="row" className="md:col-span-full">
            <div
              role="rowheader"
              className="flex items-center gap-3 px-1 pt-5 pb-1.5 font-display text-label font-extrabold tracking-tight after:flex-1 after:border-t-2 after:border-dashed after:border-border md:px-3"
            >
              {group.label}
            </div>
          </div>

          {group.items.map((activity) => {
            const name = nameOf(activity.activity_type_id)
            const day = formatDay(activity.activity_date)
            const tilt = TILTS[activity.id % TILTS.length]
            const distance = km(activity.distance_km)
            return (
              <div
                key={activity.id}
                role="row"
                data-fx=""
                onClick={() => onOpen(activity)}
                style={{ '--tilt': `${tilt}deg` } as CSSProperties}
                className={cn(
                  'group relative grid cursor-pointer items-center gap-x-2 gap-y-0.5 border-b-2 border-muted py-2.5 last:border-b-0 md:gap-x-4 md:rounded-2xl md:border-b-0 md:py-2 md:transition-colors md:hover:bg-muted',
                  PHONE_ROW,
                  SUBGRID,
                )}
              >
                <div
                  aria-hidden="true"
                  className={cn(
                    'row-span-3 row-start-1 grid place-items-center md:pr-1 md:pl-1',
                    RESET,
                  )}
                >
                  <TypeSticker typeName={name} className="size-11.5 md:size-11" />
                </div>
                <div role="cell" className={cn('col-[2/5] row-1 font-extrabold', RESET)}>
                  {name}
                </div>
                <div
                  role="cell"
                  className={cn(
                    'col-5 row-1 justify-self-end text-sm font-semibold text-muted-foreground md:grid md:justify-self-start md:text-base md:leading-tight md:text-foreground',
                    RESET,
                  )}
                >
                  <span className="font-bold">{day}</span>
                  {activity.start_time && (
                    <span className="hidden num text-caption text-muted-foreground md:block">
                      {activity.start_time.slice(0, 5)}
                    </span>
                  )}
                </div>
                <div
                  role="cell"
                  className={cn(
                    'num col-2 row-2 text-sm font-semibold text-muted-foreground md:text-base md:text-foreground',
                    RESET,
                  )}
                >
                  {activity.duration_minutes ? (
                    `${activity.duration_minutes} min`
                  ) : (
                    <Dash why="no duration" />
                  )}
                </div>
                <div
                  role="cell"
                  className={cn(
                    'num col-3 row-2 text-sm font-semibold text-muted-foreground before:mr-1.5 before:content-["·"] md:text-base md:before:hidden',
                    !distance && 'max-md:hidden md:text-muted-foreground',
                    RESET,
                  )}
                >
                  {distance ?? <Dash why="no distance" />}
                </div>
                <div
                  role="cell"
                  className={cn(
                    'col-4 row-2 text-sm text-muted-foreground before:mr-1.5 before:content-["·"] md:text-base md:text-foreground md:before:hidden',
                    !activity.intensity && 'max-md:hidden md:text-muted-foreground',
                    RESET,
                  )}
                >
                  {activity.intensity ? (
                    <IntensityBars level={activity.intensity} compact />
                  ) : (
                    <Dash why="no intensity" />
                  )}
                </div>
                <div
                  role="cell"
                  className={cn(
                    'col-[2/6] row-3 min-w-0 truncate text-sm text-muted-foreground md:max-[1099px]:hidden md:text-base',
                    !activity.notes && 'max-md:hidden',
                    RESET,
                  )}
                >
                  {activity.notes ?? <Dash why="no notes" />}
                </div>
                <div
                  role="cell"
                  className={cn('col-6 row-[1/4] justify-self-end md:justify-self-center', RESET)}
                >
                  <button
                    type="button"
                    aria-label={`Edit ${name} on ${day}`}
                    onClick={(event) => {
                      event.stopPropagation()
                      onOpen(activity)
                    }}
                    className="grid size-7 cursor-pointer place-items-center rounded-xl text-muted-foreground outline-offset-2 hover:bg-control hover:text-foreground focus-visible:outline-2 focus-visible:outline-ring group-hover:text-foreground md:size-11"
                  >
                    <svg
                      viewBox="0 0 24 24"
                      aria-hidden="true"
                      className="size-5 fill-none stroke-current stroke-[2.8] [stroke-linecap:round] [stroke-linejoin:round]"
                    >
                      <path d="m9 6 6 6-6 6" />
                    </svg>
                  </button>
                </div>
              </div>
            )
          })}
        </div>
      ))}
    </div>
  )
}
