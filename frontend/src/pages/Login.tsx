import { Button } from '@/components/ui/button'
import { signinRedirect } from '@/lib/auth'

export default function Login() {
  return (
    <div className="min-h-screen flex items-center justify-center p-6">
      <div className="max-w-sm w-full space-y-6">
        <h1 className="text-2xl font-semibold text-center">Welcome</h1>
        <p className="text-center text-gray-600">Sign in or sign up to continue.</p>
        <Button className="w-full" onClick={() => signinRedirect()}>Continue with Better Auth</Button>
      </div>
    </div>
  )
}
