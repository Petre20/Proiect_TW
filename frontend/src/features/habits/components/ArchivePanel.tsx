import { Button } from '@/components/ui/button'

export function ArchivePanel({ onArchive }: { onArchive: () => void }) {
  return (
    <div className="flex flex-wrap items-center justify-between gap-4 border-t-2 border-dashed border-border pt-5">
      <div className="min-w-0 max-w-[36ch]">
        <b className="text-label">Archive this habit</b>
        <p className="mt-0.5 text-sm text-muted-foreground">
          It leaves your Habits list, and your history stays. You can bring it back later.
        </p>
      </div>
      <Button type="button" variant="destructive" size="sm" onClick={onArchive}>
        Archive
      </Button>
    </div>
  )
}
