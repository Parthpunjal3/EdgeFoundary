
import type { ReactNode } from 'react'
import Sidebar from './Sidebar'
import Topbar from './Topbar'

interface MainLayoutProps {
  children: ReactNode
}

function MainLayout({ children }: MainLayoutProps) {
  return (
    <div className="flex min-h-screen bg-slate-950">
      <Sidebar />

      <div className="min-w-0 flex-1">
        <Topbar />

        <main>
          {children}
        </main>
      </div>
    </div>
  )
}

export default MainLayout
