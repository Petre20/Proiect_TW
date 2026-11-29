import { useMutation, useQueryClient } from '@tanstack/react-query'
import type { User } from '@/features/auth/types'
import { authKeys } from '@/features/auth/queries'
import { profileApi } from './api'

export function useUpdateName() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: profileApi.updateName,
    onSuccess: (user) => queryClient.setQueryData(authKeys.me(), user),
  })
}

export function useUploadAvatar() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: profileApi.uploadAvatar,
    onSuccess: (user) => queryClient.setQueryData(authKeys.me(), user),
  })
}

export function useRemoveAvatar() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: profileApi.removeAvatar,
    onSuccess: () =>
      queryClient.setQueryData<User | null>(authKeys.me(), (user) => (user ? { ...user, avatar_url: null } : user)),
  })
}
