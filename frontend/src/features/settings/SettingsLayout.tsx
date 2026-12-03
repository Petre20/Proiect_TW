import { ChevronRight } from 'lucide-react'
import { NavLink, Outlet, useMatch } from 'react-router'
import { PageSticker } from '@/components/stickers/PageSticker'
import { cn } from '@/lib/utils'
import type { SettingsArtKey } from './art'
import { SectionSticker } from './components/SectionSticker'

const SECTIONS: { to: string; label: string; hint: string; art: SettingsArtKey; tilt: string }[] = [
  { to: 'profile', label: 'Profile', hint: 'Your photo and name', art: 'profile', tilt: '-4deg' },
  { to: 'appearance', label: 'Appearance', hint: 'Light, dark or follow your device', art: 'appearance', tilt: '3deg' },
  { to: 'account', label: 'Account', hint: 'Your email and signing out', art: 'account', tilt: '-3deg' },
]

export function Component() {
  const atIndex = useMatch({ path: '/settings', end: true }) !== null

  return (
    <main className="mx-auto grid max-w-5xl content-start gap-4 px-gutter py-6 lg:grid-cols-[minmax(16rem,20rem)_minmax(0,1fr)] lg:items-start lg:gap-10 lg:py-10">
      <div className={cn('grid min-w-0 content-start gap-4 lg:sticky lg:top-7', !atIndex && 'max-lg:hidden')}>
        <header className="flex min-w-0 items-center gap-3.5">
          <PageSticker name="settings" className="sm:size-14" />
          <div className="min-w-0">
            <h1 className="text-title">Settings</h1>
            
          </div>
        </header>

        <nav aria-label="Settings sections" className="grid gap-3">
          {SECTIONS.map(({ to, label, hint, art, tilt }, i) => (
            <NavLink
              key={to}
              to={to}
              data-fx
              className={({ isActive }) =>
                cn(
                  'grid min-h-19 grid-cols-[auto_minmax(0,1fr)_auto] items-center gap-3.5 rounded-[20px] border-2 border-border bg-control px-3.5 py-2.5 text-foreground shadow-[0_4px_0_var(--control-edge)] transition-[transform,box-shadow] hover:-translate-y-0.5 hover:shadow-[0_6px_0_var(--control-edge)] active:translate-y-0.75 active:shadow-[0_1px_0_var(--control-edge)] motion-reduce:transition-none',
                  (isActive || (atIndex && i === 0)) &&
                    'lg:-translate-y-px lg:border-brand-ink lg:bg-muted lg:shadow-[0_4px_0_var(--brand-ink)] dark:lg:border-volt dark:lg:shadow-[0_4px_0_var(--volt-edge)]',
                )
              }
            >
              <SectionSticker name={art} className="size-12" style={{ '--tilt': tilt } as React.CSSProperties} />
              <span className="min-w-0">
                <b className="block truncate font-display text-base font-extrabold">{label}</b>
                <small className="block truncate text-sm font-semibold text-muted-foreground">{hint}</small>
              </span>
              <ChevronRight className="size-5 text-muted-foreground" aria-hidden />
            </NavLink>
          ))}
        </nav>
      </div>

      <div className={cn('grid min-w-0 max-w-160 content-start gap-4', atIndex && 'max-lg:hidden')}>
        <Outlet />
      </div>
    </main>
  )
}
