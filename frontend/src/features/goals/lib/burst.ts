import type { CSSProperties } from 'react'

const PIECES = [
  ['#D8F45A', 'sq'],
  ['#FFC23D', 'dot'],
  ['#FF9A4D', 'pl'],
  ['#F7F5EF', 'st'],
  ['#D8F45A', 'bar'],
  ['#FFC23D', 'st'],
  ['#FF9A4D', 'sq'],
  ['#F7F5EF', 'dot'],
  ['#D8F45A', 'pl'],
  ['#FFC23D', 'bar'],
  ['#FF9A4D', 'st'],
  ['#F7F5EF', 'sq'],
]

/** Confetti flying out from the middle of a celebration screen. */
export const BURST = Array.from({ length: PIECES.length * 2 }, (_, k) => {
  const [color, shape] = PIECES[k % PIECES.length]
  const angle = ((-90 + (k * 360) / (PIECES.length * 2) + (k % 2 ? 6 : -5)) * Math.PI) / 180
  const radius = [125, 175, 230][k % 3]
  return {
    shape,
    style: {
      '--c': color,
      '--w': `${[20, 14, 17, 12][k % 4]}px`,
      '--x': `${Math.round(radius * Math.cos(angle))}px`,
      '--y': `${Math.round(radius * Math.sin(angle))}px`,
      '--rot': `${(k % 2 ? -1 : 1) * (60 + k * 17)}deg`,
      '--d': `${(k % 6) * 0.03}s`,
    } as CSSProperties,
  }
})
