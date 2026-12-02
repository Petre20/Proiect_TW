import { Check } from 'lucide-react'
import { cn } from '@/lib/utils'

type Props = {
  labels: string[]
  current: number
  reached: number
  onGoTo: (step: number) => void
}

export function StepNav({ labels, current, reached, onGoTo }: Props) {
  const progress = (current - 1) / (labels.length - 1)
  return (
    <ol aria-label="Steps" className="relative grid" style={{ gridTemplateColumns: `repeat(${labels.length}, minmax(0, 1fr))` }}>
      <span aria-hidden="true" className="absolute top-[17px] right-[12.5%] left-[12.5%] h-1 rounded bg-border" />
      <span
        aria-hidden="true"
        className="absolute top-[17px] left-[12.5%] h-1 rounded bg-go transition-[width] duration-500 motion-reduce:transition-none"
        style={{ width: `${progress * 75}%` }}
      />
      {labels.map((label, index) => {
        const step = index + 1
        const done = step < current
        const active = step === current
        return (
          <li key={label} className="relative grid justify-items-center">
            <button
              type="button"
              disabled={step > reached}
              aria-current={active ? 'step' : undefined}
              onClick={() => onGoTo(step)}
              className={cn(
                'grid cursor-pointer justify-items-center gap-1.5 rounded-xl text-xs font-extrabold text-muted-foreground outline-offset-4 disabled:cursor-default disabled:opacity-65',
                active && 'text-foreground',
              )}
            >
              <i
                className={cn(
                  'grid size-[38px] place-items-center rounded-[13px] bg-control font-display text-[0.9375rem] font-extrabold not-italic shadow-[0_3px_0_var(--control-edge),inset_0_0_0_2px_var(--border)] transition-colors',
                  active && 'bg-volt text-brand-ink shadow-[0_3px_0_var(--volt-edge),inset_0_0_0_2px_var(--brand-ink)]',
                  done && 'bg-go text-white shadow-[0_3px_0_var(--go-edge)]',
                )}
              >
                {done ? <Check className="size-5" strokeWidth={3.4} aria-hidden="true" /> : step}
              </i>
              <span>{label}</span>
            </button>
          </li>
        )
      })}
    </ol>
  )
}
