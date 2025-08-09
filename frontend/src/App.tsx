import { Route, Routes, useNavigate } from 'react-router-dom'
import { useEffect } from 'react'
import { Button } from './components/ui/button'
import Login from './pages/Login'
import Dashboard from './pages/Dashboard'
import { handleSigninCallback } from './lib/auth'

function Callback() {
  const navigate = useNavigate()
  useEffect(() => {
    handleSigninCallback().then(() => navigate('/', { replace: true }))
  }, [navigate])
  return <div className="p-8">Signing in…</div>
}

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<Dashboard />} />
      <Route path="/login" element={<Login />} />
      <Route path="/auth/callback" element={<Callback />} />
      <Route path="*" element={<div className="p-8">Not found</div>} />
    </Routes>
  )
}
