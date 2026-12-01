import { ChevronLeft, ChevronRight } from 'lucide-react'
import { Button } from '@/components/ui/button'

type Props = {
  /** "This week", or the dates of another week. */
  title: string
  /** The dates, shown under the title while it reads "This week". */
  dates?: string
  canGoBack: boolean
  canGoForward: boolean
  onBack: () => void
  onForward: () => void
}

export function WeekNav({ title, dates, canGoBack, canGoForward, onBack, onForward }: Props) {
  return (
    <nav aria-label="Week" className="flex items-center justify-between gap-3">
      <Button
        variant="outline"
        size="icon-sm"
        aria-label="Previous week"
        disabled={!canGoBack}
        onClick={onBack}
      >
        <ChevronLeft strokeWidth={3} />
      </Button>
      <div className="grid text-center leading-tight" aria-live="polite">
        <b className="font-display text-lg font-extrabold tracking-tight">{title}</b>
        {dates && <span className="text-sm font-semibold text-muted-foreground">{dates}</span>}
      </div>
      <Button
        variant="outline"
        size="icon-sm"
        aria-label="Next week"
        disabled={!canGoForward}
        onClick={onForward}
      >
        <ChevronRight strokeWidth={3} />
      </Button>
    </nav>
  )
}
