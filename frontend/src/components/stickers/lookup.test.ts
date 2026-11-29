import { stickerKeyFor } from './lookup'
import { ACTIVITY_STICKER_KEYS, HABIT_STICKER_KEYS, STICKER_ART } from './sticker-data'

describe('stickerKeyFor', () => {
  it('finds every drawn sticker by its own name', () => {
    for (const key of [...ACTIVITY_STICKER_KEYS, ...HABIT_STICKER_KEYS]) {
      expect(stickerKeyFor(STICKER_ART[key].name)).toBe(key)
    }
  })

  it('ignores case and extra spaces', () => {
    expect(stickerKeyFor('  RUNNING ')).toBe('running')
    expect(stickerKeyFor('meal   prep')).toBe('meal-prep')
  })

  it('understands the common short names', () => {
    expect(stickerKeyFor('run')).toBe('running')
    expect(stickerKeyFor('Bike')).toBe('cycling')
    expect(stickerKeyFor('weights')).toBe('gym')
  })

  it('returns null for a type with no drawing', () => {
    expect(stickerKeyFor('Climbing')).toBeNull()
    expect(stickerKeyFor('')).toBeNull()
  })
})
