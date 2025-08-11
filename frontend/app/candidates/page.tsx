'use client'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { api } from '@/lib/api'
import { useState } from 'react'

export default function CandidatesPage() {
  const qc = useQueryClient()
  const { data } = useQuery({ queryKey: ['candidates'], queryFn: async () => (await api.get('/candidates/')).data })
  const [full_name, setName] = useState('')
  const [email, setEmail] = useState('')
  const create = useMutation({
    mutationFn: async () => api.post('/candidates/', { full_name, email }),
    onSuccess: () => { setName(''); setEmail(''); qc.invalidateQueries({ queryKey: ['candidates'] }) },
  })
  return (
    <main className="p-8 space-y-6">
      <h1 className="text-xl font-semibold">Candidates</h1>
      <div className="bg-white p-4 rounded shadow space-y-2">
        <input className="border p-2 w-full" placeholder="Full name" value={full_name} onChange={e => setName(e.target.value)} />
        <input className="border p-2 w-full" placeholder="Email" value={email} onChange={e => setEmail(e.target.value)} />
        <button className="px-3 py-2 bg-blue-600 text-white rounded" onClick={() => create.mutate()} disabled={create.isPending}>Create</button>
      </div>
      <ul className="grid gap-3">
        {(data || []).map((c: any) => (
          <li key={c.id} className="bg-white p-4 rounded shadow">
            <div className="font-medium">{c.full_name} <span className="text-gray-500">{c.email}</span></div>
          </li>
        ))}
      </ul>
    </main>
  )
}