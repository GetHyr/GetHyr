import Link from 'next/link'

export default function Page() {
  return (
    <main className="p-8 space-y-6">
      <h1 className="text-2xl font-semibold">ATS Dashboard</h1>
      <nav className="grid gap-3 grid-cols-2 max-w-xl">
        <Link className="p-4 bg-white rounded shadow" href="/jobs">Jobs</Link>
        <Link className="p-4 bg-white rounded shadow" href="/candidates">Candidates</Link>
        <Link className="p-4 bg-white rounded shadow" href="/outreach">Outreach</Link>
        <Link className="p-4 bg-white rounded shadow" href="/reports">Reports</Link>
      </nav>
    </main>
  )
}