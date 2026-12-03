import { useMutation, useQueryClient } from '@tanstack/react-query'
import { toast } from 'sonner'
import { authKeys } from '@/features/auth/queries'
import type { User } from '@/features/auth/types'
import { ApiError } from '@/lib/http'
import { profileApi } from './api'
import { AVATAR_MAX_BYTES, AVATAR_TYPES } from './schemas'

function checkAvatar(file: File) {
  if (!AVATAR_TYPES.includes(file.type)) throw new ApiError(0, 'Use a JPEG, PNG or WebP image.')
  if (file.size > AVATAR_MAX_BYTES) throw new ApiError(0, 'The image must be 5 MB or smaller.')
}

export function useUpdateName() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: profileApi.updateName,
    onSuccess: (user) => {
      queryClient.setQueryData(authKeys.me(), user)
      toast.success('Name updated.')
    },
  })
}

export function useUploadAvatar() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: (file: File) => {
      checkAvatar(file)
      return profileApi.uploadAvatar(file)
    },
    onSuccess: (user) => {
      queryClient.setQueryData(authKeys.me(), user)
      toast.success('Photo updated.')
    },
  })
}

export function useRemoveAvatar() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: profileApi.removeAvatar,
    onSuccess: () => {
      queryClient.setQueryData<User | null>(authKeys.me(), (user) => (user ? { ...user, avatar_url: null } : user))
      toast.success('Photo removed.')
    },
  })
}
