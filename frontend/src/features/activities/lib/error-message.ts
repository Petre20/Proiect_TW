import { ApiError } from '@/lib/http'

/** The first thing worth telling the person when a save or delete fails. */
export function errorMessage(error: unknown): string {
  if (!(error instanceof ApiError)) return 'Something went wrong.'
  return Object.values(error.fieldErrors)[0] ?? error.message
}
