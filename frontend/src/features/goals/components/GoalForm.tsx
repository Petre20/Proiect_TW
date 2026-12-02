import { useEffect, useRef, useState, type SubmitEvent } from 'react'
import { useNavigate } from 'react-router'
import { stickerKeyFor } from '@/components/stickers/lookup'
import { Button } from '@/components/ui/button'
import type { ActivityType } from '@/features/activities/types'
import type { Habit } from '@/features/habits/types'
import { useHabitSticker } from '@/features/habits/use-habit-sticker'
import { cn } from '@/lib/utils'
import { isUnsaved } from '@/features/habits/lib/habits'
import {
  countsText,
  formatAmount,
  initialDraft,
  maxTarget,
  nameError,
  nameText,
  PERIOD_LABEL,
  periodNote,
  periodText,
  quickTargets,
  reviewStart,
  startText,
  targetError,
  targetText,
  toInput,
  unitsFor,
  type Draft,
  type SourceOption,
} from '../lib/draft'
import { useCreateGoal } from '../mutations'
import { GoalPreview } from './GoalPreview'
import { NameStep } from './NameStep'
import { PeriodStep } from './PeriodStep'
import { SourceStep } from './SourceStep'
import { StepNav } from './StepNav'
import { TargetStep } from './TargetStep'

const STEPS = [
  { label: 'Counts', title: 'What should it count?', hint: 'Pick one. You can change it later.' },
  { label: 'Reset', title: 'How often does it reset?', hint: 'Progress starts again from zero each period.' },
  { label: 'Target', title: 'How much?', hint: 'The number you want to reach in each period.' },
  { label: 'Name', title: 'Name it and check', hint: 'Last look before it goes on your Goals screen.' },
]

type Props = { types: ActivityType[]; habits: Habit[] }

