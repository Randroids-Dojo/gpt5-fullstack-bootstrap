const API_URL = import.meta.env.VITE_API_URL as string

async function authFetch(path: string, init: RequestInit = {}) {
  const { getAccessToken } = await import('./auth')
  const token = await getAccessToken()
  const headers = new Headers(init.headers)
  if (token) headers.set('Authorization', `Bearer ${token}`)
  headers.set('Content-Type', 'application/json')
  const res = await fetch(`${API_URL}${path}`, { ...init, headers })
  if (!res.ok) {
    const text = await res.text()
    throw new Error(text || res.statusText)
  }
  return res
}

export async function fetchMe() {
  const res = await authFetch('/api/me')
  return res.json()
}

export async function updateMe(display_name: string | null) {
  const res = await authFetch('/api/me', {
    method: 'PUT',
    body: JSON.stringify({ display_name }),
  })
  return res.json()
}

export async function fetchCounter() {
  const res = await authFetch('/api/counter')
  return res.json() as Promise<{ value: number }>
}

export async function incrementCounter() {
  const res = await authFetch('/api/counter/increment', { method: 'POST' })
  return res.json() as Promise<{ value: number }>
}
