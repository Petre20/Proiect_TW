/** The small keycap every picker button shares: days, hours, minutes and the arrows. */
export const KEYCAP =
  'cursor-pointer rounded-xl bg-control font-display font-bold text-foreground shadow-[0_3px_0_var(--control-edge),inset_0_0_0_2px_var(--border)] outline-offset-2 transition-[transform,box-shadow,background-color] duration-100 enabled:hover:-translate-y-px enabled:hover:shadow-[0_4px_0_var(--control-edge),inset_0_0_0_2px_var(--ring)] enabled:active:translate-y-0.5 enabled:active:shadow-[inset_0_0_0_2px_var(--border)] disabled:cursor-not-allowed'

/** Added on top of KEYCAP for the picked day, hour or minute. */
export const KEYCAP_ON =
  'bg-volt text-brand-ink shadow-[0_3px_0_var(--brand-ink),inset_0_0_0_2px_var(--brand-ink)] enabled:hover:shadow-[0_4px_0_var(--brand-ink),inset_0_0_0_2px_var(--brand-ink)] enabled:active:shadow-[inset_0_0_0_2px_var(--brand-ink)]'
