import { Dialog as DialogPrimitive, Popover as PopoverPrimitive } from 'radix-ui'
import { useRef, type ReactNode } from 'react'
import { DialogDescription, DialogOverlay, DialogPortal, DialogTitle } from '@/components/ui/dialog'
import { useMediaQuery } from '@/hooks/use-media-query'

const PANEL =
  'rounded-[26px] border-2 border-border bg-card p-3 text-card-foreground shadow-[0_4px_0_var(--border),0_24px_38px_-20px_rgb(15_61_46/0.55)] outline-none'

type Props = {
  open: boolean
  onOpenChange: (open: boolean) => void
  /** Names the panel for screen readers and heads the sheet on phones. */
  title: string
  /** The PickerField that opens the panel. */
  trigger: ReactNode
  children: ReactNode
}

/** Holds a picker: a popover under the field on wide screens, a bottom sheet on phones. */
export function PickerSurface({ open, onOpenChange, title, trigger, children }: Props) {
  const wide = useMediaQuery('(min-width: 640px)')
  const content = useRef<HTMLDivElement>(null)

  function focusFirst(event: Event) {
    event.preventDefault()
    content.current?.querySelector<HTMLElement>('[data-autofocus]')?.focus()
  }

  if (wide) {
    return (
      <PopoverPrimitive.Root open={open} onOpenChange={onOpenChange}>
        <PopoverPrimitive.Trigger asChild>{trigger}</PopoverPrimitive.Trigger>
        <PopoverPrimitive.Portal>
          <PopoverPrimitive.Content
            ref={content}
            aria-label={title}
            align="start"
            sideOffset={8}
            collisionPadding={12}
            onOpenAutoFocus={focusFirst}
            className={`${PANEL} z-50 w-84 data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=closed]:zoom-out-95 data-[state=open]:animate-in data-[state=open]:fade-in-0 data-[state=open]:zoom-in-95`}
          >
            {children}
          </PopoverPrimitive.Content>
        </PopoverPrimitive.Portal>
      </PopoverPrimitive.Root>
    )
  }

  return (
    <DialogPrimitive.Root open={open} onOpenChange={onOpenChange}>
      <DialogPrimitive.Trigger asChild>{trigger}</DialogPrimitive.Trigger>
      <DialogPortal>
        <DialogOverlay />
        <DialogPrimitive.Content
          ref={content}
          onOpenAutoFocus={focusFirst}
          className={`${PANEL} fixed inset-x-0 bottom-0 z-50 mx-auto max-h-[92dvh] w-full max-w-sm overflow-y-auto rounded-b-none border-b-0 p-4 data-[state=closed]:animate-out data-[state=closed]:slide-out-to-bottom data-[state=open]:animate-in data-[state=open]:slide-in-from-bottom`}
        >
          <span aria-hidden="true" className="mx-auto mb-3 block h-1.5 w-10 rounded-full bg-border" />
          <DialogTitle className="mb-3 text-center text-base font-extrabold">{title}</DialogTitle>
          <DialogDescription className="sr-only">Choose a value, then close this panel.</DialogDescription>
          {children}
        </DialogPrimitive.Content>
      </DialogPortal>
    </DialogPrimitive.Root>
  )
}
