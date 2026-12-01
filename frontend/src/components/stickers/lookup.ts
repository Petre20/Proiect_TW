import { STICKER_ART, type StickerKey } from './sticker-data'

const normalize = (name: string) => name.trim().toLowerCase().replace(/\s+/g, ' ')

const BY_NAME = new Map<string, StickerKey>(
  (Object.keys(STICKER_ART) as StickerKey[]).map((key) => [normalize(STICKER_ART[key].name), key]),
)

const ALIASES: Record<string, StickerKey> = {
  run: 'running',
  jog: 'running',
  jogging: 'running',
  bike: 'cycling',
  biking: 'cycling',
  cycle: 'cycling',
  swim: 'swimming',
  walk: 'walking',
  weights: 'gym',
  lifting: 'gym',
  meditate: 'meditation',
  read: 'reading',
}

/** The sticker drawn for a type or habit name, or null when there is none. */
export function stickerKeyFor(name: string): StickerKey | null {
  const key = normalize(name)
  return BY_NAME.get(key) ?? ALIASES[key] ?? null
}
