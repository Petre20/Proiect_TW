import { zodResolver } from '@hookform/resolvers/zod'
import { useQuery } from '@tanstack/react-query'
import { useRef, type ChangeEvent } from 'react'
import { useForm } from 'react-hook-form'
import { Avatar } from '@/components/Avatar'
import { FormError } from '@/components/form/FormError'
import { TextField } from '@/components/form/TextField'
import { Button } from '@/components/ui/button'
import { Field, FieldDescription, FieldGroup, FieldLabel } from '@/components/ui/field'
import { Input } from '@/components/ui/input'
import { meQuery } from '@/features/auth/queries'
import { useRemoveAvatar, useUpdateName, useUploadAvatar } from './mutations'
import { AVATAR_TYPES, profileSchema, type ProfileValues } from './schemas'

export function Component() {
  const { data: user } = useQuery(meQuery)
  const fileInput = useRef<HTMLInputElement>(null)
  const updateName = useUpdateName()
  const uploadAvatar = useUploadAvatar()
  const removeAvatar = useRemoveAvatar()
  const form = useForm<ProfileValues>({
    resolver: zodResolver(profileSchema),
    values: { name: user?.name ?? '' },
  })

  if (!user) return null

  function onPhotoSelected(event: ChangeEvent<HTMLInputElement>) {
    const file = event.target.files?.[0]
    event.target.value = ''
    if (!file) return
    removeAvatar.reset()
    uploadAvatar.mutate(file)
  }

  function onPhotoRemove() {
    uploadAvatar.reset()
    removeAvatar.mutate()
  }

  const photoBusy = uploadAvatar.isPending || removeAvatar.isPending

  return (
    <main className="mx-auto grid max-w-3xl gap-6 p-4 lg:p-10">
      <header className="grid gap-1">
        <h1 className="text-3xl">Profile and settings</h1>
        <p className="text-muted-foreground">Manage your account.</p>
      </header>

      <section aria-labelledby="account-title" className="grid gap-6 rounded-3xl border-2 border-border bg-card p-5 lg:p-8">
        <h2 id="account-title" className="text-xl">Account</h2>

        <div className="flex flex-wrap items-center gap-5">
          <Avatar name={user.name} src={user.avatar_url} className="size-24 text-3xl" />
          <div className="grid gap-2">
            <div className="flex flex-wrap gap-2">
              <Button type="button" variant="outline" size="sm" disabled={photoBusy} onClick={() => fileInput.current?.click()}>
                {uploadAvatar.isPending ? 'Uploading…' : 'Upload photo'}
              </Button>
              {user.avatar_url && (
                <Button type="button" variant="ghost" size="sm" disabled={photoBusy} onClick={onPhotoRemove}>
                  Remove
                </Button>
              )}
            </div>
            <p className="text-sm text-muted-foreground">JPEG, PNG or WebP, up to 5 MB.</p>
          </div>
          <input
            ref={fileInput}
            type="file"
            accept={AVATAR_TYPES.join(',')}
            hidden
            onChange={onPhotoSelected}
          />
        </div>
        <FormError message={uploadAvatar.error?.message ?? removeAvatar.error?.message} />

        <form onSubmit={form.handleSubmit((values) => updateName.mutate(values.name))} noValidate className="grid gap-4">
          <FormError message={updateName.error?.message} />
          <FieldGroup>
            <TextField control={form.control} name="name" label="Name" autoComplete="name" />
            <Field>
              <FieldLabel htmlFor="profile-email">Email</FieldLabel>
              <Input id="profile-email" value={user.email} readOnly disabled />
              <FieldDescription>Your email can’t be changed yet.</FieldDescription>
            </Field>
          </FieldGroup>
          <Button type="submit" className="justify-self-start" disabled={!form.formState.isDirty || updateName.isPending}>
            {updateName.isPending ? 'Saving…' : 'Save changes'}
          </Button>
        </form>
      </section>
    </main>
  )
}
