
import axios from 'axios'

export interface HealthResponse {
  status: string
}

export const checkBackendHealth = async (): Promise<HealthResponse> => {
  const response = await axios.get<HealthResponse>(
    'http://127.0.0.1:8000/health'
  )

  return response.data
}
