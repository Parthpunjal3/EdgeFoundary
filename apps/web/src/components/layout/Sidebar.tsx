
import { NavLink } from 'react-router-dom'

const navigation = [
  { name: 'Dashboard', icon: '◫', path: '/' },
  { name: 'Projects', icon: '▦', path: '/projects' },
  { name: 'Scenarios', icon: '◈', path: '/scenarios' },
  { name: 'Simulations', icon: '▷', path: '/simulations' },
  { name: 'Evaluations', icon: '◎', path: '/evaluations' },
  { name: 'Results & Reports', icon: '▤', path: null },
]

function Sidebar() {
  return (
    <aside className="flex min-h-screen w-64 flex-col border-r border-slate-800 bg-slate-950 p-5 text-white">
      <div className="mb-10">
        <h1 className="text-2xl font-bold tracking-tight">
          Edge<span className="text-blue-500">Foundry</span>
        </h1>
        <p className="mt-1 text-xs text-slate-500">
          AI Evaluation Platform
        </p>
      </div>

      <p className="mb-4 px-3 text-xs font-semibold uppercase tracking-wider text-slate-500">
        Workspace
      </p>

      <nav className="flex-1 space-y-2">
        {navigation.map((item) =>
          item.path ? (
            <NavLink
              key={item.name}
              to={item.path}
              end={item.path === '/'}
              className={({ isActive }) =>
                `flex w-full items-center gap-3 rounded-lg px-3 py-3 text-left text-sm transition ${
                  isActive
                    ? 'bg-blue-600 text-white'
                    : 'text-slate-400 hover:bg-slate-900 hover:text-white'
                }`
              }
            >
              <span className="text-lg">{item.icon}</span>
              {item.name}
            </NavLink>
          ) : (
            <button
              key={item.name}
              disabled
              title="Coming soon"
              className="flex w-full cursor-not-allowed items-center gap-3 rounded-lg px-3 py-3 text-left text-sm text-slate-600"
            >
              <span className="text-lg">{item.icon}</span>
              {item.name}
            </button>
          )
        )}
      </nav>

      <div className="border-t border-slate-800 pt-5">
        <p className="text-sm font-medium text-white">EdgeFoundry</p>
        <p className="mt-1 text-xs text-slate-500">
          Development Environment
        </p>
      </div>
    </aside>
  )
}

export default Sidebar
