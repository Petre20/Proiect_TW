import type { QueryClient, QueryKey } from '@tanstack/react-query'

/** Applies the change to the cached data at once and returns a function that puts the old data back. */
export async function optimistic<T>(
  queryClient: QueryClient,
  queryKey: QueryKey,
  update: (data: T | undefined) => T | undefined,
) {
  await queryClient.cancelQueries({ queryKey })
  const previous = queryClient.getQueryData<T>(queryKey)
  queryClient.setQueryData<T>(queryKey, update)
  return () => queryClient.setQueryData<T>(queryKey, previous)
}
