import './intensity-picker.css'

const FACETS = [
  { id: 'B', dx: 0, dy: -1, color: '#000', opacity: 0.34 },
  { id: 'R', dx: -1, dy: 0, color: '#000', opacity: 0.2 },
  { id: 'L', dx: 1, dy: 0, color: '#fff', opacity: 0.5 },
  { id: 'T', dx: 0, dy: 1, color: '#fff', opacity: 0.92 },
]

/**
 * The lettering bevel: a lit strip on the top and left edges of every glyph, a shaded one on the bottom and right.
 * Render it once on any page that shows level lettering.
 */
export function BevelDefs() {
  return (
    <svg className="ip-fdefs" width="0" height="0" aria-hidden="true" focusable="false">
      <defs>
        {[0.9, 1, 1.5].map((depth, i) => (
          <filter key={depth} id={`ip-bv${i + 1}`} x="-6%" y="-12%" width="112%" height="126%" colorInterpolationFilters="sRGB">
            {FACETS.map((f) => (
              <g key={f.id}>
                <feOffset in="SourceAlpha" dx={f.dx * depth} dy={f.dy * depth} result={`o${f.id}`} />
                <feComposite in="SourceAlpha" in2={`o${f.id}`} operator="out" result={`e${f.id}`} />
                <feFlood floodColor={f.color} floodOpacity={f.opacity} />
                <feComposite in2={`e${f.id}`} operator="in" result={`f${f.id}`} />
              </g>
            ))}
            <feMerge>
              <feMergeNode in="SourceGraphic" />
              {FACETS.map((f) => (
                <feMergeNode key={f.id} in={`f${f.id}`} />
              ))}
            </feMerge>
          </filter>
        ))}
      </defs>
    </svg>
  )
}
