import { X } from 'lucide-react'
import { Dialog as DialogPrimitive } from 'radix-ui'
import { useState } from 'react'
import { Controller, useWatch } from 'react-hook-form'
import { FormError } from '@/components/form/FormError'
import { TypeSticker } from '@/components/stickers/TypeSticker'
import { Button } from '@/components/ui/button'
import { DialogDescription, DialogOverlay, DialogPortal, DialogTitle } from '@/components/ui/dialog'
import { formatDay } from '@/lib/dates'
import { errorMessage } from '../lib/error-message'
import { useDeleteActivity, useUpdateActivity } from '../mutations'
import { toInput } from '../schemas'
import type { Activity, ActivityType } from '../types'
import { useActivityForm } from '../use-activity-form'
import { ActivityFields } from './ActivityFields'
import { TypePicker } from './TypePicker'

function EditForm({ activity, types, onClose }: { activity: Activity; types: ActivityType[]; onClose: () => void }) {
  const [today] = useState(() => new Date())
  const [error, setError] = useState<string | null>(null)
  const [confirming, setConfirming] = useState(false)
  const update = useUpdateActivity()
  const remove = useDeleteActivity()
  const form = useActivityForm({ activity, today })
  const typeId = useWatch({ control: form.control, name: 'typeId' })
  const typeName = types.find((t) => t.id === typeId)?.name ?? ''
  const busy = update.isPending || remove.isPending

  const save = form.handleSubmit(async (values) => {
    setError(null)
    try {
      await update.mutateAsync({ id: activity.id, input: toInput(values, typeName) })
      onClose()
    } catch (e) {
      setError(errorMessage(e))
    }
  })

  async function destroy() {
    setError(null)
    try {
      await remove.mutateAsync(activity.id)
      onClose()
    } catch (e) {
      setConfirming(false)
      setError(errorMessage(e))
    }
  }

  return (
    <form onSubmit={save} noValidate className="grid gap-5">
      <header className="flex items-center gap-3.5 pr-12">
        <TypeSticker typeName={typeName} className="size-14 shrink-0" />
        <div className="min-w-0">
          <DialogTitle className="text-xl">Edit session</DialogTitle>
          <DialogDescription className="mt-1">
            {typeName} · {formatDay(activity.activity_date)}
          </DialogDescription>
        </div>
      </header>

      <FormError message={error} />

      <div className="grid gap-2">
        <span id="edit-type" className="text-label font-bold">
          Type
        </span>
        <Controller
          control={form.control}
          name="typeId"
          render={({ field }) => (
            <TypePicker types={types} value={field.value ?? null} onChange={field.onChange} labelledBy="edit-type" />
          )}
        />
      </div>

      <ActivityFields form={form} typeName={typeName} today={today} idPrefix="edit" />

      <div className="sticky bottom-0 -mx-1 grid gap-2.5 bg-linear-to-t from-background from-70% to-transparent px-1 pt-5 pb-1">
        {confirming ? (
          <div role="alertdialog" aria-label="Delete this session" className="grid gap-2.5 rounded-2xl border-2 border-destructive-line bg-destructive-soft p-3.5">
            <p className="font-bold text-destructive-text">Delete this session? This cannot be undone.</p>
            <div className="flex gap-2.5">
              <Button type="button" variant="destructive" size="sm" disabled={busy} onClick={destroy}>
                {remove.isPending ? 'Deleting…' : 'Yes, delete'}
              </Button>
              <Button type="button" variant="outline" size="sm" disabled={busy} onClick={() => setConfirming(false)}>
                Keep it
              </Button>
            </div>
          </div>
        ) : (
          <>
            <Button type="submit" variant="go" size="lg" disabled={busy || !form.formState.isDirty}>
              {update.isPending ? 'Saving…' : 'Save changes'}
            </Button>
            <Button type="button" variant="ghost" disabled={busy} onClick={() => setConfirming(true)} className="text-destructive-text">
              Delete session
            </Button>
          </>
        )}
      </div>
    </form>
  )
}

type Props = {
  /** The session being edited; null keeps the sheet closed. */
  activity: Activity | null
  types: ActivityType[]
  onClose: () => void
}

/** A side sheet on wide screens and a bottom sheet on phones. */
export function EditSheet({ activity, types, onClose }: Props) {
  const [shown, setShown] = useState(activity)
  if (activity && activity !== shown) setShown(activity)

  return (
    <DialogPrimitive.Root open={activity !== null} onOpenChange={(open) => !open && onClose()}>
      <DialogPortal>
        <DialogOverlay />
        <DialogPrimitive.Content
          aria-describedby={undefined}
          className="fixed inset-x-0 bottom-0 z-50 max-h-[92dvh] overflow-y-auto rounded-t-[28px] border-t-2 border-border bg-background p-5 shadow-xl outline-none data-[state=closed]:animate-out data-[state=closed]:slide-out-to-bottom data-[state=open]:animate-in data-[state=open]:slide-in-from-bottom sm:inset-y-0 sm:right-0 sm:left-auto sm:bottom-auto sm:max-h-none sm:w-full sm:max-w-md sm:rounded-t-none sm:rounded-l-[28px] sm:border-t-0 sm:border-l-2 sm:p-6 sm:data-[state=closed]:slide-out-to-bottom-0 sm:data-[state=closed]:slide-out-to-right sm:data-[state=open]:slide-in-from-bottom-0 sm:data-[state=open]:slide-in-from-right"
        >
          {shown && <EditForm key={shown.id} activity={shown} types={types} onClose={onClose} />}
          <DialogPrimitive.Close className="absolute top-4 right-4 grid size-11 cursor-pointer place-items-center rounded-xl text-muted-foreground outline-offset-2 hover:bg-muted hover:text-foreground focus-visible:outline-3 focus-visible:outline-ring">
            <X className="size-5" aria-hidden="true" />
            <span className="sr-only">Close</span>
          </DialogPrimitive.Close>
        </DialogPrimitive.Content>
      </DialogPortal>
    </DialogPrimitive.Root>
  )
}
