# WellTrack frontend

Vite + React 19 + TypeScript, Tailwind v4, shadcn/ui, React Router (data mode), TanStack Query, Zustand.

```bash
npm install
npm run dev      # http://localhost:5173, /api is proxied to the backend on :8000
npm test         # vitest
npm run build    # typecheck + production build
npm run lint
```

- `VITE_DEV_BYPASS_AUTH=true` skips the route guards so the shell can be explored without the backend. It is `false` in `.env.example` and should stay `false` while the backend runs: with it on, a guest can open the dashboard. `.env.development` is not committed, so each person sets their own.
- Design tokens live in `src/styles/globals.css`. They mirror `design/mockups/globals.css`; never write hex values in components.
- `/styleguide` shows every building block in the active theme.
- Routes: `src/app/router.tsx`. Pages: `src/features/<name>/`. Auth forms are shared by the pages and the auth modal.

## API layer

`src/lib/http.ts` is the only place that talks to the network: an axios instance (`/api`, cookies, the
`X-Requested-With` header) whose errors are always `ApiError` (`status`, `message`, `fieldErrors` from 422 responses).
A 401 outside the session probes opens the "session expired" modal.

`src/api/schema.d.ts` is generated from the backend's OpenAPI schema. With the backend running on :8000, run
`npm run gen:api` after a backend change and commit the result. A feature's `types.ts` aliases the schemas it needs
(`Goal = components['schemas']['GoalOutput']`) instead of redeclaring them. `openapi-typescript` is run through `npx`
because its latest release only supports TypeScript 5.

Each feature owns its calls in four files:

| File | Holds | Example |
|---|---|---|
| `types.ts` | request and response shapes, aliased from the generated schema | `Goal`, `GoalInput` |
| `api.ts` | plain async functions, no React | `habitsApi.list(params, signal)` |
| `queries.ts` | a key factory and `queryOptions` | `habitKeys.list(params)`, `habitsQuery(params)` |
| `mutations.ts` | `useMutation` hooks that update or invalidate the cache | `useCreateHabit()` |

- Components never import `http` or `api.ts`; they use `useQuery(habitsQuery(...))` or a mutation hook.
- Keys are built only through the factory (`habitKeys.all` → `lists()` → `list(params)` → `detail(id)`), so
  `invalidateQueries({ queryKey: habitKeys.lists() })` hits exactly the right entries.
- `queryOptions` objects work in components, in route guards (`ensureQueryData`) and in prefetching.
- When a mutation affects another feature (ticking a habit moves goals and the dashboard), invalidate that feature's
  keys in the mutation's `onSuccess`.

`features/auth` is the reference implementation.

Failures no form can explain (offline, 429, 5xx) get a global toast from `src/app/query-client.ts`. Mutations change the
cached data at once through `lib/optimistic.ts` and roll back on error.

## Structure

```
src/
  app/          router, layouts, route guards, query client, providers, session and connection watchers
  features/     one folder per screen (see below); pages export `Component` and are loaded with route `lazy`
  components/   ui/ (shadcn), form/ (TextField, PasswordField), pickers/, stickers/, brand/, small shared pieces
  lib/          http, optimistic, forms, dates, format, utils: plain code, no screens
  hooks/        use-media-query, use-query-params, use-cooldown, use-hide-on-scroll
  stores/       Zustand: auth-modal (login / sign-up / session-expired dialog), habit-stickers (persisted)
  api/          schema.d.ts, generated from the backend
  test/         vitest setup and an msw server
```

| Feature | State |
|---|---|
| `auth` | Built: login, register, verify email, resend, Google, modal and page variants |
| `dashboard`, `activities`, `habits`, `goals` | Built. Goals can be created, edited, paused and deleted |
| `settings` | Built: `/settings` with Profile, Appearance and Account. No password change (needs a backend endpoint) |
| `landing`, `not-found`, `styleguide` | Built |
| `statistics`, `learn`, `import-export`, `onboarding`, `admin` | Placeholder pages |

Settings is a layout route (`SettingsLayout`) with one child route per section. Below 1024px the list and a section
never show together (each section has a back link); from 1024px they sit side by side. A new section is a component, a
child route and an entry in the list in `SettingsLayout.tsx`.

## Stickers and generated art

The hand-drawn art lives in `design/mockups/*.py`. `python3 sticker_export.py` (in `design/mockups/`) writes
`components/stickers/sticker-data.ts`, `sticker-effects.css`, `components/pickers/picker-art.ts`,
`features/not-found/art.ts` and `features/settings/art.ts`. Never edit those by hand; change the Python and run the
export.

## Stack

React 19, TypeScript, Vite, React Router (data mode), TanStack Query, Zustand, axios, react-hook-form + zod, Tailwind v4
with shadcn/Radix, `next-themes` (light, dark, system), Sonner, lucide-react. Tests: Vitest, Testing Library, msw.
`recharts`, `motion` and `canvas-confetti` are installed for the Statistics screen and later polish but are not used
yet.
