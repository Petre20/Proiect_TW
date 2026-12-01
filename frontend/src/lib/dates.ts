const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
const WEEKDAYS = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']

/** The API sends plain dates; read them as local dates so a day never slides to another one. */
export function parseDate(iso: string): Date {
  const [y, m, d] = iso.split('-').map(Number)
  return new Date(y, m - 1, d)
}

export function toIso(date: Date): string {
  const pad = (n: number) => String(n).padStart(2, '0')
  return `${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())}`
}

export function addDays(date: Date, days: number): Date {
  return new Date(date.getFullYear(), date.getMonth(), date.getDate() + days)
}

/** Weeks run Monday to Sunday. */
export function startOfWeek(date: Date): Date {
  return addDays(date, -((date.getDay() + 6) % 7))
}

/** "Sat 28 Nov". */
export function formatDay(iso: string): string {
  const d = parseDate(iso)
  return `${WEEKDAYS[d.getDay()]} ${d.getDate()} ${MONTHS[d.getMonth()]}`
}

/** "9 to 15 Nov", or "26 Oct to 1 Nov" across a month. */
export function formatRange(from: Date, to: Date): string {
  const end = `${to.getDate()} ${MONTHS[to.getMonth()]}`
  return from.getMonth() === to.getMonth()
    ? `${from.getDate()} to ${end}`
    : `${from.getDate()} ${MONTHS[from.getMonth()]} to ${end}`
}
