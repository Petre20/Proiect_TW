import { useId, type ComponentProps, type ReactNode } from 'react'
import { Link } from 'react-router'
import { cn } from '@/lib/utils'

type Props = {
  title: string
  /** What sits opposite the title: a PanelLink or a short count. */
  aside?: ReactNode
  children: ReactNode
  className?: string
}

/** A titled card for a block of a screen. */
export function Panel({ title, aside, children, className }: Props) {
  const id = useId()
  return (
    <section
      aria-labelledby={id}
      className={cn('min-w-0 rounded-3xl border-2 border-border bg-card p-4 sm:p-5', className)}
    >
      <header className="mb-2 flex items-center justify-between gap-3">
        <h2 id={id} className="text-xl">
          {title}
        </h2>
        {aside}
      </header>
      {children}
    </section>
  )
}

export function PanelLink({ className, ...props }: ComponentProps<typeof Link>) {
  return (
    <Link
      className={cn('shrink-0 font-bold underline decoration-2 underline-offset-4', className)}
      {...props}
    />
  )
}
