import { useEffect, useId, useRef } from 'react'
import { cn } from '@/lib/utils'
import type { Intensity } from '../types'
import { BevelDefs } from './BevelDefs'
import './intensity-picker.css'

const LEVELS: { value: Intensity; n: number; name: string }[] = [
  { value: 'light', n: 1, name: 'Light' },
  { value: 'moderate', n: 2, name: 'Moderate' },
  { value: 'hard', n: 3, name: 'Hard' },
]

const BOLT = 'M7.4 1.2 2 9.1h3.5L4.6 14.8 10 6.9H6.5z'
const SVG_NS = 'http://www.w3.org/2000/svg'

function Bolt() {
  return (
    <svg className="ip-bolt" viewBox="0 0 12 17" aria-hidden="true" focusable="false">
      {[4, 3, 2, 1].map((i) => (
        <path key={i} className={`ip-bx ip-b${i}`} d={BOLT} transform={`translate(${0.3 * i} ${0.3 * i})`} />
      ))}
      <path className="ip-bf" d={BOLT} />
      <path className="ip-bh" d="M7.4 1.2 2 9.1h3.5l1-2.2z" />
      <path className="ip-bs" d="M5.5 9.1 4.6 14.8 10 6.9H6.5z" />
      <path className="ip-bg" d="M6.5 2.9 3.9 7" />
    </svg>
  )
}

function put(parent: Element, el: Element, ms: number) {
  parent.appendChild(el)
  window.setTimeout(() => el.remove(), ms)
}

/** An electric arc from the old stop to the new one, a spark burst on arrival, and a jolt of the knob. */
function fire(root: HTMLElement, from: number | null, to: number) {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return
  const track = root.querySelector<HTMLElement>('.ip-track')
  const arc = root.querySelector('.ip-arc')
  const burst = root.querySelector('.ip-burst')
  const stops = root.querySelectorAll<HTMLElement>('.ip-stop')
  if (!track || !arc || !burst) return

  const box = track.getBoundingClientRect()
  const y = box.height / 2
  const mid = (n: number) => {
    const r = stops[n - 1].getBoundingClientRect()
    return r.left - box.left + r.width / 2
  }
  const x2 = mid(to)

  if (from !== null) {
    const x1 = mid(from)
    for (let k = 0; k < to; k++) {
      const steps = Math.max(8, Math.round(Math.abs(x2 - x1) / 12))
      let d = ''
      for (let i = 0; i <= steps; i++) {
        const x = x1 + ((x2 - x1) * i) / steps
        const jitter = i === 0 || i === steps ? 0 : (Math.random() - 0.5) * box.height * 0.58
        d += `${i ? 'L' : 'M'}${x.toFixed(1)} ${(y + jitter).toFixed(1)}`
      }
      for (const kind of ['glow', 'core']) {
        const path = document.createElementNS(SVG_NS, 'path')
        path.setAttribute('d', d)
        path.setAttribute('pathLength', '1')
        path.setAttribute('class', `ip-bz ${kind}`)
        ;(path as SVGElement).style.animationDelay = `${k * 70}ms`
        put(arc, path, 900)
      }
    }
  }

  const ring = document.createElement('i')
  ring.className = 'ip-shock'
  ring.style.cssText = `left:${x2}px;top:${y}px`
  put(burst, ring, 700)
  const sparks = 4 + to * 3
  for (let s = 0; s < sparks; s++) {
    const spark = document.createElement('i')
    spark.className = 'ip-sp'
    const angle = Math.round((s * 360) / sparks + Math.random() * 24)
    const distance = Math.round(24 + Math.random() * (12 + to * 9))
    spark.style.cssText = `left:${x2}px;top:${y}px;--a:${angle}deg;--d:${distance}px`
    put(burst, spark, 700)
  }
  root.classList.remove('zap')
  void root.offsetWidth
  root.classList.add('zap')
  window.setTimeout(() => root.classList.remove('zap'), 800)
}

type Props = {
  value: Intensity | null
  onChange: (value: Intensity | null) => void
  /** Id of the element that names the control. */
  labelledBy?: string
  /** Shows a way back to "not set", for forms where intensity is optional. */
  allowClear?: boolean
  className?: string
}

export function IntensityPicker({ value, onChange, labelledBy, allowClear, className }: Props) {
  const name = useId()
  const root = useRef<HTMLDivElement>(null)
  const previous = useRef<Intensity | null>(value)

  useEffect(() => {
    const was = previous.current
    previous.current = value
    if (value === null || was === value || !root.current) return
    const index = (level: Intensity | null) => LEVELS.find((l) => l.value === level)?.n ?? null
    fire(root.current, index(was), index(value) as number)
  }, [value])

  return (
    <div ref={root} data-level={value ?? 'unset'} className={cn('ip lv-scope', className)}>
      <BevelDefs />
      <div role="radiogroup" aria-labelledby={labelledBy} className="ip-track">
        <span className="ip-knob" aria-hidden="true" />
        {LEVELS.map((level) => (
          <label key={level.value} className="ip-stop" data-n={level.n}>
            <input
              type="radio"
              name={name}
              value={level.value}
              checked={value === level.value}
              onChange={() => onChange(level.value)}
            />
            <span className="ip-bolts" aria-hidden="true">
              {Array.from({ length: level.n }, (_, i) => (
                <Bolt key={i} />
              ))}
            </span>
            <span className="ip-nm" data-t={level.name}>
              {level.name}
            </span>
          </label>
        ))}
        <svg className="ip-arc" aria-hidden="true" focusable="false" />
        <span className="ip-burst" aria-hidden="true" />
      </div>
      {allowClear && value !== null && (
        <button
          type="button"
          onClick={() => onChange(null)}
          className="mt-2 cursor-pointer text-sm font-bold text-muted-foreground underline underline-offset-4 hover:text-foreground"
        >
          Clear
        </button>
      )}
    </div>
  )
}
