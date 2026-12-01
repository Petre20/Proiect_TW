import { MutationCache, QueryCache, QueryClient } from '@tanstack/react-query'
import { toast } from 'sonner'
import { ApiError, toApiError } from '@/lib/http'

/** Failures no form can explain: the connection or the server, not what the person typed. */
function isOutage(error: ApiError) {
  return error.status === 0 || error.status === 429 || error.status >= 500
}

export function outageMessage(error: ApiError) {
  if (error.status === 0) return error.message
  if (error.status === 429) return 'Too many requests. Wait a moment, then try again.'
  return 'The server had a problem. Try again in a moment.'
}

export const queryClient: QueryClient = new QueryClient({
  defaultOptions: { queries: { staleTime: 30_000, refetchOnWindowFocus: false } },
  queryCache: new QueryCache({
    onError: (error, query) => {
      // A first load shows its own error state. A refresh that fails behind data already on screen would go unnoticed.
      if (query.state.data === undefined) return
      const apiError = toApiError(error)
      if (!isOutage(apiError)) return
      toast.error(`Could not refresh. ${outageMessage(apiError)}`, {
        id: 'refresh-failed',
        action: { label: 'Try again', onClick: () => void queryClient.refetchQueries({ queryKey: query.queryKey }) },
      })
    },
  }),
  mutationCache: new MutationCache({
    onError: (error, _variables, _result, mutation) => {
      if (mutation.meta?.silent) return
      const apiError = toApiError(error)
      if (isOutage(apiError)) toast.error(outageMessage(apiError), { id: 'request-failed' })
    },
  }),
})
