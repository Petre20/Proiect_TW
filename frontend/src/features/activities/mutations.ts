import { useMutation, useQueryClient } from '@tanstack/react-query'
import { toast } from 'sonner'
import { activitiesApi } from './api'
import { activityKeys } from './queries'
import type { ActivityInput } from './types'

function useRefreshLists() {
  const queryClient = useQueryClient()
  return () => queryClient.invalidateQueries({ queryKey: activityKeys.lists() })
}

export function useCreateActivity() {
  const refresh = useRefreshLists()
  return useMutation({
    mutationFn: activitiesApi.create,
    onSuccess: () => {
      toast.success('Activity saved.')
      return refresh()
    },
  })
}

export function useUpdateActivity() {
  const refresh = useRefreshLists()
  return useMutation({
    mutationFn: ({ id, input }: { id: number; input: Partial<ActivityInput> }) =>
      activitiesApi.update(id, input),
    onSuccess: () => {
      toast.success('Activity updated.')
      return refresh()
    },
  })
}

export function useDeleteActivity() {
  const refresh = useRefreshLists()
  return useMutation({
    mutationFn: activitiesApi.remove,
    onSuccess: () => {
      toast.success('Activity deleted.')
      return refresh()
    },
  })
}
