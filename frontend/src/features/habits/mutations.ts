import { useMutation, useQueryClient, type QueryClient } from '@tanstack/react-query'
import { toast } from 'sonner'
import type { StickerKey } from '@/components/stickers/sticker-data'
import { useHabitStickers } from '@/stores/habit-stickers'
import { habitsApi } from './api'
import { errorMessage } from './lib/error-message'
import { draftHabit, sortHabits } from './lib/habits'
import { habitKeys } from './queries'
import type { Habit, HabitCompletion, HabitInput, HabitPatch } from './types'

const stickers = () => useHabitStickers.getState()

/** Shows the change in the list at once and hands back what to put there if the server says no. */
async function changeList(queryClient: QueryClient, update: (habits: Habit[]) => Habit[]) {
  await queryClient.cancelQueries({ queryKey: habitKeys.list() })
  const previous = queryClient.getQueryData<Habit[]>(habitKeys.list())
  queryClient.setQueryData<Habit[]>(habitKeys.list(), (list = []) => update(list))
  return previous
}

const refreshList = (queryClient: QueryClient) =>
  queryClient.invalidateQueries({ queryKey: habitKeys.list() })

type CreateVariables = { input: HabitInput; sticker: StickerKey | null }

export function useCreateHabit() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: ({ input }: CreateVariables) => habitsApi.create(input),
    onMutate: async ({ input, sticker }) => {
      const tempId = -Date.now()
      stickers().choose(tempId, sticker)
      const previous = await changeList(queryClient, (list) =>
        sortHabits([...list, draftHabit(input, tempId)]),
      )
      return { tempId, previous }
    },
    onSuccess: (habit, { sticker }) => stickers().choose(habit.id, sticker),
    onError: (error, _variables, context) => {
      if (context) queryClient.setQueryData(habitKeys.list(), context.previous)
      toast.error(`Could not create the habit. ${errorMessage(error)}`)
    },
    onSettled: async (_habit, _error, _variables, context) => {
      await refreshList(queryClient)
      if (context) stickers().forget(context.tempId)
    },
  })
}

type UpdateVariables = {
  id: number
  patch: HabitPatch
  /** The new picture; leave it out to keep the current one. */
  sticker?: StickerKey | null
}

export function useUpdateHabit() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: ({ id, patch }: UpdateVariables) => habitsApi.update(id, patch),
    onMutate: async ({ id, patch, sticker }) => {
      const previousSticker = stickers().byHabit[id] ?? null
      if (sticker !== undefined) stickers().choose(id, sticker)
      const previous = await changeList(queryClient, (list) =>
        sortHabits(list.map((habit) => (habit.id === id ? { ...habit, ...patch } : habit))),
      )
      return { previous, previousSticker }
    },
    onError: (error, { id, sticker }, context) => {
      if (context) {
        queryClient.setQueryData(habitKeys.list(), context.previous)
        if (sticker !== undefined) stickers().choose(id, context.previousSticker)
      }
      toast.error(`Could not save the habit. ${errorMessage(error)}`)
    },
    onSettled: () => refreshList(queryClient),
  })
}

/** Archives or reactivates a habit straight away. An archive offers a way back. */
export function useArchiveHabit() {
  const { mutate } = useUpdateHabit()

  function setActive(habit: Habit, active: boolean) {
    mutate({ id: habit.id, patch: { is_active: active } })
    if (active) {
      toast.success(`${habit.name} is active again.`)
    } else {
      toast(`${habit.name} archived.`, {
        description: 'Its history stays.',
        action: { label: 'Undo', onClick: () => setActive(habit, true) },
      })
    }
  }

  return {
    archive: (habit: Habit) => setActive(habit, false),
    reactivate: (habit: Habit) => setActive(habit, true),
  }
}

type Toggle = { habitId: number; date: string; done: boolean }

/** Ticks or unticks a day. The tick shows at once and is put back if the server refuses it. */
export function useToggleCompletion() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: ({ habitId, date, done }: Toggle) =>
      done ? habitsApi.complete(habitId, date) : habitsApi.uncomplete(habitId, date),
    onMutate: async ({ habitId, date, done }) => {
      const key = habitKeys.completions(habitId)
      await queryClient.cancelQueries({ queryKey: key })
      const previous = queryClient.getQueryData<HabitCompletion[]>(key)
      queryClient.setQueryData<HabitCompletion[]>(key, (list = []) =>
        done
          ? [...list, { id: -1, habit_id: habitId, completion_date: date, created_at: '' }]
          : list.filter((completion) => completion.completion_date !== date),
      )
      return { key, previous }
    },
    onError: (error, _toggle, context) => {
      if (context) queryClient.setQueryData(context.key, context.previous)
      toast.error(errorMessage(error))
    },
    onSettled: (_completion, _error, { habitId }) =>
      queryClient.invalidateQueries({ queryKey: habitKeys.completions(habitId) }),
  })
}
