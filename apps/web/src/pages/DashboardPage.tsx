
import MainLayout from '../components/layout/MainLayout'

const stats = [
  { label: 'Total Projects', value: '0', detail: 'Your projects' },
  { label: 'Scenarios', value: '0', detail: 'Created scenarios' },
  { label: 'Simulations', value: '0', detail: 'Executed simulations' },
  { label: 'Evaluations', value: '0', detail: 'Completed evaluations' },
]

function DashboardPage() {
  return (
    <MainLayout>
      <div className="p-8 text-white">
        <div className="mb-8">
          <p className="mb-2 text-sm text-blue-400">
            OVERVIEW
          </p>

          <h1 className="text-3xl font-bold">
            Dashboard
          </h1>

          <p className="mt-2 text-slate-400">
            Welcome to EdgeFoundry AI Evaluation Platform.
          </p>
        </div>

        <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 xl:grid-cols-4">
          {stats.map((stat) => (
            <div
              key={stat.label}
              className="rounded-xl border border-slate-800 bg-slate-900 p-6"
            >
              <p className="text-sm text-slate-400">
                {stat.label}
              </p>

              <h2 className="my-3 text-3xl font-bold">
                {stat.value}
              </h2>

              <p className="text-xs text-slate-500">
                {stat.detail}
              </p>
            </div>
          ))}
        </div>

        <div className="mt-8 rounded-xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">
            Recent Projects
          </h2>

          <p className="mt-4 text-sm text-slate-400">
            Your recent projects will appear here.
          </p>
        </div>
      </div>
    </MainLayout>
  )
}

export default DashboardPage
