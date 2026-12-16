
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'

import DashboardPage from './pages/DashboardPage'
import ProjectsPage from './pages/ProjectsPage'
import ScenariosPage from './pages/ScenariosPage'

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<DashboardPage />} />
        <Route path="/projects" element={<ProjectsPage />} />
        <Route path="/scenarios" element={<ScenariosPage />} />

        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </BrowserRouter>
  )
}

export default App
