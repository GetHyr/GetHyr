'use client'
import { useQuery } from '@tanstack/react-query'
import { api } from '@/lib/api'

export default function ReportsPage() {
  const { data } = useQuery({ queryKey: ['outreach-stats'], queryFn: async () => (await api.get('/outreach/stats')).data })
  return (
    <main className="p-8 space-y-6">
      <h1 className="text-xl font-semibold">Reports</h1>
      <div className="bg-white p-4 rounded shadow">
        <div>Sent: {data?.sent ?? 0}</div>
        <div>Opened: {data?.opened ?? 0}</div>
        <div>Clicked: {data?.clicked ?? 0}</div>
        <div>Replied: {data?.replied ?? 0}</div>
      </div>
    </main>
  )
}