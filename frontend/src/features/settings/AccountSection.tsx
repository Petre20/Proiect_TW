import { useQuery } from '@tanstack/react-query'
import { LogoutButton } from '@/features/auth/components/LogoutButton'
import { meQuery } from '@/features/auth/queries'
import { SectionHeader } from './components/SectionHeader'
import { SettingsCard } from './components/SettingsCard'

export function Component() {
  const { data: user } = useQuery(meQuery)
  if (!user) return null

  return (
    <>
      <SectionHeader title="Account" hint="Your email and signing out." />
      <SettingsCard title="Email">
        <div className="grid gap-1">
          <p className="font-bold wrap-anywhere">{user.email}</p>
          <p className="text-sm text-muted-foreground">Your email can’t be changed yet.</p>
        </div>
      </SettingsCard>
      <SettingsCard title="Session">
        <LogoutButton variant="destructive" className="w-full" />
      </SettingsCard>
    </>
  )
}
