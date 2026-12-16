
import { api } from '../lib/api'

export interface Evaluation {
  id: number
  simulation_id: number
  created_by: number
  model_name: string
  model_version: string | null
  status: string
  metrics: Record<string, unknown>
  error_message: string | null
  started_at: string | null
  completed_at: string | null
  created_at: string
  updated_at: string
}

export interface EvaluationCreate {
  simulation_id: number
  model_name: string
  model_version?: string | null
}

export async function getEvaluations(): Promise<Evaluation[]> {
  const response = await api.get('/evaluations/')
  return response.data
}

export async function getEvaluation(id: number): Promise<Evaluation> {
  const response = await api.get(`/evaluations/${id}`)
  return response.data
}

export async function createEvaluation(
  data: EvaluationCreate
): Promise<Evaluation> {
  const response = await api.post('/evaluations/', data)
  return response.data
}
