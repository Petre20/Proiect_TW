import type { StickerKey } from '@/components/stickers/sticker-data'
import type { ActivityType } from '@/features/activities/types'
import { initialDraft, type Draft } from './draft'

type Preset = {
  name: string
  note: string
  // the activity type it counts; null counts everything
  type: string | null
  sticker: StickerKey | null
  unit: Draft['unit']
  period: Draft['period']
  target: number
}

export const PRESETS: Preset[] = [
  { name: 'Move 150 minutes a week', note: 'Any activity · every week', type: null, sticker: null, unit: 'minutes', period: 'weekly', target: 150 },
  { name: 'Run 20 km a month', note: 'Running · every month', type: 'Running', sticker: 'running', unit: 'km', period: 'monthly', target: 20 },
  { name: 'Yoga twice a week', note: 'Yoga · every week', type: 'Yoga', sticker: 'yoga', unit: 'sessions', period: 'weekly', target: 2 },
]

/** The wizard's starting point: a preset when the link names one, otherwise a blank goal. */
export function startingDraft(index: number | undefined, types: readonly ActivityType[]): Draft {
  const preset = index === undefined ? undefined : PRESETS[index]
  if (!preset) return initialDraft
  const type = preset.type ? types.find((item) => item.name === preset.type) : undefined
  return {
    ...initialDraft,
    sourceKey: type ? `type:${type.id}` : 'any',
    unit: preset.unit,
    period: preset.period,
    target: String(preset.target),
  }
}
