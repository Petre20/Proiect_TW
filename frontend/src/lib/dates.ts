const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
const WEEKDAYS = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
const MONTHS_LONG = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
const WEEKDAYS_LONG = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']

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

/** The first day of the month `delta` months away. */
export function addMonths(date: Date, delta: number): Date {
  return new Date(date.getFullYear(), date.getMonth() + delta, 1)
}

/** A month as Monday-first weeks. Days that belong to the neighbouring months are null. */
export function monthWeeks(year: number, month: number): (Date | null)[][] {
  const last = new Date(year, month + 1, 0)
  const weeks: (Date | null)[][] = []
  for (let start = startOfWeek(new Date(year, month, 1)); start <= last; start = addDays(start, 7)) {
    weeks.push(Array.from({ length: 7 }, (_, i) => addDays(start, i)).map((d) => (d.getMonth() === month ? d : null)))
  }
  return weeks
}

/** "Saturday 28 November", for screen readers. */
export function formatLongDay(date: Date): string {
  return `${WEEKDAYS_LONG[date.getDay()]} ${date.getDate()} ${MONTHS_LONG[date.getMonth()]}`
}

/** "November". */
export function monthName(date: Date): string {
  return MONTHS_LONG[date.getMonth()]
}

const pad2 = (n: number) => String(n).padStart(2, '0')

/** "18:30" to hours and minutes, or null for an empty or malformed value. */
export function parseTime(value: string): { hours: number; minutes: number } | null {
  const match = /^(\d{2}):(\d{2})/.exec(value)
  if (!match) return null
  const hours = Number(match[1])
  const minutes = Number(match[2])
  return hours > 23 || minutes > 59 ? null : { hours, minutes }
}

export function formatTime(hours: number, minutes: number): string {
  return `${pad2(hours)}:${pad2(minutes)}`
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
