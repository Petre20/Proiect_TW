import { toast } from 'sonner'

const OFFLINE = 'offline'

function showOffline() {
  toast.warning('You are offline. Changes will not save until you reconnect.', { id: OFFLINE, duration: Infinity })
}

/** Tells the person when the connection drops and when it returns. Call once at startup. */
export function watchConnection() {
  if (!navigator.onLine) showOffline()
  window.addEventListener('offline', showOffline)
  window.addEventListener('online', () => {
    toast.dismiss(OFFLINE)
    toast.success('Back online.')
  })
}
