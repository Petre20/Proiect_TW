import { ChevronRight } from 'lucide-react'
import { Link } from 'react-router'
import { Button } from '@/components/ui/button'
import { withParams } from '@/hooks/use-query-params'
import { PRESETS } from '../lib/presets'
import { SourceArt } from './SourceArt'

export function GoalsEmpty() {
  return (
    <section aria-labelledby="start-title" className="grid gap-4 rounded-3xl border-2 border-border bg-card p-4 sm:p-6">
      <div>
        <h2 id="start-title" className="text-xl">
          Start with one of these
        </h2>
        <p className="mt-1 text-muted-foreground">Tap one to open it in the goal builder, then change anything you like.</p>
      </div>
      <ul className="grid gap-3 sm:grid-cols-[repeat(auto-fit,minmax(16rem,1fr))]">
        {PRESETS.map((preset, i) => (
          <li key={preset.name}>
            <Link
              to={withParams('/goals/new', { preset: i })}
              className="keycap grid grid-cols-[auto_minmax(0,1fr)_auto] items-center gap-3 rounded-2xl border-2 border-border bg-control p-3 [--edge:var(--control-edge)]"
            >
              <SourceArt
                source={{ key: preset.name, kind: preset.type ? 'type' : 'any', id: null, label: preset.type ?? 'Any activity', stickerKey: preset.sticker }}
                className="size-12 [--tilt:-4deg]"
              />
              <span className="min-w-0">
                <b className="block font-display leading-tight font-extrabold tracking-tight wrap-anywhere">{preset.name}</b>
                <small className="mt-0.5 block font-semibold text-muted-foreground">{preset.note}</small>
              </span>
              <ChevronRight aria-hidden="true" className="size-5 text-muted-foreground" />
            </Link>
          </li>
        ))}
      </ul>
      <Button asChild variant="outline" className="justify-self-start">
        <Link to="/goals/new">Build your own</Link>
      </Button>
    </section>
  )
}
