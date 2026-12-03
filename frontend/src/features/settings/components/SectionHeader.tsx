import { ChevronLeft } from 'lucide-react'
import { Link } from 'react-router'

export function SectionHeader({ title, hint }: { title: string; hint: string }) {
  return (
    <header className="grid gap-0.5">
      <Link
        to="/settings"
        className="-ml-1.5 inline-flex min-h-11 w-fit items-center gap-0.5 rounded-xl pr-2.5 pl-1 font-extrabold text-muted-foreground hover:bg-muted hover:text-foreground lg:hidden"
      >
        <ChevronLeft className="size-5" aria-hidden />
        Settings
      </Link>
      <h2 className="text-2xl">{title}</h2>
      <p className="text-muted-foreground">{hint}</p>
    </header>
  )
}
