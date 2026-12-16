
import { useEffect, useState } from 'react'
import type { FormEvent } from 'react'
import MainLayout from '../components/layout/MainLayout'
import {
  getScenarios,
  createScenario,
  updateScenario,
  deleteScenario,
  type Scenario,
} from '../services/scenarioService'
import {
  getProjects,
  type Project,
} from '../services/projectService'

const scenarioStatuses = ['draft', 'ready', 'archived']

function ScenariosPage() {
  const [scenarios, setScenarios] = useState<Scenario[]>([])
  const [projects, setProjects] = useState<Project[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [showForm, setShowForm] = useState(false)
  const [saving, setSaving] = useState(false)
  const [editingId, setEditingId] = useState<number | null>(null)
  const [deletingId, setDeletingId] = useState<number | null>(null)
  const [updatingStatusId, setUpdatingStatusId] = useState<number | null>(null)

  const [name, setName] = useState('')
  const [description, setDescription] = useState('')
  const [projectId, setProjectId] = useState('')

  const loadData = async () => {
    try {
      setError('')

      const [scenarioData, projectData] = await Promise.all([
        getScenarios(),
        getProjects(),
      ])

      setScenarios(scenarioData)
      setProjects(projectData)
    } catch {
      setError('Unable to load scenarios or projects.')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadData()
  }, [])

  const resetForm = () => {
    setName('')
    setDescription('')
    setProjectId('')
    setEditingId(null)
    setShowForm(false)
  }

  const handleEdit = (scenario: Scenario) => {
    setEditingId(scenario.id)
    setName(scenario.name)
    setDescription(scenario.description || '')
    setProjectId(String(scenario.project_id))
    setShowForm(true)
    setError('')
  }

  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault()

    if (!name.trim() || !projectId) return

    try {
      setSaving(true)
      setError('')

      if (editingId !== null) {
        await updateScenario(editingId, {
          name: name.trim(),
          description: description.trim() || undefined,
        })
      } else {
        await createScenario({
          project_id: Number(projectId),
          name: name.trim(),
          description: description.trim() || undefined,
        })
      }

      resetForm()
      await loadData()
    } catch {
      setError(
        editingId !== null
          ? 'Unable to update scenario. Please try again.'
          : 'Unable to create scenario. Please try again.'
      )
    } finally {
      setSaving(false)
    }
  }

  const handleDelete = async (scenario: Scenario) => {
    const confirmed = window.confirm(
      `Are you sure you want to delete "${scenario.name}"?`
    )

    if (!confirmed) return

    try {
      setDeletingId(scenario.id)
      setError('')

      await deleteScenario(scenario.id)
      await loadData()
    } catch {
      setError('Unable to delete scenario. Please try again.')
    } finally {
      setDeletingId(null)
    }
  }

  const handleStatusChange = async (
    scenario: Scenario,
    newStatus: string
  ) => {
    try {
      setUpdatingStatusId(scenario.id)
      setError('')

      await updateScenario(scenario.id, {
        name: scenario.name,
        description: scenario.description || undefined,
        status: newStatus,
      })

      await loadData()
    } catch {
      setError('Unable to update scenario status.')
    } finally {
      setUpdatingStatusId(null)
    }
  }

  return (
    <MainLayout>
      <div className="p-8 text-white">
        <div className="mb-8 flex items-center justify-between">
          <div>
            <p className="mb-2 text-sm text-blue-400">WORKSPACE</p>
            <h1 className="text-3xl font-bold">Scenarios</h1>
            <p className="mt-2 text-slate-400">
              Create and manage autonomous driving scenarios.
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
            disabled={projects.length === 0}
            className="rounded-lg bg-blue-600 px-5 py-3 text-sm font-semibold text-white hover:bg-blue-500 disabled:opacity-50"
          >
            {showForm ? 'Cancel' : '+ Create Scenario'}
          </button>
        </div>

        {showForm && (
          <form
            onSubmit={handleSubmit}
            className="mb-8 rounded-xl border border-slate-800 bg-slate-900 p-6"
          >
            <h2 className="mb-5 text-xl font-semibold">
              {editingId !== null ? 'Edit Scenario' : 'Create New Scenario'}
            </h2>

            <label className="mb-2 block text-sm text-slate-300">
              Select Project
            </label>

            <select
              required
              value={projectId}
              onChange={(event) => setProjectId(event.target.value)}
              disabled={editingId !== null}
              className="mb-4 w-full rounded-lg border border-slate-700 bg-slate-950 px-4 py-3 text-sm text-white outline-none focus:border-blue-500 disabled:opacity-60"
            >
              <option value="">Choose a project</option>
              {projects.map((project) => (
                <option key={project.id} value={project.id}>
                  {project.name}
                </option>
              ))}
            </select>

            <label className="mb-2 block text-sm text-slate-300">
              Scenario Name
            </label>

            <input
              required
              minLength={2}
              maxLength={150}
              value={name}
              onChange={(event) => setName(event.target.value)}
              placeholder="e.g. Urban Pedestrian Crossing"
              className="mb-4 w-full rounded-lg border border-slate-700 bg-slate-950 px-4 py-3 text-sm text-white outline-none focus:border-blue-500"
            />

            <label className="mb-2 block text-sm text-slate-300">
              Description
            </label>

            <textarea
              value={description}
              onChange={(event) => setDescription(event.target.value)}
              placeholder="Describe the driving scenario"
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
                  ? 'Update Scenario'
                  : 'Save Scenario'}
            </button>
          </form>
        )}

        {error && (
          <div className="mb-6 rounded-xl border border-red-900 bg-red-950/30 p-4 text-red-400">
            {error}
          </div>
        )}

        {loading ? (
          <p className="text-slate-400">Loading scenarios...</p>
        ) : scenarios.length === 0 ? (
          <div className="rounded-xl border border-slate-800 bg-slate-900 p-10 text-center">
            <h2 className="text-xl font-semibold">No scenarios found</h2>
          </div>
        ) : (
          <div className="grid grid-cols-1 gap-5 lg:grid-cols-2">
            {scenarios.map((scenario) => (
              <div
                key={scenario.id}
                className="rounded-xl border border-slate-800 bg-slate-900 p-6"
              >
                <div className="flex items-start justify-between gap-4">
                  <div>
                    <h2 className="text-lg font-semibold">
                      {scenario.name}
                    </h2>

                    <p className="mt-2 text-sm text-slate-400">
                      {scenario.description || 'No description provided.'}
                    </p>
                  </div>

                  <span className="rounded-full bg-blue-950 px-3 py-1 text-xs text-blue-400">
                    {scenario.status}
                  </span>
                </div>

                <div className="mt-5 border-t border-slate-800 pt-4">
                  <label className="mb-2 block text-xs text-slate-400">
                    Update Scenario Status
                  </label>

                  <select
                    value={scenario.status}
                    disabled={
                      updatingStatusId === scenario.id ||
                      deletingId !== null
                    }
                    onChange={(event) =>
                      handleStatusChange(scenario, event.target.value)
                    }
                    className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm text-white outline-none focus:border-blue-500 disabled:opacity-50"
                  >
                    {!scenarioStatuses.includes(scenario.status) && (
                      <option value={scenario.status}>
                        {scenario.status}
                      </option>
                    )}

                    {scenarioStatuses.map((status) => (
                      <option key={status} value={status}>
                        {status.charAt(0).toUpperCase() + status.slice(1)}
                      </option>
                    ))}
                  </select>

                  {updatingStatusId === scenario.id && (
                    <p className="mt-2 text-xs text-blue-400">
                      Updating status...
                    </p>
                  )}
                </div>

                <div className="mt-5 flex items-center justify-between">
                  <div>
                    <p className="text-xs text-slate-500">
                      Project #{scenario.project_id}
                    </p>
                    <p className="mt-1 text-xs text-slate-500">
                      Scenario #{scenario.id}
                    </p>
                  </div>

                  <div className="flex gap-2">
                    <button
                      onClick={() => handleEdit(scenario)}
                      disabled={
                        deletingId !== null ||
                        updatingStatusId !== null
                      }
                      className="rounded-lg border border-slate-700 px-3 py-2 text-sm text-slate-300 hover:bg-slate-800 disabled:opacity-50"
                    >
                      Edit
                    </button>

                    <button
                      onClick={() => handleDelete(scenario)}
                      disabled={
                        deletingId !== null ||
                        updatingStatusId !== null
                      }
                      className="rounded-lg border border-red-900 px-3 py-2 text-sm text-red-400 hover:bg-red-950 disabled:opacity-50"
                    >
                      {deletingId === scenario.id ? 'Deleting...' : 'Delete'}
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

export default ScenariosPage
