import { useState, type ReactNode, type SubmitEvent } from 'react'
import { Link, useNavigate } from 'react-router'
import { Button } from '@/components/ui/button'
import type { ActivityType } from '@/features/activities/types'
import type { Habit } from '@/features/habits/types'
import { useHabitSticker } from '@/features/habits/use-habit-sticker'
import {
  countsText,
  formatAmount,
  maxTarget,
  nameError,
  nameText,
  periodNote,
  periodText,
  quickTargets,
  sourcePatch,
  startText,
  targetError,
  targetText,
  toInput,
  unitsFor,
  type Draft,
} from '../lib/draft'
import { draftFrom } from '../lib/edit'
import { sourceOptions } from '../lib/sources'
import { useUpdateGoal } from '../mutations'
import type { Goal } from '../types'
import { GoalPreview } from './GoalPreview'
import { NameStep } from './NameStep'
import { PeriodStep } from './PeriodStep'
import { SourceStep } from './SourceStep'
import { TargetStep } from './TargetStep'

function Section({ title, children }: { title: string; children: ReactNode }) {
  return (
    <section aria-label={title} className="grid content-start gap-3 border-t-2 border-border pt-4 first:border-0 first:pt-0">
      <h2 className="font-display text-xl font-extrabold tracking-tight">{title}</h2>
      {children}
    </section>
  )
}

type Props = { goal: Goal; types: ActivityType[]; habits: Habit[] }

export function GoalEditForm({ goal, types, habits }: Props) {
  const navigate = useNavigate()
  const update = useUpdateGoal()
  const stickerOf = useHabitSticker()
  const [today] = useState(() => new Date())
  const [draft, setDraft] = useState<Draft>(() => draftFrom(goal, today))

  const options = sourceOptions(types, habits, stickerOf, goal.habit_id)
  const source = options.find((option) => option.key === draft.sourceKey) ?? options[0]
  const name = nameText(draft, source, today)
  const nameProblem = nameError(name)
  const targetProblem = targetError(draft, source, today)
  const target = targetText(draft, source, today)

  function change(patch: Partial<Draft>) {
    setDraft((current) => ({ ...current, ...patch }))
  }

  function submit(event: SubmitEvent) {
    event.preventDefault()
    if (nameProblem || targetProblem) return
    update.mutate({ id: goal.id, input: toInput({ ...draft, name }, source, today) })
    navigate('/goals')
  }

  return (
    <form
      onSubmit={submit}
      noValidate
      className="mt-4 grid items-start gap-4 lg:grid-cols-[minmax(330px,400px)_minmax(0,1fr)] lg:gap-6"
    >
      <GoalPreview
        source={source}
        name={name}
        amount={targetProblem ? '–' : formatAmount(draft.unit, Number(target.replace(',', '.')))}
        period={periodText(draft, today)}
        start={startText(draft, today)}
        caption={countsText(draft, source)}
        step={1}
        steps={1}
        saved
      />

      <div className="grid gap-4 rounded-3xl border-2 border-border bg-card p-4 sm:p-5">
        <Section title="Counts">
          <SourceStep options={options} value={source} onChange={(key) => change(sourcePatch(draft, options.find((o) => o.key === key) ?? source))} />
        </Section>
        <Section title="Resets">
          <PeriodStep
            period={draft.period}
            startInDays={draft.startInDays}
            endInDays={draft.endInDays}
            note={periodNote(draft, today)}
            onPeriod={(period) => change({ period })}
            onEnd={(endInDays) => change({ endInDays })}
          />
        </Section>
        <Section title="Target">
          <TargetStep
            unit={draft.unit}
            units={unitsFor(source)}
            quick={quickTargets(draft, source, today)}
            max={maxTarget(draft, source, today)}
            target={target}
            error={targetProblem}
            onUnit={(unit) => change({ unit, target: null })}
            onTarget={(text) => change({ target: text })}
          />
        </Section>
        <Section title="Name">
          <NameStep name={name} error={nameProblem} onName={(text) => change({ name: text })} />
        </Section>

        <div className="grid grid-cols-[auto_minmax(0,1fr)] gap-2.5">
          <Button asChild variant="outline" size="lg">
            <Link to="/goals">Cancel</Link>
          </Button>
          <Button type="submit" variant="go" size="lg" disabled={!!nameProblem || !!targetProblem}>
            Save changes
          </Button>
        </div>
      </div>
    </form>
  )
}
