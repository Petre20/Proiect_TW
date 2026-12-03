import { Plus } from 'lucide-react'
import { useQuery } from '@tanstack/react-query'
import { NavLink, Outlet, ScrollRestoration, useLocation } from 'react-router'
import { Avatar } from '@/components/Avatar'
import { HurdleTrack } from '@/components/brand/HurdleTrack'
import { Logo } from '@/components/brand/Logo'
import { Sticker } from '@/components/stickers/Sticker'
import type { PageStickerKey } from '@/components/stickers/sticker-data'
import { AuthModal } from '@/features/auth/components/AuthModal'
import { LogoutButton } from '@/features/auth/components/LogoutButton'
import { meQuery } from '@/features/auth/queries'
import { useHideOnScroll } from '@/hooks/use-hide-on-scroll'
import { cn } from '@/lib/utils'

export function RootLayout() {
  return (
    <>
      <Outlet />
      <AuthModal />
      <ScrollRestoration />
    </>
  )
}

type RailItem = { to: string; label: string; sticker: PageStickerKey }

const NAV: RailItem[] = [
  { to: '/dashboard', label: 'Dashboard', sticker: 'dashboard' },
  { to: '/activities', label: 'Activities', sticker: 'activities' },
  { to: '/habits', label: 'Habits', sticker: 'habits' },
  { to: '/goals', label: 'Goals', sticker: 'goals' },
  { to: '/statistics', label: 'Statistics', sticker: 'statistics' },
  { to: '/learn', label: 'Learn', sticker: 'learn' },
  { to: '/import-export', label: 'Import / Export', sticker: 'transfer' },
]
const ADMIN: RailItem[] = [
  { to: '/admin/users', label: 'Users', sticker: 'users' },
  { to: '/admin/articles', label: 'Articles', sticker: 'articles' },
]
const MORE_PAGES = ['/more', '/activities', '/statistics', '/learn', '/import-export', '/settings']

const TABS: ({ to: string; label: string; sticker: PageStickerKey } | null)[] = [
  { to: '/dashboard', label: 'Home', sticker: 'dashboard' },
  { to: '/habits', label: 'Habits', sticker: 'habits' },
  null,
  { to: '/goals', label: 'Goals', sticker: 'goals' },
  { to: '/more', label: 'More', sticker: 'more' },
]

const railLink = ({ isActive }: { isActive: boolean }) =>
  cn(
    'flex min-h-12 items-center gap-3 rounded-2xl px-3.5 font-bold text-on-brand-muted hover:bg-brand-ink-2',
    isActive && 'bg-volt text-brand-ink shadow-[0_4px_0_var(--volt-edge)] hover:bg-volt',
  )

function RailLink({ to, label, sticker }: RailItem) {
  return (
    <NavLink to={to} data-fx className={railLink}>
      <Sticker name={sticker} className="size-7" />
      {label}
    </NavLink>
  )
}

export function AppLayout() {
  const { data: user } = useQuery(meQuery)
  const hideNav = useHideOnScroll()
  const { pathname } = useLocation()
  const inMore = pathname !== '/activities/log' && MORE_PAGES.some((page) => pathname === page || pathname.startsWith(`${page}/`))
  return (
    <div className="min-h-dvh lg:grid lg:grid-cols-[248px_1fr]">
      <aside className="sticky top-0 hidden h-dvh flex-col gap-2 bg-brand-ink p-4 text-on-brand lg:flex" aria-label="Sidebar">
        <Logo onDark className="mb-6 px-2 text-on-brand" />
        {NAV.map((item) => <RailLink key={item.to} {...item} />)}
        <p className="mt-4 px-3.5 text-xs font-bold uppercase tracking-wide text-on-brand-muted/70">Admin</p>
        {ADMIN.map((item) => <RailLink key={item.to} {...item} />)}
        <div className="mt-auto flex items-center justify-between rounded-2xl bg-brand-ink-2 p-3">
          <NavLink to="/settings" className="flex min-w-0 items-center gap-2.5 font-bold">
            <Avatar name={user?.name ?? ''} src={user?.avatar_url ?? null} className="size-9" />
            <span className="truncate">{user?.name ?? 'Settings'}</span>
          </NavLink>
          <LogoutButton showLabel={false} variant="ghost" className="text-on-brand hover:bg-brand-ink" />
        </div>
      </aside>

      <div className="pb-28 lg:pb-0">
        <header className="flex items-center justify-between px-4 pt-4 pb-4 lg:hidden">
          <Logo />
        </header>
        <Outlet />
      </div>

      <nav
        aria-label="Main"
        className={cn(
          'fixed inset-x-2.5 bottom-2.5 z-20 grid grid-cols-5 items-center rounded-[30px] border border-white/15 bg-brand-ink/80 px-1 backdrop-blur-xl transition-transform duration-300 motion-reduce:transition-none lg:hidden',
          hideNav && 'translate-y-[calc(100%+4rem)]',
        )}
      >
        {TABS.map((t, i) =>
          t ? (
            <NavLink
              key={t.to} to={t.to}
              className={({ isActive }) => {
                const active = t.to === '/more' ? inMore : isActive
                return cn('grid min-h-14 justify-items-center gap-0.5 py-2 text-xs font-bold text-on-brand-muted', active && 'text-volt')
              }}
            >
              <Sticker name={t.sticker} className="size-7" />
              {t.label}
            </NavLink>
          ) : (
            <NavLink
              key={i} to="/activities/log" aria-label="Log activity"
              className="keycap -mt-7 grid size-16 place-items-center justify-self-center rounded-[20px] [--edge:var(--volt-edge)] [--fg:var(--brand-ink)] [--fill:var(--volt)]"
            >
              <Plus className="size-7" strokeWidth={3} />
            </NavLink>
          ),
        )}
      </nav>
    </div>
  )
}

export function AuthLayout() {
  return (
    <div className="grid min-h-dvh grid-rows-[auto_1fr] lg:grid-cols-[1.05fr_1fr] lg:grid-rows-none">
      <section className="grid content-start gap-4 rounded-b-[34px] bg-brand-ink px-5 pt-5 pb-24 text-on-brand lg:content-center lg:gap-5 lg:rounded-none lg:px-14 lg:py-12">
        <Logo onDark className="text-on-brand" />
        <p className="mt-4 font-display text-4xl leading-none font-extrabold lg:text-6xl">Clear the week.</p>
        <p className="max-w-[34ch] text-on-brand-muted">
          Log a workout in seconds, tick off today&apos;s habits, and watch your goals move.
        </p>
        <HurdleTrack className="mt-3" />
      </section>
      <main className="-mt-14 px-4 pb-8 lg:mt-0 lg:grid lg:place-items-center lg:p-8">
        <div className="mx-auto w-full max-w-form rounded-3xl border-2 border-border bg-card p-5 shadow-[0_18px_30px_-18px_rgb(15_61_46/0.45)] lg:p-8 lg:shadow-none">
          <Outlet />
        </div>
      </main>
    </div>
  )
}
