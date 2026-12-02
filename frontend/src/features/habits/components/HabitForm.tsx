import { useState } from 'react'
import { useWatch } from 'react-hook-form'
import { useNavigate } from 'react-router'
import type { StickerKey } from '@/components/stickers/sticker-data'
import { Button } from '@/components/ui/button'
import { SUGGESTED_NAMES } from '../lib/pictures'
import { startLabel } from '../lib/start'
import { ALL_WEEKDAYS } from '../lib/weekdays'
import { formatDay } from '@/lib/dates'
import { useArchiveHabit, useCreateHabit, useUpdateHabit } from '../mutations'
import { toInput, toPatch } from '../schemas'
import type { Habit } from '../types'
import { useHabitForm } from '../use-habit-form'
import { ArchivePanel } from './ArchivePanel'
import { HabitPreview } from './HabitPreview'
import { PicturePicker } from './PicturePicker'
import { ScheduleFields } from './ScheduleFields'
import { StartField } from './StartField'

type Props = {
  /** The habit being edited; leave it out to make a new one. */
  habit?: Habit
  /** The habit's current picture, when editing. */
  sticker?: StickerKey | null
}

/** The save closes the form at once; the list already shows the change and puts it back if the server refuses. */
export function HabitForm({ habit, sticker }: Props) {
  const navigate = useNavigate()
  const [today] = useState(() => new Date())
  const form = useHabitForm({ habit, sticker })
  const create = useCreateHabit()
  const update = useUpdateHabit()
  const { archive } = useArchiveHabit()
  const { isDirty, dirtyFields } = form.formState
  const [name, stickerKey, frequency, weekdays, startInDays] = useWatch({
    control: form.control,
    name: ['name', 'sticker', 'frequency', 'weekdays', 'startInDays'],
  })

  function pick(key: StickerKey) {
    form.setValue('sticker', key, { shouldDirty: true })
    if (!habit && !dirtyFields.name) form.setValue('name', SUGGESTED_NAMES[key])
  }

  async function commitName() {
    if (!habit) return
    const valid = await form.trigger('name')
    const trimmed = name.trim()
    if (!valid || trimmed === habit.name) return
    update.mutate({ id: habit.id, patch: { name: trimmed } })
    form.resetField('name', { defaultValue: trimmed })
  }

  const save = form.handleSubmit((values) => {
    if (habit) update.mutate({ id: habit.id, patch: toPatch(values), sticker: values.sticker })
    else create.mutate({ input: toInput(values, today), sticker: values.sticker })
    navigate('/habits')
  })

  function archiveAndLeave() {
    if (!habit) return
    archive(habit)
    navigate('/habits')
  }

  return (
    <form
      onSubmit={save}
      noValidate
      className="mt-4 grid items-start gap-4 lg:grid-cols-[minmax(330px,400px)_minmax(0,1fr)] lg:gap-6"
    >
      <HabitPreview
        stickerKey={stickerKey}
        name={name}
        weekdays={frequency === 'daily' ? ALL_WEEKDAYS : weekdays}
        startText={
          habit ? `Started ${formatDay(habit.start_date)}` : startLabel(startInDays, today)
        }
        nameError={form.formState.errors.name?.message}
        onNameChange={(value) => form.setValue('name', value, { shouldDirty: true })}
        onNameCommit={commitName}
        className="lg:col-start-2 lg:row-start-1"
      />

      <div className="lg:col-start-1 lg:row-span-2 lg:row-start-1">
        <PicturePicker value={stickerKey} onChange={pick} />
      </div>

      <section
        aria-label="Details"
        className="grid gap-5 rounded-3xl border-2 border-border bg-card p-4 sm:p-6 lg:col-start-2 lg:row-start-2"
      >
        <ScheduleFields form={form} />
        <StartField
          value={startInDays}
          onChange={(days) => form.setValue('startInDays', days, { shouldDirty: true })}
          startedOn={habit?.start_date}
        />
        <div className="sticky bottom-24 -mx-1 bg-linear-to-t from-card from-60% to-transparent px-1 pt-6 lg:bottom-4">
          <Button
            type="submit"
            variant="go"
            size="lg"
            className="w-full"
            disabled={!!habit && !isDirty}
          >
            {habit ? 'Save changes' : 'Create habit'}
          </Button>
        </div>
        {habit && <ArchivePanel onArchive={archiveAndLeave} />}
      </section>
    </form>
  )
}
