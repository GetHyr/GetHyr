import React, { useEffect, useState } from 'react'
import { createRoot } from 'react-dom/client'

function Popup() {
  const [apiKey, setApiKey] = useState('')
  const [orgId, setOrgId] = useState('')
  const [status, setStatus] = useState('')

  useEffect(() => {
    chrome.storage.sync.get(['apiKey', 'orgId'], (res) => {
      if (res.apiKey) setApiKey(res.apiKey)
      if (res.orgId) setOrgId(String(res.orgId))
    })
  }, [])

  const save = () => {
    chrome.storage.sync.set({ apiKey, orgId: Number(orgId) }, () => setStatus('Saved'))
  }

  return (
    <div className="p-3 w-80 space-y-2">
      <h1 className="font-semibold">HyrOS ATS</h1>
      <input className="border p-1 w-full" placeholder="Extension API Key" value={apiKey} onChange={e=>setApiKey(e.target.value)} />
      <input className="border p-1 w-full" placeholder="Organization ID" value={orgId} onChange={e=>setOrgId(e.target.value)} />
      <button className="bg-blue-600 text-white px-3 py-1 rounded" onClick={save}>Save</button>
      <div className="text-sm text-gray-600">{status}</div>
    </div>
  )
}

createRoot(document.getElementById('root')!).render(<Popup />)