'use client'
import { useQuery, useMutation } from '@tanstack/react-query'
import { api } from '@/lib/api'
import { useState } from 'react'

export default function OutreachPage() {
  const { data: sequences } = useQuery({ queryKey: ['sequences'], queryFn: async () => (await api.get('/outreach/sequences/')).data })
  const [sequenceId, setSequenceId] = useState<number | null>(null)
  const [candidateIds, setCandidateIds] = useState('')
  const send = useMutation({
    mutationFn: async () => api.post('/outreach/send', { sequence_id: sequenceId, candidate_ids: candidateIds.split(',').map((s)=>Number(s.trim())) }),
  })
  return (
    <main className="p-8 space-y-6">
      <h1 className="text-xl font-semibold">Outreach</h1>
      <div className="bg-white p-4 rounded shadow space-y-2">
        <select className="border p-2 w-full" onChange={e=>setSequenceId(Number(e.target.value))}>
          <option value="">Select Sequence</option>
          {(sequences||[]).map((s:any)=>(<option key={s.id} value={s.id}>{s.name}</option>))}
        </select>
        <input className="border p-2 w-full" placeholder="Candidate IDs comma separated" value={candidateIds} onChange={e=>setCandidateIds(e.target.value)} />
        <button className="px-3 py-2 bg-blue-600 text-white rounded" onClick={()=>send.mutate()} disabled={send.isPending}>Send</button>
      </div>
    </main>
  )
}