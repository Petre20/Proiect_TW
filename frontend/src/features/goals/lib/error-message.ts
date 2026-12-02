import { toApiError } from '@/lib/http'

export function errorMessage(error: unknown): string {
  const apiError = toApiError(error)
  return Object.values(apiError.fieldErrors)[0] ?? apiError.message
}
