import { useQuery } from '@tanstack/react-query'
import { X } from 'lucide-react'
import { useState } from 'react'
import { Controller, useWatch } from 'react-hook-form'
import { Link, useNavigate } from 'react-router'
import { ErrorPanel } from '@/components/ErrorPanel'
import { FormError } from '@/components/form/FormError'
import { Button } from '@/components/ui/button'
import type { ReachedState } from '@/features/goals/lib/reached'
import { useReachedGoals } from '@/features/goals/use-reached-goals'
import { useQueryParams } from '@/hooks/use-query-params'
import { addDays, startOfWeek, toIso } from '@/lib/dates'
import { formatMinutes } from '@/lib/format'
import { ActivityFields } from './components/ActivityFields'
import { LogStage } from './components/LogStage'
import { TypePicker } from './components/TypePicker'
import { errorMessage } from './lib/error-message'
import { fieldsFor } from './lib/type-fields'
import { buildWeek } from './lib/week'
import { useCreateActivity } from './mutations'
import { typesQuery, weekQuery } from './queries'
import { toInput } from './schemas'
import type { ActivityType, Activity } from './types'
import { useActivityForm } from './use-activity-form'

function LogForm({ types, week, today }: { types: ActivityType[]; week: Activity[]; today: Date }) {
  const navigate = useNavigate()
  const create = useCreateActivity()
  const { watch, reached } = useReachedGoals()
  const [error, setError] = useState<string | null>(null)
  const { getInt } = useQueryParams()
  const asked = types.find((t) => t.id === getInt('type'))
  const form = useActivityForm({ typeId: (asked ?? types[0])?.id, today })
  const [typeId, duration, distance, intensity] = useWatch({
    control: form.control,
    name: ['typeId', 'duration', 'distance', 'intensity'],
  })
  const typeName = types.find((t) => t.id === typeId)?.name ?? ''
  const fields = fieldsFor(typeName)
  const minutes = /^\d+$/.test(duration.trim()) ? Number(duration) : null

  const save = form.handleSubmit(async (values) => {
    setError(null)
    try {
      const input = toInput(values, typeName)
      const watched = await watch(input.activity_type_id)
      await create.mutateAsync(input)
      const goals = await reached(watched, types)
      if (goals.length === 0) {
        navigate('/activities')
        return
      }
      const amount = input.distance_km ? `${input.distance_km} km` : formatMinutes(input.duration_minutes ?? 0)
      const state: ReachedState = { goals, what: `${amount} ${typeName.toLowerCase()} session` }
      navigate('/goals/reached', { replace: true, state })
    } catch (e) {
      setError(errorMessage(e))
    }
  })

  return (
    <form onSubmit={save} noValidate className="mt-4 grid items-start gap-4 lg:grid-cols-2">
      <div className="grid content-start gap-4">
        <LogStage
          types={types}
          typeId={typeId ?? null}
          typeName={typeName}
          minutes={minutes}
          distance={fields.distance && distance.trim() ? distance.trim() : null}
          level={fields.intensity ? (intensity ?? 'unset') : 'none'}
          days={buildWeek(week, today)}
        />
        <fieldset className="grid gap-2 rounded-3xl border-2 border-border bg-card p-4">
          <legend id="log-type" className="float-left mb-1 text-label font-bold">
            Type
          </legend>
          <Controller
            control={form.control}
            name="typeId"
            render={({ field }) => (
              <TypePicker types={types} value={field.value ?? null} onChange={field.onChange} labelledBy="log-type" className="clear-both" />
            )}
          />
        </fieldset>
      </div>

      <section aria-label="Details" className="grid gap-5 rounded-3xl border-2 border-border bg-card p-4 sm:p-6">
        <FormError message={error} />
        <ActivityFields form={form} typeName={typeName} today={today} idPrefix="log" />
        <div className="sticky bottom-24 -mx-1 bg-linear-to-t from-card from-60% to-transparent px-1 pt-6 lg:bottom-4">
          <Button type="submit" variant="go" size="lg" className="w-full" disabled={create.isPending}>
            {create.isPending ? 'Saving…' : 'Save activity'}
          </Button>
        </div>
      </section>
    </form>
  )
}

export function Component() {
  const [today] = useState(() => new Date())
  const monday = startOfWeek(today)
  const types = useQuery(typesQuery)
  const week = useQuery(weekQuery(toIso(monday), toIso(addDays(monday, 6))))
  const dateLabel = new Intl.DateTimeFormat('en-GB', { weekday: 'long', day: 'numeric', month: 'long' }).format(today)

  return (
    <main className="mx-auto max-w-page px-gutter py-6 lg:py-10">
      <header className="flex items-start justify-between gap-4">
        <div>
          <h1 className="text-title">Log activity</h1>
          <p className="mt-1 text-muted-foreground">{dateLabel}</p>
        </div>
        <Button asChild variant="outline" size="icon" aria-label="Close">
          <Link to="/activities">
            <X strokeWidth={3} />
          </Link>
        </Button>
      </header>

      {types.isError || week.isError ? (
        <ErrorPanel
          title="Could not open the log"
          message="Check your connection and try again. If it keeps failing, come back in a little while."
          retrying={types.isFetching || week.isFetching}
          onRetry={() => void Promise.all([types.refetch(), week.refetch()])}
          className="mt-4"
        />
      ) : types.data && week.data ? (
        <LogForm types={types.data} week={week.data.items} today={today} />
      ) : (
        <div aria-hidden="true" className="mt-4 h-96 animate-pulse rounded-3xl bg-muted" />
      )}
    </main>
  )
}
