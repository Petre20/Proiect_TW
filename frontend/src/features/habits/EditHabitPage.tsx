import { useQuery } from '@tanstack/react-query'
import { Link, useParams } from 'react-router'
import { ErrorPanel } from '@/components/ErrorPanel'
import { Skeleton } from '@/components/Skeleton'
import { Button } from '@/components/ui/button'
import { FormHeader } from './components/FormHeader'
import { HabitForm } from './components/HabitForm'
import { habitsQuery } from './queries'
import { useHabitSticker } from './use-habit-sticker'

export function Component() {
  const { id } = useParams()
  const habits = useQuery(habitsQuery)
  const stickerOf = useHabitSticker()
  const habit = habits.data?.find((candidate) => String(candidate.id) === id)

  function renderForm() {
    if (habits.isError) {
      return (
        <ErrorPanel
          title="Could not open this habit"
          message="Check your connection and try again. If it keeps failing, come back in a little while."
          retrying={habits.isFetching}
          onRetry={() => void habits.refetch()}
          className="mt-4"
        />
      )
    }
    if (!habits.data) return <Skeleton className="mt-4 h-96 rounded-3xl" />
    if (!habit) {
      return (
        <ErrorPanel
          title="We could not find that habit"
          message="It may have been removed. Your other habits are still here."
          className="mt-4"
        >
          <Button asChild variant="outline">
            <Link to="/habits">Back to habits</Link>
          </Button>
        </ErrorPanel>
      )
    }
    return <HabitForm key={habit.id} habit={habit} sticker={stickerOf(habit)} />
  }

  return (
    <main className="mx-auto max-w-5xl px-gutter py-6 lg:py-10">
      <FormHeader
        title="Edit habit"
        subtitle="Change the name, picture or schedule. Your history stays."
        closeTo="/habits"
      />
      {renderForm()}
    </main>
  )
}
