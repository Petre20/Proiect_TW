import { useEffect } from 'react'
import { Sticker } from '@/components/stickers/Sticker'
import { usePlayEffect } from '@/components/stickers/use-play-effect'
import { Button } from '@/components/ui/button'
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle } from '@/components/ui/dialog'
import type { Goal } from '../types'

function CryingGoal() {
  const { play, fxProps } = usePlayEffect(2400)
  useEffect(() => play(), [play])
  return (
    <span {...fxProps} className="justify-self-center">
      <Sticker name="sad-goal" className="size-28 [--tilt:-4deg]" />
    </span>
  )
}

type Props = {
  goal: Goal
  open: boolean
  onCancel: () => void
  onConfirm: (goal: Goal) => void
}

export function DeleteGoalDialog({ goal, open, onCancel, onConfirm }: Props) {
  return (
    <Dialog open={open} onOpenChange={(next) => !next && onCancel()}>
      <DialogContent showCloseButton={false} className="rounded-3xl border-2 border-border p-6 text-center sm:max-w-md">
        <CryingGoal />
        <DialogHeader className="sm:text-center">
          <DialogTitle className="font-display text-2xl leading-tight font-extrabold tracking-tight">Delete this goal?</DialogTitle>
          <DialogDescription className="text-base text-pretty wrap-anywhere">
            “{goal.name}” will be gone for good. Your activities and habit ticks stay. Pausing it instead keeps your place.
          </DialogDescription>
        </DialogHeader>
        <DialogFooter className="flex-col sm:flex-col sm:justify-stretch">
          <Button size="lg" onClick={onCancel}>
            Keep my goal
          </Button>
          <Button variant="ghost" className="text-destructive-text" onClick={() => onConfirm(goal)}>
            Delete it anyway
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  )
}
