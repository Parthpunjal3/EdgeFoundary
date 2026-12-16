
import { useEffect, useState } from 'react'
import type { FormEvent } from 'react'
import MainLayout from '../components/layout/MainLayout'
import {
  getProjects,
  createProject,
  updateProject,
  deleteProject,
  type Project,
} from '../services/projectService'

function ProjectsPage() {
  const [projects, setProjects] = useState<Project[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [showForm, setShowForm] = useState(false)
  const [saving, setSaving] = useState(false)
  const [editingId, setEditingId] = useState<number | null>(null)
  const [deletingId, setDeletingId] = useState<number | null>(null)

  const [name, setName] = useState('')
  const [description, setDescription] = useState('')

  const loadProjects = async () => {
    try {
      setError('')
      const data = await getProjects()
      setProjects(data)
    } catch {
      setError('Unable to load projects. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadProjects()
  }, [])

  const resetForm = () => {
    setName('')
    setDescription('')
    setEditingId(null)
    setShowForm(false)
  }

  const handleEdit = (project: Project) => {
    setEditingId(project.id)
    setName(project.name)
    setDescription(project.description || '')
    setShowForm(true)
    setError('')
  }

  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault()

    if (!name.trim()) return

    try {
      setSaving(true)
      setError('')

      const projectData = {
        name: name.trim(),
        description: description.trim() || undefined,
      }

      if (editingId !== null) {
        await updateProject(editingId, projectData)
      } else {
        await createProject(projectData)
      }

      resetForm()
      await loadProjects()
    } catch {
      setError(
        editingId !== null
          ? 'Unable to update project. Please try again.'
          : 'Unable to create project. Please try again.'
      )
    } finally {
      setSaving(false)
    }
  }

  const handleDelete = async (project: Project) => {
    const confirmed = window.confirm(
      `Are you sure you want to delete "${project.name}"?`
    )

    if (!confirmed) return

    try {
      setDeletingId(project.id)
      setError('')

      await deleteProject(project.id)
      await loadProjects()
    } catch {
      setError('Unable to delete project. Please try again.')
    } finally {
      setDeletingId(null)
    }
  }

  return (
    <MainLayout>
      <div className="p-8 text-white">
        <div className="mb-8 flex items-center justify-between">
          <div>
            <p className="mb-2 text-sm text-blue-400">WORKSPACE</p>
            <h1 className="text-3xl font-bold">Projects</h1>
            <p className="mt-2 text-slate-400">
              Create and manage your AI evaluation projects.
            </p>
          </div>

          <button
            onClick={() => {
              if (showForm) {
                resetForm()
              } else {
                resetForm()
                setShowForm(true)
              }
            }}
            className="rounded-lg bg-blue-600 px-5 py-3 text-sm font-semibold text-white hover:bg-blue-500"
          >
            {showForm ? 'Cancel' : '+ Create Project'}
          </button>
        </div>

        {showForm && (
          <form
            onSubmit={handleSubmit}
            className="mb-8 rounded-xl border border-slate-800 bg-slate-900 p-6"
          >
            <h2 className="mb-5 text-xl font-semibold">
              {editingId !== null ? 'Edit Project' : 'Create New Project'}
            </h2>

            <label className="mb-2 block text-sm text-slate-300">
              Project Name
            </label>

            <input
              required
              minLength={2}
              maxLength={150}
              value={name}
              onChange={(event) => setName(event.target.value)}
              placeholder="e.g. Autonomous Driving Evaluation"
              className="mb-4 w-full rounded-lg border border-slate-700 bg-slate-950 px-4 py-3 text-sm text-white outline-none focus:border-blue-500"
            />

            <label className="mb-2 block text-sm text-slate-300">
              Description
            </label>

            <textarea
              value={description}
              onChange={(event) => setDescription(event.target.value)}
              placeholder="Describe your project"
              rows={3}
              className="mb-5 w-full rounded-lg border border-slate-700 bg-slate-950 px-4 py-3 text-sm text-white outline-none focus:border-blue-500"
            />

            <button
              type="submit"
              disabled={saving}
              className="rounded-lg bg-blue-600 px-5 py-3 text-sm font-semibold text-white hover:bg-blue-500 disabled:opacity-50"
            >
              {saving
                ? 'Saving...'
                : editingId !== null
                  ? 'Update Project'
                  : 'Save Project'}
            </button>
          </form>
        )}

        {error && (
          <div className="mb-6 rounded-xl border border-red-900 bg-red-950/30 p-4 text-red-400">
            {error}
          </div>
        )}

        {loading ? (
          <p className="text-slate-400">Loading projects...</p>
        ) : projects.length === 0 ? (
          <div className="rounded-xl border border-slate-800 bg-slate-900 p-10 text-center">
            <h2 className="text-xl font-semibold">No projects found</h2>
            <p className="mt-2 text-sm text-slate-400">
              Create your first project to get started.
            </p>
          </div>
        ) : (
          <div className="grid grid-cols-1 gap-5 lg:grid-cols-2">
            {projects.map((project) => (
              <div
                key={project.id}
                className="rounded-xl border border-slate-800 bg-slate-900 p-6"
              >
                <div className="flex items-start justify-between gap-4">
                  <div>
                    <h2 className="text-lg font-semibold">
                      {project.name}
                    </h2>

                    <p className="mt-2 text-sm text-slate-400">
                      {project.description || 'No description provided.'}
                    </p>
                  </div>

                  <span className="rounded-full bg-blue-950 px-3 py-1 text-xs text-blue-400">
                    {project.status}
                  </span>
                </div>

                <div className="mt-5 flex items-center justify-between border-t border-slate-800 pt-4">
                  <div>
                    <p className="text-xs text-slate-500">
                      Project #{project.id}
                    </p>
                    <p className="mt-1 text-xs text-slate-500">
                      Created: {new Date(project.created_at).toLocaleDateString()}
                    </p>
                  </div>

                  <div className="flex gap-2">
                    <button
                      onClick={() => handleEdit(project)}
                      disabled={deletingId !== null}
                      className="rounded-lg border border-slate-700 px-3 py-2 text-sm text-slate-300 hover:bg-slate-800 disabled:opacity-50"
                    >
                      Edit
                    </button>

                    <button
                      onClick={() => handleDelete(project)}
                      disabled={deletingId !== null}
                      className="rounded-lg border border-red-900 px-3 py-2 text-sm text-red-400 hover:bg-red-950 disabled:opacity-50"
                    >
                      {deletingId === project.id ? 'Deleting...' : 'Delete'}
                    </button>
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </MainLayout>
  )
}

export default ProjectsPage
