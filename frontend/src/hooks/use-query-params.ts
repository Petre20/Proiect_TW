import { useSearchParams } from 'react-router'

type Changes = Record<string, string | number | null | undefined>

function applyChanges(query: URLSearchParams, changes: Changes): URLSearchParams {
  for (const [key, value] of Object.entries(changes)) {
    if (value === null || value === undefined || value === '') query.delete(key)
    else query.set(key, String(value))
  }
  return query
}

/** A path plus its params, for links; an empty value leaves the param out. */
export function withParams(path: string, params: Changes): string {
  const text = applyChanges(new URLSearchParams(), params).toString()
  return text ? `${path}?${text}` : path
}

/** Reads and changes the URL's query string. `update` keeps every param it is not told about. */
export function useQueryParams() {
  const [params, setParams] = useSearchParams()

  return {
    get: (key: string) => params.get(key),
    /** A whole number of 0 or more, or undefined when the param is missing or something else. */
    getInt: (key: string) => {
      const text = params.get(key)
      return text !== null && /^\d+$/.test(text) ? Number(text) : undefined
    },
    /** Sets the given params; null, undefined or an empty string removes one. */
    update: (changes: Changes, options?: { replace?: boolean }) =>
      setParams((current) => applyChanges(new URLSearchParams(current), changes), { replace: options?.replace }),
  }
}
