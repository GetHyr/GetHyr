import axios from 'axios'
import { useAuthStore } from '@/store/auth'

export const api = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000/api',
})

api.interceptors.request.use((config) => {
  const token = useAuthStore.getState().token
  const orgId = useAuthStore.getState().orgId
  if (token) config.headers.Authorization = `Bearer ${token}`
  if (orgId) config.headers['X-Org-Id'] = String(orgId)
  return config
})