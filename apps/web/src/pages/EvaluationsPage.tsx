
import { useEffect, useState } from 'react'
import type { FormEvent } from 'react'
import MainLayout from '../components/layout/MainLayout'
import {
  getEvaluations,
  createEvaluation,
  type Evaluation,
} from '../services/evaluationService'
import {
  getSimulations,
  type Simulation,
} from '../services/simulationService'

function EvaluationsPage() {
  const [evaluations, setEvaluations] = useState<Evaluation[]>([])
  const [simulations, setSimulations] = useState<Simulation[]>([])
  const [simulationId, setSimulationId] = useState('')
  const [modelName, setModelName] = useState('')
  const [modelVersion, setModelVersion] = useState('')
  const [loading, setLoading] = useState(true)
  const [creating, setCreating] = useState(false)
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')

  async function loadData() {
    try {
      setError('')

      const [evaluationData, simulationData] = await Promise.all([
        getEvaluations(),
        getSimulations(),
      ])

      setEvaluations(evaluationData)
      setSimulations(simulationData)
    } catch {
      setError('Failed to load evaluations. Please check your login.')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    void loadData()
  }, [])

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    setError('')
    setSuccess('')

    if (!simulationId) {
      setError('Please select a simulation.')
      return
    }

    try {
      setCreating(true)

      await createEvaluation({
        simulation_id: Number(simulationId),
        model_name: modelName,
        model_version: modelVersion || null,
      })

      setSimulationId('')
      setModelName('')
      setModelVersion('')
      setSuccess('Evaluation record created successfully.')

      await loadData()
    } catch {
      setError('Failed to create evaluation. Please check your inputs.')
    } finally {
      setCreating(false)
    }
  }

  function statusClass(status: string) {
    switch (status.toLowerCase()) {
      case 'completed':
        return 'bg-green-100 text-green-700'
      case 'failed':
        return 'bg-red-100 text-red-700'
      case 'running':
        return 'bg-blue-100 text-blue-700'
      default:
        return 'bg-yellow-100 text-yellow-700'
    }
  }

  return (
    <MainLayout>
      <div className="space-y-6">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Evaluations</h1>
          <p className="mt-1 text-sm text-gray-500">
            Create and manage AI model evaluation records.
          </p>
        </div>

        {error && (
          <div className="rounded-lg bg-red-50 p-3 text-sm text-red-700">
            {error}
          </div>
        )}

        {success && (
          <div className="rounded-lg bg-green-50 p-3 text-sm text-green-700">
            {success}
          </div>
        )}

        <div className="rounded-xl border border-gray-200 bg-white p-6">
          <h2 className="mb-5 text-lg font-semibold text-gray-900">
            Create New Evaluation
          </h2>

          <form onSubmit={handleSubmit} className="space-y-4">
            <div>
              <label className="mb-1 block text-sm font-medium text-gray-700">
                Select Simulation
              </label>
              <select
                required
                value={simulationId}
                onChange={(event) => setSimulationId(event.target.value)}
                className="w-full rounded-lg border border-gray-300 px-3 py-2 outline-none focus:border-blue-500"
              >
                <option value="">Choose a simulation</option>
                {simulations.map((simulation) => (
                  <option key={simulation.id} value={simulation.id}>
                    {simulation.name} (#{simulation.id})
                  </option>
                ))}
              </select>
            </div>

            <div className="grid gap-4 md:grid-cols-2">
              <div>
                <label className="mb-1 block text-sm font-medium text-gray-700">
                  Model Name
                </label>
                <input
                  type="text"
                  required
                  minLength={2}
                  maxLength={150}
                  value={modelName}
                  onChange={(event) => setModelName(event.target.value)}
                  placeholder="e.g. YOLOv8"
                  className="w-full rounded-lg border border-gray-300 px-3 py-2 outline-none focus:border-blue-500"
                />
              </div>

              <div>
                <label className="mb-1 block text-sm font-medium text-gray-700">
                  Model Version (Optional)
                </label>
                <input
                  type="text"
                  maxLength={100}
                  value={modelVersion}
                  onChange={(event) => setModelVersion(event.target.value)}
                  placeholder="e.g. 1.0"
                  className="w-full rounded-lg border border-gray-300 px-3 py-2 outline-none focus:border-blue-500"
                />
              </div>
            </div>

            <button
              type="submit"
              disabled={creating || simulations.length === 0}
              className="rounded-lg bg-blue-600 px-5 py-2.5 text-sm font-medium text-white hover:bg-blue-700 disabled:cursor-not-allowed disabled:opacity-50"
            >
              {creating ? 'Creating...' : 'Create Evaluation'}
            </button>

            {simulations.length === 0 && !loading && (
              <p className="text-sm text-gray-500">
                Create a simulation first before creating an evaluation.
              </p>
            )}
          </form>
        </div>

        <div className="rounded-xl border border-gray-200 bg-white">
          <div className="border-b border-gray-200 p-6">
            <h2 className="text-lg font-semibold text-gray-900">
              All Evaluations
            </h2>
          </div>

          {loading ? (
            <p className="p-6 text-sm text-gray-500">
              Loading evaluations...
            </p>
          ) : evaluations.length === 0 ? (
            <p className="p-6 text-sm text-gray-500">
              No evaluations found. Create your first evaluation above.
            </p>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full text-left text-sm">
                <thead className="bg-gray-50 text-gray-600">
                  <tr>
                    <th className="px-6 py-3 font-medium">Model</th>
                    <th className="px-6 py-3 font-medium">Simulation ID</th>
                    <th className="px-6 py-3 font-medium">Version</th>
                    <th className="px-6 py-3 font-medium">Status</th>
                    <th className="px-6 py-3 font-medium">Created</th>
                  </tr>
                </thead>

                <tbody className="divide-y divide-gray-100">
                  {evaluations.map((evaluation) => (
                    <tr key={evaluation.id}>
                      <td className="px-6 py-4 font-medium text-gray-900">
                        {evaluation.model_name}
                      </td>

                      <td className="px-6 py-4 text-gray-600">
                        #{evaluation.simulation_id}
                      </td>

                      <td className="px-6 py-4 text-gray-600">
                        {evaluation.model_version || 'N/A'}
                      </td>

                      <td className="px-6 py-4">
                        <span
                          className={`rounded-full px-3 py-1 text-xs font-medium ${statusClass(evaluation.status)}`}
                        >
                          {evaluation.status}
                        </span>
                      </td>

                      <td className="px-6 py-4 text-gray-600">
                        {new Date(evaluation.created_at).toLocaleDateString()}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      </div>
    </MainLayout>
  )
}

export default EvaluationsPage
