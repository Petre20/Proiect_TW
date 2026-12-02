import { X } from 'lucide-react'
import { useEffect, useRef, useState, type CSSProperties } from 'react'
import { Link, useNavigate } from 'react-router'
import { Button } from '@/components/ui/button'
import { useMediaQuery } from '@/hooks/use-media-query'
import { formatLongDay } from '@/lib/dates'
import { BURST } from '../lib/burst'
import type { ReachedGoal, ReachedState } from '../lib/reached'
import { SourceArt } from './SourceArt'
import { TrophySticker } from './TrophySticker'
import './goals-reached.css'

type Variant = { cheer: string; lead: string; tail: string }

const COPY: Record<1 | 2 | 3, Variant[]> = {
  1: [
    { cheer: 'You rocked it.', lead: 'Your ', tail: ' took it over the line.' },
    { cheer: 'Boom. Done.', lead: 'That ', tail: ' was the push it needed.' },
    { cheer: 'Look at you go.', lead: 'Your ', tail: ' closed it out.' },
  ],
  2: [
    { cheer: 'You rocked it.', lead: 'Your ', tail: ' took both over the line.' },
    { cheer: 'Double trouble.', lead: 'One ', tail: ', two goals gone.' },
    { cheer: 'Two for one.', lead: 'That ', tail: ' cleared both.' },
  ],
  3: [
    { cheer: 'What a session.', lead: 'Your ', tail: ' took all {n} over the line.' },
    { cheer: 'You rocked it.', lead: 'That ', tail: ' cleared all {n} goals.' },
    { cheer: 'Absolute machine.', lead: 'One ', tail: ', {n} goals gone.' },
  ],
}

const FIRST_MS = 1100
const NEXT_MS = 1200

function Ticket({ goal }: { goal: ReachedGoal }) {
  return (
    <li className="gr-tk" style={{ '--from': goal.from } as CSSProperties}>
      <div className="gr-in">
        <div className="gr-art">
          <svg viewBox="0 0 88 88" aria-hidden="true" focusable="false">
            <circle className="rt" cx="44" cy="44" r="40" pathLength="100" />
            <circle className="rf" cx="44" cy="44" r="40" pathLength="100" />
          </svg>
          <span className="gr-stk">
            <SourceArt source={goal.source} className="size-full [--tilt:-4deg]" />
          </span>
          <i className="gr-ok">
            <svg viewBox="0 0 24 24" aria-hidden="true">
              <path d="M20 6 9 17l-5-5" pathLength="1" />
            </svg>
          </i>
        </div>
        <div className="gr-main">
          <h3>{goal.name}</h3>
          <p className="gr-res">
            <b>{goal.value}</b> of {goal.target} {goal.unit}
          </p>
          <p className="gr-next">{goal.next}</p>
        </div>
      </div>
    </li>
  )
}

export function GoalsReached({ goals, what }: ReachedState) {
  const navigate = useNavigate()
  const reduced = useMediaQuery('(prefers-reduced-motion: reduce)')
  const listRef = useRef<HTMLOListElement>(null)
  const [shown, setShown] = useState(0)
  const [date] = useState(() => formatLongDay(new Date()))
  const count = goals.length
  const [say] = useState(() => {
    const variants = COPY[Math.min(count, 3) as 1 | 2 | 3]
    return variants[Math.floor(Math.random() * variants.length)]
  })
  const visible = reduced ? count : shown
  const label = count === 1 ? 'Goal cleared' : `${count} goals cleared`

  // tickets drop in one after another, each waiting for the last one's check to land
  useEffect(() => {
    if (reduced || shown >= count) return
    const timer = window.setTimeout(() => setShown(shown + 1), shown === 0 ? FIRST_MS : NEXT_MS)
    return () => window.clearTimeout(timer)
  }, [reduced, shown, count])

  useEffect(() => {
    if (reduced || shown < 2) return
    listRef.current?.lastElementChild?.scrollIntoView({ block: 'nearest', behavior: 'smooth' })
  }, [reduced, shown])

  useEffect(() => {
    const onKey = (event: KeyboardEvent) => event.key === 'Escape' && navigate('/goals')
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [navigate])

  return (
    <div role="dialog" aria-modal="true" aria-label={label} className="gr-stage">
      <div className="gr-rays" aria-hidden="true" />
      <div className="gr-scroll">
        <div className="gr-col">
          <header className="gr-top">
            <span className="gr-date">{date}</span>
            <Button asChild variant="ink" size="icon" aria-label="Close" className="gr-close">
              <Link to="/goals">
                <X strokeWidth={3} />
              </Link>
            </Button>
          </header>

          <section className="gr-hero">
            <div className="gr-medal" aria-hidden="true">
              <div className="gr-glow" />
              <div className="gr-pulse" />
              <div className="gr-pulse" />
              <div className="gr-trophy">
                <TrophySticker className="size-full overflow-visible" />
              </div>
              <div className="gr-cf">
                {BURST.map((piece, i) => (
                  <i key={i} className={piece.shape} style={piece.style} />
                ))}
              </div>
            </div>
            <h1 className="gr-say" aria-label={label}>
              <span aria-hidden="true" className="w">
                {count === 1 ? 'Goal' : `${count} goals`}
              </span>
              <span aria-hidden="true" className="w go">
                cleared!
              </span>
            </h1>
            <p className="gr-lede">
              <b>{say.cheer}</b>
              <span>
                {say.lead}
                <b>{what}</b>
                {say.tail.replace('{n}', String(count))}
              </span>
            </p>
          </section>

          <ol ref={listRef} className="gr-list" aria-label={count === 1 ? 'Goal reached' : 'Goals reached'}>
            {goals.slice(0, visible).map((goal) => (
              <Ticket key={goal.id} goal={goal} />
            ))}
          </ol>

          <div className="gr-actions">
            <Button asChild size="lg" className="w-full">
              <Link to="/goals" autoFocus>
                See my goals
              </Link>
            </Button>
            <Button asChild variant="ink" className="w-full ring-1 ring-white/15">
              <Link to="/goals/new">Set a new goal</Link>
            </Button>
          </div>
          <p role="status" className="sr-only">
            {label}: {goals.map((goal) => goal.name).join(', ')}
          </p>
        </div>
      </div>
      <div className="gr-flash" aria-hidden="true" />
    </div>
  )
}
