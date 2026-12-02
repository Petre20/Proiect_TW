import { Pencil } from 'lucide-react'
import { useEffect, useRef, useState } from 'react'

type Props = {
  value: string
  placeholder: string
  maxLength: number
  onChange: (value: string) => void
  onCommit: () => void
}

export function EditableName({ value, placeholder, maxLength, onChange, onCommit }: Props) {
  const [editing, setEditing] = useState(false)
  const input = useRef<HTMLInputElement>(null)

  useEffect(() => {
    if (editing) input.current?.select()
  }, [editing])

  if (editing) {
    return (
      <input
        ref={input}
        value={value}
        maxLength={maxLength}
        aria-label="Habit name"
        autoComplete="off"
        onChange={(event) => onChange(event.target.value)}
        onBlur={() => {
          setEditing(false)
          onCommit()
        }}
        onKeyDown={(event) => {
          if (event.key === 'Enter') {
            event.preventDefault()
            event.currentTarget.blur()
          }
        }}
        className="w-full rounded-xl border-2 border-volt bg-white/10 px-3 py-1 text-center font-display text-[1.375rem] font-extrabold text-white outline-none"
      />
    )
  }

  return (
    <button
      type="button"
      onClick={() => setEditing(true)}
      aria-label={`Habit name: ${value || placeholder}. Edit`}
      className="group max-w-full cursor-pointer rounded-xl px-2 py-0.5 text-center wrap-anywhere outline-offset-2 hover:bg-white/10"
    >
      {value.trim() || placeholder}
      <Pencil aria-hidden="true" className="ml-2 inline size-4 align-baseline opacity-60 group-hover:opacity-100" />
    </button>
  )
}
