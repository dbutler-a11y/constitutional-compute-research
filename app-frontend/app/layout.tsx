import type { Metadata } from 'next'
import { Inter } from 'next/font/google'
import './globals.css'

const inter = Inter({ subsets: ['latin'] })

export const metadata: Metadata = {
  title: 'Dashboard | Research Framework',
  description: 'Constitutional Compute Research Dashboard',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body className={inter.className}>
        <div className="min-h-screen bg-background">
          <header className="border-b bg-card">
            <div className="container mx-auto px-4 py-4">
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-4">
                  <h1 className="text-xl font-bold">🧠 Research Dashboard</h1>
                </div>
                <nav className="flex items-center space-x-4">
                  <a 
                    href="/" 
                    className="text-sm font-medium text-muted-foreground hover:text-foreground transition-colors"
                  >
                    Home
                  </a>
                  <a 
                    href="/research" 
                    className="text-sm font-medium text-muted-foreground hover:text-foreground transition-colors"
                  >
                    Research Files
                  </a>
                  <a 
                    href="/papers" 
                    className="text-sm font-medium text-muted-foreground hover:text-foreground transition-colors"
                  >
                    Research Papers
                  </a>
                  <a 
                    href="/admin" 
                    className="text-sm font-medium text-muted-foreground hover:text-foreground transition-colors"
                  >
                    Dashboard
                  </a>
                </nav>
              </div>
            </div>
          </header>
          <main className="container mx-auto px-4 py-8">
            {children}
          </main>
          <footer className="border-t bg-card mt-auto">
            <div className="container mx-auto px-4 py-6">
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-6">
                  <a 
                    href="/" 
                    className="text-sm text-muted-foreground hover:text-foreground transition-colors"
                  >
                    🏠 Home
                  </a>
                  <a 
                    href="/research" 
                    className="text-sm text-muted-foreground hover:text-foreground transition-colors"
                  >
                    📁 Research Files
                  </a>
                  <a 
                    href="/papers" 
                    className="text-sm text-muted-foreground hover:text-foreground transition-colors"
                  >
                    📚 Research Papers
                  </a>
                  <a 
                    href="/admin" 
                    className="text-sm text-muted-foreground hover:text-foreground transition-colors"
                  >
                    📊 Dashboard
                  </a>
                  <a 
                    href="/api/experiments" 
                    className="text-sm text-muted-foreground hover:text-foreground transition-colors"
                    target="_blank"
                  >
                    🔗 API
                  </a>
                </div>
                <div className="text-xs text-muted-foreground">
                  Constitutional Compute Research Framework
                </div>
              </div>
            </div>
          </footer>
        </div>
      </body>
    </html>
  )
}