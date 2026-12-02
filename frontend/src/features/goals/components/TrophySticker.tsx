const HANDLES = ['M28 26H22Q16 26 16 33Q16 46 31 50', 'M68 26H74Q80 26 80 33Q80 46 65 50']
const STEM = 'M42 60H54V73H42Z'
const BASE = 'M30 72H66Q70 72 70 76V81Q70 85 66 85H30Q26 85 26 81V76Q26 72 30 72Z'
const BOWL = 'M25 16H71V40Q71 62 48 62Q25 62 25 40Z'
const RIM = 'M22 11H74Q77 11 77 14V18Q77 21 74 21H22Q19 21 19 18V14Q19 11 22 11Z'
const STAR = 'M52 25Q54.16 34.84 64 37Q54.16 39.16 52 49Q49.84 39.16 40 37Q49.84 34.84 52 25Z'

const INK = '#0F3D2E'

export function TrophySticker({ className }: { className?: string }) {
  const round = { strokeLinecap: 'round', strokeLinejoin: 'round' } as const
  return (
    <svg viewBox="0 0 96 96" aria-hidden="true" focusable="false" className={className}>
      {HANDLES.map((d) => (
        <path key={d} d={d} fill="none" stroke="#fff" strokeWidth="18" {...round} />
      ))}
      {[STEM, BASE, BOWL, RIM].map((d) => (
        <path key={d} d={d} fill="#fff" stroke="#fff" strokeWidth="12.5" strokeLinejoin="round" />
      ))}
      <path d={STAR} fill="#fff" stroke="#fff" strokeWidth="11.6" strokeLinejoin="round" />

      {HANDLES.map((d) => (
        <g key={d} fill="none" {...round}>
          <path d={d} stroke={INK} strokeWidth="9" />
          <path d={d} stroke="#E39A12" strokeWidth="5.5" />
        </g>
      ))}
      <path d={STEM} fill="#E39A12" stroke={INK} strokeWidth="3.5" strokeLinejoin="round" />
      <path d={BASE} fill="#15803D" stroke={INK} strokeWidth="3.5" strokeLinejoin="round" />
      <path d="M38 78.5H58" fill="none" stroke="#FFF4DE" strokeWidth="2.8" {...round} />
      <path d={BOWL} fill="#FFC23D" stroke={INK} strokeWidth="3.5" strokeLinejoin="round" />
      <path d={RIM} fill="#FFD35E" stroke={INK} strokeWidth="3.5" strokeLinejoin="round" />
      <path d="M32 27Q31 38 36 48" fill="none" stroke="#fff" strokeWidth="3.4" opacity="0.7" {...round} />
      <path d={STAR} fill="#D8F45A" stroke={INK} strokeWidth="2.6" strokeLinejoin="round" />
    </svg>
  )
}
