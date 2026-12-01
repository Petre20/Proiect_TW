import { TypeSticker } from '@/components/stickers/TypeSticker'
import { cn } from '@/lib/utils'
import type { ActivityType } from '../types'

const CHIP =
  'inline-flex min-h-11.5 shrink-0 cursor-pointer snap-start items-center gap-1.5 rounded-[14px] border-2 border-border bg-control px-4 text-label font-bold text-foreground shadow-[0_3px_0_var(--border)] outline-offset-2 transition-transform hover:-translate-y-px focus-visible:outline-2 focus-visible:outline-ring aria-pressed:border-brand-ink aria-pressed:bg-volt aria-pressed:text-brand-ink aria-pressed:shadow-[0_3px_0_var(--brand-ink)]'

type Props = {
  types: ActivityType[]
  /** The chosen type, or undefined for all of them. */
  value?: number
  onChange: (typeId?: number) => void
  className?: string
}

export function TypeFilter({ types, value, onChange, className }: Props) {
  return (
    <div
      role="group"
      aria-label="Filter by type"
      className={cn(
        '-mx-1 flex snap-x snap-proximity gap-2 overflow-x-auto px-1 pt-1 pb-2.5 scrollbar-none lg:flex-wrap lg:overflow-visible',
        className,
      )}
    >
      <button
        type="button"
        aria-pressed={value === undefined}
        onClick={() => onChange(undefined)}
        className={CHIP}
      >
        All
      </button>
      {types.map((type) => (
        <button
          key={type.id}
          type="button"
          data-fx=""
          aria-pressed={value === type.id}
          onClick={() => onChange(value === type.id ? undefined : type.id)}
          className={cn(CHIP, 'pl-1.5')}
        >
          <TypeSticker typeName={type.name} className="size-8 drop-shadow-[0_2px_0_rgb(15_61_46/0.22)]" />
          {type.name}
        </button>
      ))}
    </div>
  )
}
