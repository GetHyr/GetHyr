function extractProfile(): any {
  const name = document.querySelector('h1, h2')?.textContent?.trim() || ''
  const email = (document.body.innerText.match(/[\w.-]+@[\w.-]+\.[A-Za-z]{2,}/) || [])[0] || ''
  const location = (document.body.innerText.match(/Location[:\s]+(.+)/i) || [])[1] || ''
  const links = Array.from(document.querySelectorAll('a'))
    .map(a => (a as HTMLAnchorElement).href)
    .filter(h => /github|twitter|dribbble|angel|medium|portfolio|linkedin/i.test(h))
  return { name, email, location, social_links: { links } }
}

async function captureAndSend() {
  const payload = extractProfile()
  try {
    await chrome.runtime.sendMessage({ type: 'HYROS_CAPTURE', payload })
  } catch {}
}

captureAndSend()