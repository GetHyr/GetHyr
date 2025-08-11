import './globals.css'
import { ReactNode } from 'react'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { Suspense, useState } from 'react'

export default function RootLayout({ children }: { children: ReactNode }) {
  const [client] = useState(() => new QueryClient())
  return (
    <html lang="en">
      <body>
        <QueryClientProvider client={client}>
          <Suspense fallback={<div className="p-8">Loading...</div>}>
            {children}
          </Suspense>
        </QueryClientProvider>
      </body>
    </html>
  )
}