
import { api } from '../lib/api'

export interface Simulation {
  id: number
  scenario_id: number
  created_by: number
  name: string
  status: string
  configuration: Record<string, unknown>
  started_at: string | null
  completed_at: string | null
  error_message: string | null
  created_at: string
  updated_at: string
}

export interface SimulationCreate {
  scenario_id: number
  name: string
  configuration: Record<string, unknown>
}

export async function getSimulations(): Promise<Simulation[]> {
  const response = await api.get('/simulations/')
  return response.data
}

export async function getSimulation(id: number): Promise<Simulation> {
  const response = await api.get(`/simulations/${id}`)
  return response.data
}

export async function createSimulation(
  data: SimulationCreate
): Promise<Simulation> {
  const response = await api.post('/simulations/', data)
  return response.data
}
