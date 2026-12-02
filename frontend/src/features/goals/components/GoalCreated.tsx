import { useEffect, useState, type CSSProperties } from 'react'
import { useNavigate } from 'react-router'
import { usePlayEffect } from '@/components/stickers/use-play-effect'
import type { SourceOption } from '../lib/draft'
import { SourceArt } from './SourceArt'
import './goal-created.css'

const SHOW_MS = 3800
const EXIT_MS = 500

const MESSAGES = [
  { cheer: 'The hardest step is done.', rest: 'You started something. From here it is one session at a time.' },
  { cheer: 'Starting is the hard part.', rest: 'You just did it. Keep that feeling going.' },
  { cheer: 'You showed up for yourself.', rest: 'A goal on paper is already a step ahead of yesterday.' },
  { cheer: 'Small steps add up.', rest: 'You do not need a perfect week. You need the next session.' },
  { cheer: 'That took some nerve.', rest: 'Saying what you want is half of getting it.' },
  { cheer: 'Future you says thanks.', rest: 'They will be glad you started today.' },
  { cheer: 'Look at you, planning ahead.', rest: 'Now the fun part: ticking it off.' },
  { cheer: 'One decision, made.', rest: 'Everything you do from here moves you closer.' },
  { cheer: 'No pressure, just progress.', rest: 'A slow day still counts. Show up and we will keep score.' },
]

// the second line is the big green one, so it has to stay short
const HEADLINES = [
  ["Let's", 'Gooooo!'],
  ['Here we', 'Gooooo!'],
  ['Ready?', 'Goooo!'],
  ['Game', 'Onnn!'],
  ['Locked', 'In!!!'],
  ['You did', 'It!!!'],
  ['Boom!', 'Nailed!'],
  ['Time to', 'Mooove!'],
  ['Oh yeah!', 'Yesss!'],
]

const lastPick = { messages: -1, headlines: -1 }

function pick<T>(items: T[], list: keyof typeof lastPick): T {
  let next = Math.floor(Math.random() * items.length)
  if (next === lastPick[list]) next = (next + 1) % items.length
  lastPick[list] = next
  return items[next]
}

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

const BURST = Array.from({ length: PIECES.length * 2 }, (_, k) => {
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

type Props = {
  source: SourceOption
  name: string
  amount: string
  period: string
}

export function GoalCreated({ source, name, amount, period }: Props) {
  const navigate = useNavigate()
  const { play, fxProps } = usePlayEffect()
  const [leaving, setLeaving] = useState(false)
  const [message] = useState(() => pick(MESSAGES, 'messages'))
  const [headline] = useState(() => pick(HEADLINES, 'headlines'))

  useEffect(() => {
    const timer = window.setTimeout(() => setLeaving(true), SHOW_MS)
    return () => window.clearTimeout(timer)
  }, [])

  useEffect(() => {
    const timer = window.setTimeout(play, 700)
    return () => window.clearTimeout(timer)
  }, [play])

  useEffect(() => {
    if (!leaving) return
    const timer = window.setTimeout(() => navigate('/goals'), EXIT_MS)
    return () => window.clearTimeout(timer)
  }, [leaving, navigate])

  useEffect(() => {
    const onKey = (event: KeyboardEvent) => event.key === 'Escape' && setLeaving(true)
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [])

  let letter = 0

  return (
    <div
      role="dialog"
      aria-modal="true"
      aria-label="Goal created"
      data-leaving={leaving ? '' : undefined}
      onClick={() => setLeaving(true)}
      className="gc-stage"
      style={{ '--gc-dur': `${SHOW_MS}ms` } as CSSProperties}
    >
      <div className="gc-rays" aria-hidden="true" />
      <div className="gc-flash" aria-hidden="true" />
      <div className="gc-col">
        <button type="button" autoFocus className="gc-skip">
          Skip
        </button>

        <div className="gc-mid">
          <div className="gc-medal" aria-hidden="true">
            <div className="gc-plate" />
            <div className="gc-pulse" />
            <div className="gc-pulse" />
            <div {...fxProps} className="gc-sticker">
              <SourceArt source={source} className="size-full drop-shadow-[0_4px_0_rgb(15_61_46/0.3)]" />
            </div>
            <div className="gc-burst">
              {BURST.map((piece, i) => (
                <i key={i} className={piece.shape} style={piece.style} />
              ))}
            </div>
          </div>

          <h1 className="gc-say" aria-label={headline.join(' ')}>
            {headline.map((text, line) => (
              <span key={text} aria-hidden="true" className={line ? 'gc-word go' : 'gc-word'}>
                {[...text].map((char, i, chars) => {
                  const k = letter++
                  const stretched = char !== ' ' && (chars[i - 1] === char || chars[i + 1] === char)
                  return (
                    <span key={k} className={stretched ? 'gc-letter wob' : 'gc-letter'} style={{ '--k': k } as CSSProperties}>
                      {char === ' ' ? '\u00a0' : char}
                    </span>
                  )
                })}
              </span>
            ))}
          </h1>

          <div className="gc-ticket">
            <h2 className="gc-name">{name}</h2>
            <p className="gc-meta">
              <span>
                <b>0</b> of {amount}
              </span>
              <span>{period}</span>
            </p>
          </div>

          <p className="gc-more">
            <b>{message.cheer}</b>
            {message.rest}
          </p>
        </div>

        <div className="gc-timer" aria-hidden="true">
          <i />
        </div>
        <p role="status" className="sr-only">
          Goal created: {name}
        </p>
      </div>
    </div>
  )
}
