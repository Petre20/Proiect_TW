import { useEffect } from 'react'
import { isRouteErrorResponse, Link, useRouteError } from 'react-router'
import { ErrorPanel } from '@/components/ErrorPanel'
import { Logo } from '@/components/brand/Logo'
import { Button } from '@/components/ui/button'

/** A page script that no longer exists: the site was updated while this tab was open. */
function isStaleBundle(error: unknown) {
  const text = error instanceof Error ? error.message : ''
  return /dynamically imported module|importing a module script failed|loading chunk/i.test(text)
}

/** The page shown when something breaks while a route loads or renders. */
export function RouteError() {
  const error = useRouteError()

  useEffect(() => {
    console.error(error)
  }, [error])

  const notFound = isRouteErrorResponse(error) && error.status === 404
  const stale = isStaleBundle(error)

  const copy = notFound
    ? { title: 'Page not found', message: 'That address does not exist.' }
    : stale
      ? { title: 'A new version is ready', message: 'WellTrack was updated while this tab was open. Reload to continue.' }
      : {
          title: 'Something went wrong',
          message: 'The page hit a problem. Your data is safe. Try again, or come back in a little while if it keeps happening.',
        }

  return (
    <main className="grid min-h-dvh content-center justify-items-center gap-6 px-4 py-10">
      <Logo />
      <ErrorPanel
        title={copy.title}
        message={copy.message}
        onRetry={notFound ? undefined : () => window.location.reload()}
        className="w-full max-w-lg"
      >
        <Button asChild variant="outline">
          <Link to="/dashboard">Go to dashboard</Link>
        </Button>
      </ErrorPanel>
    </main>
  )
}
