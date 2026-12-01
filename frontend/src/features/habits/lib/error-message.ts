import { toApiError } from '@/lib/http'

/** The first thing worth telling the person when a request fails. */
export function errorMessage(error: unknown): string {
  const apiError = toApiError(error)
  return Object.values(apiError.fieldErrors)[0] ?? apiError.message
}
