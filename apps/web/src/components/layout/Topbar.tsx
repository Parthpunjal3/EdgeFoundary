
function Topbar() {
  return (
    <header className="flex h-20 items-center justify-between border-b border-slate-800 bg-slate-950 px-8">
      <div>
        <p className="text-sm text-slate-400">
          Workspace / Overview
        </p>
      </div>

      <div className="flex items-center gap-5">
        <input
          type="text"
          placeholder="Search anything..."
          className="w-64 rounded-lg border border-slate-800 bg-slate-900 px-4 py-2 text-sm text-white outline-none placeholder:text-slate-500 focus:border-blue-500"
        />

        <button className="text-xl text-slate-400 hover:text-white">
          ♧
        </button>

        <div className="flex items-center gap-3 border-l border-slate-800 pl-5">
          <div className="flex h-9 w-9 items-center justify-center rounded-full bg-blue-600 font-semibold text-white">
            P
          </div>

          <div>
            <p className="text-sm font-medium text-white">
              Project Admin
            </p>
            <p className="text-xs text-slate-500">
              Administrator
            </p>
          </div>
        </div>
      </div>
    </header>
  )
}

export default Topbar
