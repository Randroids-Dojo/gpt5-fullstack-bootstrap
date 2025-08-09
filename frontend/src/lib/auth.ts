import { UserManager, WebStorageStateStore } from 'oidc-client-ts'

const issuer = import.meta.env.VITE_BETTER_AUTH_ISSUER as string
const clientId = import.meta.env.VITE_BETTER_AUTH_CLIENT_ID as string
const redirectUri = (import.meta.env.VITE_AUTH_REDIRECT_URI as string) || `${window.location.origin}/auth/callback`

if (!issuer || !clientId) {
  // eslint-disable-next-line no-console
  console.warn('OIDC is not configured: set VITE_BETTER_AUTH_ISSUER and VITE_BETTER_AUTH_CLIENT_ID')
}

export const userManager = new UserManager({
  authority: issuer,
  client_id: clientId,
  redirect_uri: redirectUri,
  response_type: 'code',
  scope: 'openid profile email offline_access',
  loadUserInfo: true,
  userStore: new WebStorageStateStore({ store: window.sessionStorage }),
  automaticSilentRenew: false,
})

export async function signinRedirect() {
  await userManager.signinRedirect()
}

export async function handleSigninCallback() {
  const user = await userManager.signinCallback()
  return user
}

export async function getAccessToken(): Promise<string | null> {
  const user = await userManager.getUser()
  return user?.access_token ?? null
}

export async function signoutRedirect() {
  await userManager.signoutRedirect()
}
