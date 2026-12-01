import { X } from 'lucide-react'
import { Link } from 'react-router'
import { Button } from '@/components/ui/button'

type Props = { title: string; subtitle: string; closeTo: string }

export function FormHeader({ title, subtitle, closeTo }: Props) {
  return (
    <header className="flex items-start justify-between gap-4">
      <div>
        <h1 className="text-title">{title}</h1>
        <p className="mt-1 text-muted-foreground">{subtitle}</p>
      </div>
      <Button asChild variant="outline" size="icon" aria-label="Close">
        <Link to={closeTo}>
          <X strokeWidth={3} />
        </Link>
      </Button>
    </header>
  )
}
