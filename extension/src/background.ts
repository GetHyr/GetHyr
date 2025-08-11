chrome.runtime.onInstalled.addListener(() => {
  chrome.contextMenus.create({ id: 'hyros_add', title: 'Add to HyrOS', contexts: ['selection', 'page'] })
})

async function sendToBackend(payload: any) {
  const { apiKey, orgId } = await chrome.storage.sync.get(['apiKey', 'orgId'])
  if (!apiKey || !orgId) throw new Error('Missing API key/org')
  const res = await fetch('https://your-backend-domain/api/extension/ingest', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'X-Extension-Api-Key': apiKey },
    body: JSON.stringify({ ...payload, organization_id: orgId })
  })
  if (!res.ok) throw new Error('Failed to sync')
  return await res.json()
}

async function queuePayload(payload: any) {
  const key = 'queue'
  const current = (await chrome.storage.local.get([key]))[key] || []
  current.push({ payload, ts: Date.now() })
  await chrome.storage.local.set({ [key]: current })
}

async function flushQueue() {
  const key = 'queue'
  const current = (await chrome.storage.local.get([key]))[key] || []
  const remaining = []
  for (const item of current) {
    try { await sendToBackend(item.payload) } catch { remaining.push(item) }
  }
  await chrome.storage.local.set({ [key]: remaining })
}

chrome.contextMenus.onClicked.addListener(async (info, tab) => {
  const payload = { source: 'extension', url: info.pageUrl, selected_text: info.selectionText }
  try { await sendToBackend(payload) } catch { await queuePayload(payload) }
})

chrome.alarms.create('flush', { periodInMinutes: 1 })
chrome.alarms.onAlarm.addListener((a) => { if (a.name === 'flush') flushQueue() })