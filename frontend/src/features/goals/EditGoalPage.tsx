import { useQuery } from '@tanstack/react-query'
import { Link, useParams } from 'react-router'
import { ErrorPanel } from '@/components/ErrorPanel'
import { Skeleton } from '@/components/Skeleton'
import { Button } from '@/components/ui/button'
import { typesQuery } from '@/features/activities/queries'
import { FormHeader } from '@/features/habits/components/FormHeader'
import { habitsQuery } from '@/features/habits/queries'
import { GoalEditForm } from './components/GoalEditForm'
import { goalsQuery } from './queries'

export function Component() {
  const { id } = useParams()
  const goals = useQuery(goalsQuery)
  const types = useQuery(typesQuery)
  const habits = useQuery(habitsQuery)
  const goal = goals.data?.find((candidate) => String(candidate.id) === id)

  function renderForm() {
    if (goals.isError || types.isError || habits.isError) {
      return (
        <ErrorPanel
          title="Could not open this goal"
          message="Check your connection and try again. If it keeps failing, come back in a little while."
          retrying={goals.isFetching || types.isFetching || habits.isFetching}
          onRetry={() => void Promise.all([goals.refetch(), types.refetch(), habits.refetch()])}
          className="mt-4"
        />
      )
    }
    if (!goals.data || !types.data || !habits.data) return <Skeleton className="mt-4 h-96 rounded-3xl" />
    if (!goal || goal.id < 0) {
      return (
        <ErrorPanel
          title="We could not find that goal"
          message="It may have been deleted. Your other goals are still here."
          className="mt-4"
        >
          <Button asChild variant="outline">
            <Link to="/goals">Back to goals</Link>
          </Button>
        </ErrorPanel>
      )
    }
    return <GoalEditForm key={goal.id} goal={goal} types={types.data} habits={habits.data} />
  }

  return (
    <main className="mx-auto max-w-5xl px-gutter py-6 lg:py-10">
      <FormHeader title="Edit goal" subtitle="Change what it counts, how often it resets or how much. Your logged activities stay." closeTo="/goals" />
      {renderForm()}
    </main>
  )
}
