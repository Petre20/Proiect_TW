import { useQuery } from '@tanstack/react-query'
import { Activity, BarChart3, Goal, LayoutDashboard, ListChecks } from 'lucide-react'
import { Link, useLocation, useNavigate } from 'react-router'
import { Logo } from '@/components/brand/Logo'
import { Button } from '@/components/ui/button'
import { meQuery } from '@/features/auth/queries'
import { TrackScene } from './components/TrackScene'
import { suggestRoute } from './lib/suggest'

const SECTIONS = [
  { to: '/dashboard', label: 'Dashboard', icon: LayoutDashboard },
  { to: '/activities', label: 'Activities', icon: Activity },
  { to: '/habits', label: 'Habits', icon: ListChecks },
  { to: '/goals', label: 'Goals', icon: Goal },
  { to: '/statistics', label: 'Statistics', icon: BarChart3 },
]

const PILL =
  'inline-flex min-h-11 items-center gap-2 rounded-[14px] bg-control px-3.5 text-[0.9375rem] font-bold text-foreground shadow-[0_3px_0_var(--control-edge),inset_0_0_0_2px_var(--border)] outline-offset-3 transition-[transform,box-shadow] duration-100 hover:-translate-y-px hover:shadow-[0_4px_0_var(--control-edge),inset_0_0_0_2px_var(--ring)] focus-visible:outline-3 focus-visible:outline-ring active:translate-y-0.5 active:shadow-[inset_0_0_0_2px_var(--border)] [&_svg]:size-5'

type Props = {
  title?: string
  text?: string
}

/** The page for an address that does not exist. It knows whether someone is logged in and offers the way back. */
export function NotFound({
  title = 'This page tripped us up',
  text = 'We could not find that page. It may have moved, or the address has a typo.',
}: Props) {
  const { pathname } = useLocation()
  const navigate = useNavigate()
  const { data: me, isPending } = useQuery(meQuery)
  const suggestion = suggestRoute(pathname)
  const canGoBack = ((window.history.state as { idx?: number } | null)?.idx ?? 0) > 0

  return (
    <div className="flex min-h-dvh flex-col bg-[radial-gradient(60%_38%_at_50%_0%,var(--glow),transparent_70%)] px-5 pt-4 pb-6">
      <header className="mx-auto flex min-h-12 w-full max-w-240 items-center">
        <Link to={me ? '/dashboard' : '/'} aria-label="WellTrack home" className="rounded-xl outline-offset-4 focus-visible:outline-3 focus-visible:outline-ring">
          <Logo size={34} />
        </Link>
      </header>

      <main id="main" className="mx-auto flex w-full max-w-170 flex-1 flex-col items-center justify-center py-6 text-center">
        <TrackScene />
        <div aria-hidden="true" className="nf-bib">
          <span className="nf-brandline">WELLTRACK</span>
          <span className="nf-digits">404</span>
        </div>

        <h1 className="mt-6 max-w-[18ch] text-title">{title}</h1>
        <p className="mt-2.5 max-w-[44ch] text-lg text-muted-foreground text-pretty">{text}</p>

        <p className="mt-5 inline-flex max-w-full items-center gap-2.5 rounded-full border-2 border-dashed border-border bg-muted py-1.5 pr-4 pl-1.5">
          <span className="shrink-0 rounded-full bg-card px-2.5 py-0.5 text-[0.8125rem] font-extrabold text-muted-foreground shadow-[0_2px_0_var(--control-edge)]">
            You tried
          </span>
          <code className="min-w-0 font-sans text-[0.9375rem] font-bold break-all">{pathname}</code>
        </p>

        {suggestion && (
          <p className="mt-4 flex flex-wrap items-center justify-center gap-2.5 font-bold">
            Did you mean
            <Button asChild variant="outline" size="sm">
              <Link to={suggestion.path}>{suggestion.label}</Link>
            </Button>
          </p>
        )}

        <div className={isPending ? 'invisible' : undefined}>
          <div className="mt-6 flex flex-wrap justify-center gap-3 max-[430px]:grid">
            {me ? (
              <>
                <Button asChild>
                  <Link to="/dashboard">Back to dashboard</Link>
                </Button>
                {canGoBack && (
                  <Button variant="outline" onClick={() => void navigate(-1)}>
                    Go back
                  </Button>
                )}
              </>
            ) : (
              <>
                <Button asChild>
                  <Link to="/">Back to home</Link>
                </Button>
                <Button asChild variant="outline">
                  <Link to="/auth">Log in</Link>
                </Button>
              </>
            )}
          </div>

          {me && (
            <nav aria-label="Jump to a section" className="mt-7 flex w-full flex-wrap items-center justify-center gap-2 border-t-2 border-dashed border-border pt-5">
              <span className="basis-full text-[0.8125rem] font-extrabold text-muted-foreground">Or jump to</span>
              {SECTIONS.map(({ to, label, icon: Icon }) => (
                <Link key={to} to={to} className={PILL}>
                  <Icon aria-hidden="true" />
                  {label}
                </Link>
              ))}
            </nav>
          )}
        </div>
      </main>
    </div>
  )
}
