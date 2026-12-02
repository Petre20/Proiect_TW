import { useQuery } from '@tanstack/react-query'
import { useQueryParams } from '@/hooks/use-query-params'
import { ErrorPanel } from '@/components/ErrorPanel'
import { Skeleton } from '@/components/Skeleton'
import { typesQuery } from '@/features/activities/queries'
import { FormHeader } from '@/features/habits/components/FormHeader'
import { habitsQuery } from '@/features/habits/queries'
import { GoalForm } from './components/GoalForm'

export function Component() {
  const types = useQuery(typesQuery)
  const habits = useQuery(habitsQuery)
  const preset = useQueryParams().getInt('preset')

  function renderForm() {
    if (types.isError || habits.isError) {
      return (
        <ErrorPanel
          title="Could not open the form"
          message="Check your connection and try again. If it keeps failing, come back in a little while."
          retrying={types.isFetching || habits.isFetching}
          onRetry={() => void Promise.all([types.refetch(), habits.refetch()])}
          className="mt-4"
        />
      )
    }
    if (!types.data || !habits.data) return <Skeleton className="mt-4 h-96 rounded-3xl" />
    return <GoalForm types={types.data} habits={habits.data} preset={preset} />
  }

  return (
    <main className="mx-auto max-w-5xl px-gutter py-6 lg:py-10">
      <FormHeader title="New goal" subtitle="Say what counts, how much, and how often." closeTo="/goals" />
      {renderForm()}
    </main>
  )
}