export function GoalForm({ types, habits }: Props) {
  const navigate = useNavigate()
  const create = useCreateGoal()
  const stickerOf = useHabitSticker()
  const today = new Date()
  const [draft, setDraft] = useState<Draft>(initialDraft)
  const [step, setStep] = useState(1)
  const [reached, setReached] = useState(1)
  const [goingBack, setGoingBack] = useState(false)
  const [saved, setSaved] = useState(false)
  const heading = useRef<HTMLHeadingElement>(null)
  const firstRender = useRef(true)

  const options: SourceOption[] = [
    { key: 'any', kind: 'any', id: null, label: 'Any activity', stickerKey: null },
    ...types.map((type) => ({
      key: `type:${type.id}`,
      kind: 'type' as const,
      id: type.id,
      label: type.name,
      stickerKey: stickerKeyFor(type.name),
    })),
    ...habits
      .filter((habit) => habit.is_active && !isUnsaved(habit))
      .map((habit) => ({
        key: `habit:${habit.id}`,
        kind: 'habit' as const,
        id: habit.id,
        label: habit.name,
        stickerKey: stickerOf(habit),
        weekdays: habit.weekdays,
      })),
  ]
  const source = options.find((option) => option.key === draft.sourceKey) ?? options[0]

  const targetProblem = targetError(draft, source, today)
  const name = nameText(draft, source, today)
  const nameProblem = nameError(name)
  const problem = step === 3 ? targetProblem : step === 4 ? nameProblem : null

  useEffect(() => {
    if (firstRender.current) firstRender.current = false
    else heading.current?.focus({ preventScroll: true })
  }, [step])

  useEffect(() => {
    if (!saved) return
    const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches
    const timer = window.setTimeout(() => navigate('/goals'), reduced ? 500 : 1600)
    return () => window.clearTimeout(timer)
  }, [saved, navigate])

  function change(patch: Partial<Draft>) {
    setDraft((current) => ({ ...current, ...patch }))
  }

  function pickSource(key: string) {
    const units = unitsFor(options.find((option) => option.key === key) ?? source)
    if (units.includes(draft.unit)) change({ sourceKey: key })
    else change({ sourceKey: key, unit: units.includes('minutes') ? 'minutes' : units[0], target: null })
  }

  function goTo(next: number) {
    setGoingBack(next < step)
    setStep(next)
    setReached((current) => Math.max(current, next))
  }

  function goToFromNav(next: number) {
    if (next > step && problem) return
    goTo(next)
  }

  function submit(event: SubmitEvent) {
    event.preventDefault()
    if (saved || problem) return
    if (step === 4 && targetProblem) return goTo(3)
    if (step < 4) return goTo(step + 1)
    create.mutate(toInput({ ...draft, name }, source, today))
    setSaved(true)
  }

  const target = targetText(draft, source, today)
  const amount = targetProblem ? '–' : formatAmount(draft.unit, Number(target.replace(',', '.')))
  const review = [
    { label: 'Counts', value: source.kind === 'habit' ? `${source.label} (habit)` : source.label, step: 1 },
    { label: 'Resets', value: PERIOD_LABEL[draft.period], step: 2 },
    { label: 'Starts', value: reviewStart(draft, today), step: 2 },
    { label: 'Target', value: amount, step: 3 },
  ]
  const current = STEPS[step - 1]

  return (
    <form
      onSubmit={submit}
      noValidate
      className="mt-4 grid items-start gap-4 lg:grid-cols-[minmax(330px,400px)_minmax(0,1fr)] lg:gap-6"
    >
      <GoalPreview
        source={source}
        name={name}
        amount={amount}
        period={periodText(draft, today)}
        start={startText(draft, today)}
        caption={countsText(draft, source)}
        saved={saved}
      />

      <section aria-label="Goal steps" className="grid gap-4 rounded-3xl border-2 border-border bg-card p-4 sm:p-5">
        <StepNav labels={STEPS.map((s) => s.label)} current={step} reached={reached} onGoTo={goToFromNav} />

        <div
          key={step}
          className={cn(
            'grid min-h-72 animate-in content-start gap-3 duration-300 fade-in-0 motion-reduce:animate-none',
            goingBack ? 'slide-in-from-left-4' : 'slide-in-from-right-4',
          )}
        >
          <h2 ref={heading} tabIndex={-1} className="font-display text-xl font-extrabold tracking-tight outline-none">
            {current.title}
          </h2>
          <p className="-mt-2 font-semibold text-muted-foreground">{current.hint}</p>

          {step === 1 && <SourceStep options={options} value={source} onChange={pickSource} />}
          {step === 3 && (
            <TargetStep
              unit={draft.unit}
              units={unitsFor(source)}
              quick={quickTargets(draft, source, today)}
              max={maxTarget(draft, source, today)}
              target={target}
              error={targetProblem}
              onUnit={(next) => change({ unit: next, target: null })}
              onTarget={(text) => change({ target: text })}
            />
          )}
          {step === 2 && (
            <PeriodStep
              period={draft.period}
              startInDays={draft.startInDays}
              endInDays={draft.endInDays}
              note={periodNote(draft, today)}
              onPeriod={(period) => change({ period })}
              onStart={(startInDays) => change({ startInDays })}
              onEnd={(endInDays) => change({ endInDays })}
            />
          )}
          {step === 4 && (
            <NameStep name={name} error={nameProblem} review={review} onName={(text) => change({ name: text })} onGoTo={goTo} />
          )}
        </div>

        <div className={cn('grid gap-2.5', step > 1 && !saved && 'grid-cols-[auto_minmax(0,1fr)]')}>
          {step > 1 && !saved && (
            <Button type="button" variant="outline" size="lg" onClick={() => goTo(step - 1)}>
              Back
            </Button>
          )}
          <Button type="submit" variant={step === 4 ? 'go' : 'default'} size="lg" disabled={saved || create.isPending}>
            {saved ? 'Created' : step === 4 ? 'Create goal' : 'Continue'}
          </Button>
        </div>
        <p role="status" className="sr-only">
          Step {step} of {STEPS.length}: {current.title}
        </p>
      </section>
    </form>
  )
}
