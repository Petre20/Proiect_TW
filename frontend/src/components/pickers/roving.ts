import type { KeyboardEvent } from 'react'

/** Arrow keys move focus between the buttons of a grid, so a long grid is one stop for Tab. */
export function moveFocus(event: KeyboardEvent<HTMLElement>, columns: number) {
  const keys = Array.from(event.currentTarget.querySelectorAll<HTMLButtonElement>('button:not(:disabled)'))
  const at = keys.indexOf(document.activeElement as HTMLButtonElement)
  if (at < 0) return
  const next = {
    ArrowLeft: at - 1,
    ArrowRight: at + 1,
    ArrowUp: at - columns,
    ArrowDown: at + columns,
    Home: 0,
    End: keys.length - 1,
  }[event.key]
  if (next === undefined) return
  event.preventDefault()
  keys[Math.min(keys.length - 1, Math.max(0, next))].focus()
}
