export type KnownRoute = { path: string; label: string }

export const KNOWN_ROUTES: KnownRoute[] = [
  { path: '/dashboard', label: 'Dashboard' },
  { path: '/activities', label: 'Activities' },
  { path: '/activities/log', label: 'Log activity' },
  { path: '/habits', label: 'Habits' },
  { path: '/habits/new', label: 'New habit' },
  { path: '/goals', label: 'Goals' },
  { path: '/statistics', label: 'Statistics' },
  { path: '/learn', label: 'Learn' },
  { path: '/import-export', label: 'Import / Export' },
  { path: '/settings', label: 'Settings' },
  { path: '/more', label: 'More' },
]

/** The number of single-character edits between two strings. */
function distance(a: string, b: string): number {
  let previous = Array.from({ length: b.length + 1 }, (_, i) => i)
  for (let i = 1; i <= a.length; i++) {
    const row = [i]
    for (let j = 1; j <= b.length; j++) {
      const cost = a[i - 1] === b[j - 1] ? 0 : 1
      row[j] = Math.min(previous[j] + 1, row[j - 1] + 1, previous[j - 1] + cost)
    }
    previous = row
  }
  return previous[b.length]
}

/** The known page a mistyped address most likely meant, or null when nothing is close. */
export function suggestRoute(pathname: string, routes: KnownRoute[] = KNOWN_ROUTES): KnownRoute | null {
  const typed = pathname.toLowerCase().replace(/\/+$/, '')
  if (typed.length < 2) return null
  let best: { route: KnownRoute; cost: number } | null = null
  for (const route of routes) {
    const cost = distance(typed, route.path)
    const allowed = Math.max(1, Math.floor(route.path.length / 5))
    if (cost <= allowed && (!best || cost < best.cost)) best = { route, cost }
  }
  return best?.route ?? null
}
