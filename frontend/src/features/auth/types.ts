import type { components } from '@/api/schema'

type Schemas = components['schemas']

export type User = Schemas['UserOutput']
export type LoginInput = Schemas['LoginInput']
export type RegisterInput = Schemas['RegisterInput']
export type Message = Schemas['MessageOutput']
