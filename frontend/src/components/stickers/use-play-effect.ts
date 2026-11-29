import { useCallback, useEffect, useRef, useState } from 'react'

/**
 * Plays a sticker's effect on demand. Spread `fxProps` on the element that holds the sticker: it
 * also plays on hover and keyboard focus, and `play()` replays it, for example when a session is marked done.
 */
export function usePlayEffect(ms = 1600) {
  const [go, setGo] = useState(false)
  const timer = useRef<number>(undefined)
  const frame = useRef<number>(undefined)

  const play = useCallback(() => {
    window.clearTimeout(timer.current)
    cancelAnimationFrame(frame.current ?? 0)
    setGo(false)
    frame.current = requestAnimationFrame(() => {
      setGo(true)
      timer.current = window.setTimeout(() => setGo(false), ms)
    })
  }, [ms])

  useEffect(
    () => () => {
      window.clearTimeout(timer.current)
      cancelAnimationFrame(frame.current ?? 0)
    },
    [],
  )

  return { play, fxProps: { 'data-fx': '', 'data-go': go ? '' : undefined } }
}
