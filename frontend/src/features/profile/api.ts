import { http } from '@/lib/http'
import type { User } from '@/features/auth/types'

export const profileApi = {
  updateName: (name: string) => http.patch<User>('/users/me', { name }).then((r) => r.data),
  uploadAvatar: (file: File) => {
    const body = new FormData()
    body.append('file', file)
    return http.put<User>('/users/me/avatar', body).then((r) => r.data)
  },
  removeAvatar: () => http.delete<void>('/users/me/avatar').then(() => undefined),
}
