import { useState, type CSSProperties } from 'react'
import '@/components/stickers/stickers.css'
import { NOT_FOUND_ART, type NotFoundArtKey } from '../art'
import '../not-found.css'

const DUST = [
  { cx: 20, cy: 26, r: 5 },
  { cx: 34, cy: 31, r: 3.5 },
  { cx: 74, cy: 28, r: 4.5 },
  { cx: 60, cy: 33, r: 3 },
]

function Art({ name }: { name: NotFoundArtKey }) {
  return (
    <svg
      viewBox="0 0 96 96"
      focusable="false"
      aria-hidden="true"
      className="nf-art"
      // The art strings are constants from the generated art.ts; no user input reaches them.
      dangerouslySetInnerHTML={{ __html: NOT_FOUND_ART[name] }}
    />
  )
}

/** The runner jumps two hurdles and trips on the third. The whole track is a button that plays it again. */
export function TrackScene() {
  const [round, setRound] = useState(0)

  return (
    <button type="button" className="nf-arena" aria-label="Watch the runner trip again" onClick={() => setRound((n) => n + 1)}>
      <span key={round} aria-hidden="true" className="nf-lanes play">
        <span className="nf-cell">
          <span>
            <Art name="hurdle" />
          </span>
        </span>
        <span className="nf-cell">
          <span>
            <Art name="hurdle" />
          </span>
        </span>
        <span className="nf-cell nf-run">
          <span className="nf-runner">
            <Art name="run" />
            <span className="nf-dizzy">
              {[0, 1, 2].map((k) => (
                <span key={k} className="nf-star" style={{ '--k': k } as CSSProperties}>
                  <span className="nf-sx">
                    <span className="nf-sy">
                      <svg viewBox="-9 -9 18 18" focusable="false">
                        <path d="M0 -7Q1.3 -1.3 7 0Q1.3 1.3 0 7Q-1.3 1.3 -7 0Q-1.3 -1.3 0 -7Z" />
                      </svg>
                    </span>
                  </span>
                </span>
              ))}
            </span>
          </span>
        </span>
        <span className="nf-cell">
          <span className="nf-pre">
            <Art name="hurdle" />
          </span>
          <span className="nf-bonk">
            <Art name="bonk" />
          </span>
          <span className="nf-down">
            <Art name="down" />
          </span>
          <svg viewBox="0 0 96 40" focusable="false" className="nf-dust">
            {DUST.map((puff) => (
              <circle key={puff.cx} {...puff} />
            ))}
          </svg>
        </span>
        <span className="nf-cell">
          <span className="nf-ghost">?</span>
        </span>
      </span>
    </button>
  )
}
