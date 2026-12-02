import { Navigate, useLocation } from 'react-router'
import { GoalsReached } from './components/GoalsReached'
import { isReachedState } from './lib/reached'

/** Only a log sends people here. Opened any other way there is nothing to celebrate. */
export function Component() {
  const { state } = useLocation()
  if (!isReachedState(state)) return <Navigate to="/goals" replace />
  return <GoalsReached goals={state.goals} what={state.what} />
}
