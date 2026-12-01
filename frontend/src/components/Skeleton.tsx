import { cn } from '@/lib/utils'

/** A pulsing block standing where content is still loading. */
export function Skeleton({ className }: { className?: string }) {
  return <div aria-hidden="true" className={cn('animate-pulse rounded-2xl bg-muted', className)} />
}
