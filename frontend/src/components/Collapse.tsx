import type { ReactNode } from 'react'
import { cn } from '@/lib/utils'

type Props = {
  open: boolean
  children: ReactNode
  /** The parent's row gap, so a folded section leaves no empty stripe behind. */
  gap?: string
  className?: string
}

/** Folds a part of a form away without a jump. Closed content cannot be focused or reached by a screen reader. */
export function Collapse({ open, children, gap = '0px', className }: Props) {
  return (
    <div
      aria-hidden={!open || undefined}
      className={cn('grid ease-out', open ? 'grid-rows-[1fr]' : 'invisible grid-rows-[0fr] opacity-0', className)}
      style={{
        marginBottom: open ? 0 : `calc(${gap} * -1)`,
        transitionProperty: 'grid-template-rows, opacity, visibility, margin-bottom',
        transitionDuration: '.3s, .3s, 0s, .3s',
        transitionDelay: open ? '0s' : '0s, 0s, .3s, 0s',
      }}
    >
      <div inert={!open} className="-m-1.5 min-h-0 overflow-hidden p-1.5">
        {children}
      </div>
    </div>
  )
}
