import { suggestRoute } from './suggest'

describe('suggestRoute', () => {
  it('finds the page a typo was meant for', () => {
    expect(suggestRoute('/activites')?.path).toBe('/activities')
    expect(suggestRoute('/dashbaord')?.path).toBe('/dashboard')
    expect(suggestRoute('/habit')?.path).toBe('/habits')
    expect(suggestRoute('/activites/log')?.path).toBe('/activities/log')
  })

  it('ignores case and a trailing slash', () => {
    expect(suggestRoute('/Goals/')?.path).toBe('/goals')
  })

  it('prefers the closest page', () => {
    expect(suggestRoute('/habits/ne')?.path).toBe('/habits/new')
  })

  it('suggests nothing when no page is close', () => {
    expect(suggestRoute('/pricing')).toBeNull()
    expect(suggestRoute('/')).toBeNull()
    expect(suggestRoute('/a')).toBeNull()
  })
})
