import { Link } from 'react-router'
import { PagePlaceholder } from '@/components/PagePlaceholder'
import { Button } from '@/components/ui/button'
import { LogoutButton } from '@/features/auth/components/LogoutButton'

export function Component() {
  return (
    <>
      <PagePlaceholder title='More' note='Mobile-only menu for everything not in the bottom tabs.' />
      <div className="mx-auto grid max-w-3xl gap-3 px-6 pb-6 lg:px-10">
        <Button asChild variant="outline" className="w-full">
          <Link to="/settings">Settings</Link>
        </Button>
        <LogoutButton className="w-full" />
      </div>
    </>
  )
}
