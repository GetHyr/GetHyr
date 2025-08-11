'use client'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { api } from '@/lib/api'
import { useState } from 'react'

export default function JobsPage() {
  const qc = useQueryClient()
  const { data } = useQuery({ queryKey: ['jobs'], queryFn: async () => (await api.get('/jobs/')).data })
  const [title, setTitle] = useState('')
  const [description, setDescription] = useState('')
  const create = useMutation({
    mutationFn: async () => api.post('/jobs/', { title, description }),
    onSuccess: () => { setTitle(''); setDescription(''); qc.invalidateQueries({ queryKey: ['jobs'] }) },
  })
  return (
    <main className="p-8 space-y-6">
      <h1 className="text-xl font-semibold">Jobs</h1>
      <div className="bg-white p-4 rounded shadow space-y-2">
        <input className="border p-2 w-full" placeholder="Title" value={title} onChange={e => setTitle(e.target.value)} />
        <textarea className="border p-2 w-full" placeholder="Description" value={description} onChange={e => setDescription(e.target.value)} />
        <button className="px-3 py-2 bg-blue-600 text-white rounded" onClick={() => create.mutate()} disabled={create.isPending}>Create</button>
      </div>
      <ul className="grid gap-3">
        {(data || []).map((j: any) => (
          <li key={j.id} className="bg-white p-4 rounded shadow">
            <div className="font-medium">{j.title}</div>
            <div className="text-sm text-gray-600">Skills: {j.skills?.join(', ')}</div>
          </li>
        ))}
      </ul>
    </main>
  )
}