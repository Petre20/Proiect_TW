import { stickerKeyFor } from '@/components/stickers/lookup'
import { STICKER_ART, type StickerKey } from '@/components/stickers/sticker-data'
import type { ActivityType } from '../types'

export type TypeFields = {
  distance: boolean
  intensity: boolean
  notesHint: string
}

const FALLBACK: TypeFields = { distance: true, intensity: true, notesHint: 'How did it feel?' }

/** Which fields each type asks for. Reading and meditation have no effort to rate and no distance. */
const FIELDS: Partial<Record<StickerKey, TypeFields>> = {
  running: FALLBACK,
  cycling: { distance: true, intensity: true, notesHint: 'Route, weather, how the legs felt' },
  swimming: { distance: true, intensity: true, notesHint: 'Pool or open water, drills, how it went' },
  yoga: { distance: false, intensity: true, notesHint: 'Which flow, how your body felt' },
  gym: { distance: false, intensity: true, notesHint: 'Lifts, sets, anything to beat next time' },
  walking: { distance: true, intensity: true, notesHint: 'Where you went, who with' },
  reading: { distance: false, intensity: false, notesHint: 'What you read, a line worth keeping' },
  meditation: { distance: false, intensity: false, notesHint: 'How your mind felt before and after' },
}

/** The types every account gets, in the order they are shown. */
export const DEFAULT_TYPE_KEYS: StickerKey[] = [
  'running',
  'cycling',
  'swimming',
  'yoga',
  'gym',
  'walking',
  'reading',
  'meditation',
]
export const DEFAULT_TYPE_NAMES = DEFAULT_TYPE_KEYS.map((key) => STICKER_ART[key].name)

export function fieldsFor(typeName: string): TypeFields {
  const key = stickerKeyFor(typeName)
  return (key && FIELDS[key]) || FALLBACK
}

/** The API sorts by name; people expect the drawn types in a fixed order, then anything else A to Z. */
export function sortTypes(types: ActivityType[]): ActivityType[] {
  const rank = (type: ActivityType) => {
    const key = stickerKeyFor(type.name)
    const index = key ? DEFAULT_TYPE_KEYS.indexOf(key) : -1
    return index === -1 ? DEFAULT_TYPE_KEYS.length : index
  }
  return [...types].sort((a, b) => rank(a) - rank(b) || a.name.localeCompare(b.name))
}
