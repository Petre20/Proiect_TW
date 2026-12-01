import { FormHeader } from './components/FormHeader'
import { HabitForm } from './components/HabitForm'

export function Component() {
  return (
    <main className="mx-auto max-w-5xl px-gutter py-6 lg:py-10">
      <FormHeader
        title="New habit"
        subtitle="Pick a picture, name it, and choose the days."
        closeTo="/habits"
      />
      <HabitForm />
    </main>
  )
}
