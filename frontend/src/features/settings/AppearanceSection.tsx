import { useTheme } from 'next-themes'
import { useId } from 'react'
import { SegmentedControl } from '@/components/SegmentedControl'
import { SectionHeader } from './components/SectionHeader'
import { SettingsCard } from './components/SettingsCard'

const OPTIONS = [
  { value: 'light', label: 'Light' },
  { value: 'dark', label: 'Dark' },
  { value: 'system', label: 'System' },
] as const

type Theme = (typeof OPTIONS)[number]['value']

export function Component() {
  const { theme, setTheme } = useTheme()
  const labelId = useId()
  const current: Theme = theme === 'light' || theme === 'dark' ? theme : 'system'

  return (
    <>
      <SectionHeader title="Appearance" hint="Choose how WellTrack looks." />
      <SettingsCard label="Appearance">
        <div className="grid gap-1.5">
          <span id={labelId} className="text-label font-bold">
            Theme
          </span>
          <SegmentedControl value={current} onChange={setTheme} options={OPTIONS} labelledBy={labelId} />
          <p className="text-sm text-muted-foreground">System follows your device and changes with it.</p>
        </div>
      </SettingsCard>
    </>
  )
}
