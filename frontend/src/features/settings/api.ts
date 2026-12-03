import { http } from '@/lib/http'
import type { User } from '@/features/auth/types'

export const profileApi = {
  updateName: (name: string) => http.patch<User>('/users/me', { name }).then((r) => r.data),
  uploadAvatar: (file: File) =>
    http.put<User>('/users/me/avatar', file, { headers: { 'Content-Type': file.type } }).then((r) => r.data),
  removeAvatar: () => http.delete<void>('/users/me/avatar').then(() => undefined),
}
