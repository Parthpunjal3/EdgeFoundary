
import { api } from '../lib/api'

export interface Project {
  id: number
  name: string
  description: string | null
  status: string
  created_at: string
  updated_at: string
}

export interface ProjectCreate {
  name: string
  description?: string
}

export const getProjects = async (): Promise<Project[]> => {
  const response = await api.get<Project[]>('/projects/')
  return response.data
}

export const createProject = async (
  project: ProjectCreate
): Promise<Project> => {
  const response = await api.post<Project>('/projects/', project)
  return response.data
}

export const updateProject = async (
  projectId: number,
  project: ProjectCreate
): Promise<Project> => {
  const response = await api.put<Project>(
    `/projects/${projectId}`,
    project
  )
  return response.data
}

export const deleteProject = async (
  projectId: number
): Promise<void> => {
  await api.delete(`/projects/${projectId}`)
}
