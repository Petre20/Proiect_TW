import { useId, type ReactNode } from 'react'

type Props = { title?: string; label?: string; children: ReactNode }

export function SettingsCard({ title, label, children }: Props) {
  const id = useId()
  return (
    <section
      aria-labelledby={title ? id : undefined}
      aria-label={title ? undefined : label}
      className="grid min-w-0 gap-4 rounded-3xl border-2 border-border bg-card p-5 lg:p-6"
    >
      {title && (
        <h3 id={id} className="text-lg">
          {title}
        </h3>
      )}
      {children}
    </section>
  )
}
