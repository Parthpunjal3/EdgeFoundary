
import { useEffect, useState } from 'react'
import type { FormEvent } from 'react'
import MainLayout from '../components/layout/MainLayout'
import {
  getSimulations,
  createSimulation,
  type Simulation,
} from '../services/simulationService'
import {
  getScenarios,
  type Scenario,
} from '../services/scenarioService'

function SimulationsPage() {
  const [simulations, setSimulations] = useState<Simulation[]>([])
  const [scenarios, setScenarios] = useState<Scenario[]>([])
  const [name, setName] = useState('')
  const [scenarioId, setScenarioId] = useState('')
  const [map, setMap] = useState('Town01')
  const [weather, setWeather] = useState('ClearNoon')
  const [duration, setDuration] = useState(60)
  const [loading, setLoading] = useState(true)
  const [creating, setCreating] = useState(false)
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')

  async function loadData() {
    try {
      setError('')
      const [simulationData, scenarioData] = await Promise.all([
        getSimulations(),
        getScenarios(),
      ])

      setSimulations(simulationData)
      setScenarios(scenarioData)
    } catch {
      setError('Failed to load simulations. Please check your login.')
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

    if (!scenarioId) {
      setError('Please select a scenario.')
      return
    }

    try {
      setCreating(true)

      await createSimulation({
        scenario_id: Number(scenarioId),
        name,
        configuration: {
          environment: 'CARLA',
          map,
          weather,
          duration,
        },
      })

      setName('')
      setScenarioId('')
      setMap('Town01')
      setWeather('ClearNoon')
      setDuration(60)
      setSuccess('Simulation created successfully.')

      await loadData()
    } catch {
      setError('Failed to create simulation. Please check your inputs.')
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
          <h1 className="text-2xl font-bold text-gray-900">Simulations</h1>
          <p className="mt-1 text-sm text-gray-500">
            Create and manage your autonomous driving simulations.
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
            Create New Simulation
          </h2>

          <form onSubmit={handleSubmit} className="space-y-4">
            <div>
              <label className="mb-1 block text-sm font-medium text-gray-700">
                Simulation Name
              </label>
              <input
                type="text"
                required
                minLength={2}
                maxLength={150}
                value={name}
                onChange={(event) => setName(event.target.value)}
                placeholder="Enter simulation name"
                className="w-full rounded-lg border border-gray-300 px-3 py-2 outline-none focus:border-blue-500"
              />
            </div>

            <div>
              <label className="mb-1 block text-sm font-medium text-gray-700">
                Select Scenario
              </label>
              <select
                required
                value={scenarioId}
                onChange={(event) => setScenarioId(event.target.value)}
                className="w-full rounded-lg border border-gray-300 px-3 py-2 outline-none focus:border-blue-500"
              >
                <option value="">Choose a scenario</option>
                {scenarios.map((scenario) => (
                  <option key={scenario.id} value={scenario.id}>
                    {scenario.name}
                  </option>
                ))}
              </select>
            </div>

            <div className="grid gap-4 md:grid-cols-3">
              <div>
                <label className="mb-1 block text-sm font-medium text-gray-700">
                  CARLA Map
                </label>
                <select
                  value={map}
                  onChange={(event) => setMap(event.target.value)}
                  className="w-full rounded-lg border border-gray-300 px-3 py-2"
                >
                  <option value="Town01">Town01</option>
                  <option value="Town02">Town02</option>
                  <option value="Town03">Town03</option>
                  <option value="Town04">Town04</option>
                  <option value="Town05">Town05</option>
                </select>
              </div>

              <div>
                <label className="mb-1 block text-sm font-medium text-gray-700">
                  Weather
                </label>
                <select
                  value={weather}
                  onChange={(event) => setWeather(event.target.value)}
                  className="w-full rounded-lg border border-gray-300 px-3 py-2"
                >
                  <option value="ClearNoon">Clear Noon</option>
                  <option value="CloudyNoon">Cloudy Noon</option>
                  <option value="WetNoon">Wet Noon</option>
                  <option value="HardRainNoon">Hard Rain</option>
                  <option value="ClearSunset">Clear Sunset</option>
                </select>
              </div>

              <div>
                <label className="mb-1 block text-sm font-medium text-gray-700">
                  Duration (seconds)
                </label>
                <input
                  type="number"
                  min={1}
                  max={3600}
                  required
                  value={duration}
                  onChange={(event) =>
                    setDuration(Number(event.target.value))
                  }
                  className="w-full rounded-lg border border-gray-300 px-3 py-2"
                />
              </div>
            </div>

            <button
              type="submit"
              disabled={creating || scenarios.length === 0}
              className="rounded-lg bg-blue-600 px-5 py-2.5 text-sm font-medium text-white hover:bg-blue-700 disabled:cursor-not-allowed disabled:opacity-50"
            >
              {creating ? 'Creating...' : 'Create Simulation'}
            </button>

            {scenarios.length === 0 && !loading && (
              <p className="text-sm text-gray-500">
                Create a scenario first before creating a simulation.
              </p>
            )}
          </form>
        </div>

        <div className="rounded-xl border border-gray-200 bg-white">
          <div className="border-b border-gray-200 p-6">
            <h2 className="text-lg font-semibold text-gray-900">
              All Simulations
            </h2>
          </div>

          {loading ? (
            <p className="p-6 text-sm text-gray-500">Loading simulations...</p>
          ) : simulations.length === 0 ? (
            <p className="p-6 text-sm text-gray-500">
              No simulations found. Create your first simulation above.
            </p>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full text-left text-sm">
                <thead className="bg-gray-50 text-gray-600">
                  <tr>
                    <th className="px-6 py-3 font-medium">Name</th>
                    <th className="px-6 py-3 font-medium">Scenario ID</th>
                    <th className="px-6 py-3 font-medium">Map</th>
                    <th className="px-6 py-3 font-medium">Status</th>
                    <th className="px-6 py-3 font-medium">Created</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-gray-100">
                  {simulations.map((simulation) => (
                    <tr key={simulation.id}>
                      <td className="px-6 py-4 font-medium text-gray-900">
                        {simulation.name}
                      </td>
                      <td className="px-6 py-4 text-gray-600">
                        #{simulation.scenario_id}
                      </td>
                      <td className="px-6 py-4 text-gray-600">
                        {String(simulation.configuration.map ?? 'N/A')}
                      </td>
                      <td className="px-6 py-4">
                        <span
                          className={`rounded-full px-3 py-1 text-xs font-medium ${statusClass(simulation.status)}`}
                        >
                          {simulation.status}
                        </span>
                      </td>
                      <td className="px-6 py-4 text-gray-600">
                        {new Date(simulation.created_at).toLocaleDateString()}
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

export default SimulationsPage
