
import { api } from '../lib/api'

export interface Scenario {
  id: number
  project_id: number
  created_by: number
  name: string
  description: string | null
  status: string
  created_at: string
  updated_at: string
}

export interface ScenarioCreate {
  project_id: number
  name: string
  description?: string
}

export interface ScenarioUpdate {
  name: string
  description?: string
  status?: string
}

export const getScenarios = async (): Promise<Scenario[]> => {
  const response = await api.get<Scenario[]>('/scenarios/')
  return response.data
}

export const createScenario = async (
  scenario: ScenarioCreate
): Promise<Scenario> => {
  const response = await api.post<Scenario>('/scenarios/', scenario)
  return response.data
}

export const updateScenario = async (
  scenarioId: number,
  scenario: ScenarioUpdate
): Promise<Scenario> => {
  const response = await api.put<Scenario>(
    `/scenarios/${scenarioId}`,
    scenario
  )
  return response.data
}

export const deleteScenario = async (
  scenarioId: number
): Promise<void> => {
  await api.delete(`/scenarios/${scenarioId}`)
}
