import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import { fetchCounter, fetchMe, incrementCounter, updateMe } from '@/lib/api'
import { getAccessToken, signinRedirect, signoutRedirect } from '@/lib/auth'

export default function Dashboard() {
  const navigate = useNavigate()
  const [tokenChecked, setTokenChecked] = useState(false)

  useEffect(() => {
    getAccessToken().then((t) => {
      if (!t) navigate('/login', { replace: true })
      else setTokenChecked(true)
    })
  }, [navigate])

  const meQuery = useQuery({
    queryKey: ['me'],
    queryFn: fetchMe,
    enabled: tokenChecked,
  })

  const counterQuery = useQuery({
    queryKey: ['counter'],
    queryFn: fetchCounter,
    enabled: tokenChecked,
    refetchInterval: 5000,
  })

  const qc = useQueryClient()
  const inc = useMutation({
    mutationFn: incrementCounter,
    onSuccess: () => qc.invalidateQueries({ queryKey: ['counter'] }),
  })

  const updateName = useMutation({
    mutationFn: (display_name: string | null) => updateMe(display_name),
    onSuccess: () => qc.invalidateQueries({ queryKey: ['me'] }),
  })

  if (!tokenChecked) return <div className="p-8">Loading…</div>

  return (
    <div className="min-h-screen p-6 max-w-3xl mx-auto space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-semibold">Hello Monolith</h1>
        <div className="space-x-2">
          <Button variant="outline" onClick={() => signinRedirect()}>Switch account</Button>
          <Button variant="outline" onClick={() => signoutRedirect()}>Sign out</Button>
        </div>
      </div>

      <Card>
        <CardHeader>
          <div className="font-medium">Your profile</div>
        </CardHeader>
        <CardContent>
          {meQuery.isLoading && <div>Loading…</div>}
          {meQuery.error && <div className="text-red-600">Failed to load profile</div>}
          {meQuery.data && (
            <div className="space-y-4">
              <div className="text-sm text-gray-600">ID: {meQuery.data.id}</div>
              <div className="text-sm">Email: {meQuery.data.email ?? '—'}</div>
              <div className="flex items-center gap-2">
                <Input
                  defaultValue={meQuery.data.display_name ?? ''}
                  placeholder="Display name"
                  onBlur={(e) => updateName.mutate(e.target.value || null)}
                />
                <Button onClick={() => updateName.mutate((document.querySelector('input[placeholder="Display name"]') as HTMLInputElement)?.value || null)}>Save</Button>
              </div>
            </div>
          )}
        </CardContent>
      </Card>

      <Card>
        <CardHeader>
          <div className="font-medium">Global counter</div>
        </CardHeader>
        <CardContent>
          {counterQuery.isLoading && <div>Loading…</div>}
          {counterQuery.error && <div className="text-red-600">Failed to load counter</div>}
          {counterQuery.data && (
            <div className="flex items-center gap-4">
              <div className="text-2xl font-semibold">{counterQuery.data.value}</div>
              <Button onClick={() => inc.mutate()}>Increment</Button>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  )
}
