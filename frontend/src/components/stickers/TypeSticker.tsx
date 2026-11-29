import { MonogramSticker } from './MonogramSticker'
import { Sticker, type StickerProps } from './Sticker'
import { stickerKeyFor } from './lookup'

type Props = Omit<StickerProps, 'name'> & { typeName: string }

/** The sticker for an activity type by its name; a monogram when the name has no drawing. */
export function TypeSticker({ typeName, ...props }: Props) {
  const key = stickerKeyFor(typeName)
  return key ? <Sticker name={key} {...props} /> : <MonogramSticker label={typeName} {...props} />
}
