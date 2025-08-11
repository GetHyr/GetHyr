import { create } from 'zustand'

interface AuthState {
  token: string | null
  orgId: number | null
  setToken: (t: string | null) => void
  setOrgId: (id: number | null) => void
}

export const useAuthStore = create<AuthState>((set) => ({
  token: null,
  orgId: null,
  setToken: (t) => set({ token: t }),
  setOrgId: (id) => set({ orgId: id }),
}))