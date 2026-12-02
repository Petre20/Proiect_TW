import { MonogramSticker } from '@/components/stickers/MonogramSticker'
import { Sticker } from '@/components/stickers/Sticker'
import type { SourceOption } from '../lib/draft'

const BOLT = 'M57 8 22 55h21L37 88 76 38H55Z'

function AnySticker({ className }: { className?: string }) {
  return (
    <svg viewBox="0 0 96 96" aria-hidden="true" focusable="false" className={`sticker ${className ?? ''}`}>
      <path d={BOLT} fill="#fff" stroke="#fff" strokeWidth="12.5" strokeLinejoin="round" />
      <path d={BOLT} fill="#D8F45A" stroke="#0F3D2E" strokeWidth="3.5" strokeLinejoin="round" />
      <path d="M53 24 38 46" fill="none" stroke="#fff" strokeWidth="3" opacity="0.85" strokeLinecap="round" />
    </svg>
  )
}

export function SourceArt({ source, className }: { source: SourceOption; className?: string }) {
  if (source.kind === 'any') return <AnySticker className={className} />
  if (source.stickerKey) return <Sticker name={source.stickerKey} className={className} />
  return <MonogramSticker label={source.label} className={className} />
}
