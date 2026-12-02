import { useEffect, useState } from 'react'

export function useHideOnScroll(threshold = 10): boolean {
  const [hidden, setHidden] = useState(false)

  useEffect(() => {
    let last = Math.max(window.scrollY, 0)
    const onScroll = () => {
      const y = Math.max(window.scrollY, 0)
      if (y > 0 && Math.abs(y - last) < threshold) return
      setHidden(y > 0 && y > last)
      last = y
    }
    window.addEventListener('scroll', onScroll, { passive: true })
    return () => window.removeEventListener('scroll', onScroll)
  }, [threshold])

  return hidden
}
