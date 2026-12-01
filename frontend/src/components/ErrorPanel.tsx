import type { ReactNode } from 'react'
import { Sticker } from '@/components/stickers/Sticker'
import { Button } from '@/components/ui/button'
import { cn } from '@/lib/utils'

type Props = {
  title: string
  message: string
  /** Shows a Try again button. */
  onRetry?: () => void
  retrying?: boolean
  /** More actions next to Try again, such as a link home. */
  children?: ReactNode
  className?: string
}

/** A failure in the middle of the page, with a way to try again. */
export function ErrorPanel({ title, message, onRetry, retrying, children, className }: Props) {
  return (
    <div
      role="alert"
      className={cn(
        'grid justify-items-center gap-3 rounded-3xl border-2 border-destructive-line bg-destructive-soft px-5 py-8 text-center',
        className,
      )}
    >
      <Sticker name="running" ghost className="size-16" />
      <h2 className="text-xl text-destructive-text">{title}</h2>
      <p className="max-w-[42ch] font-semibold text-destructive-text text-pretty">{message}</p>
      {(onRetry || children) && (
        <div className="mt-1 flex flex-wrap justify-center gap-2.5">
          {onRetry && (
            <Button onClick={onRetry} disabled={retrying}>
              {retrying ? 'Trying…' : 'Try again'}
            </Button>
          )}
          {children}
        </div>
      )}
    </div>
  )
}
