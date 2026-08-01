import { redirect } from 'next/navigation'
import { useAuth } from '@/hooks/use-auth'

export default function DashboardLayout({
  children,
}: {
  children: React.ReactNode
}) {
  // This would check authentication on the server side
  // For now, we'll handle it client-side
  
  return (
    <div className="min-h-screen bg-background">
      <div className="flex">
        {/* Sidebar */}
        <aside className="w-64 border-r border-border/50 bg-card/50 backdrop-blur-lg p-4 hidden md:block">
          <div className="mb-8">
            <div className="flex items-center gap-2">
              <div className="w-8 h-8 bg-primary rounded-lg flex items-center justify-center">
                <span className="text-primary-foreground font-bold">I</span>
              </div>
              <span className="font-bold">InnovaLens</span>
            </div>
          </div>
          
          <nav className="space-y-2">
            <a
              href="/dashboard"
              className="flex items-center gap-3 px-4 py-2 rounded-lg bg-primary/10 text-primary"
            >
              Dashboard
            </a>
            <a
              href="/ideas"
              className="flex items-center gap-3 px-4 py-2 rounded-lg hover:bg-accent text-muted-foreground"
            >
              Ideas
            </a>
            <a
              href="/reports"
              className="flex items-center gap-3 px-4 py-2 rounded-lg hover:bg-accent text-muted-foreground"
            >
              Reports
            </a>
            <a
              href="/search/patents"
              className="flex items-center gap-3 px-4 py-2 rounded-lg hover:bg-accent text-muted-foreground"
            >
              Patent Search
            </a>
            <a
              href="/search/products"
              className="flex items-center gap-3 px-4 py-2 rounded-lg hover:bg-accent text-muted-foreground"
            >
              Product Search
            </a>
            <a
              href="/bookmarks"
              className="flex items-center gap-3 px-4 py-2 rounded-lg hover:bg-accent text-muted-foreground"
            >
              Bookmarks
            </a>
            <a
              href="/compare"
              className="flex items-center gap-3 px-4 py-2 rounded-lg hover:bg-accent text-muted-foreground"
            >
              Compare Ideas
            </a>
            <a
              href="/settings"
              className="flex items-center gap-3 px-4 py-2 rounded-lg hover:bg-accent text-muted-foreground"
            >
              Settings
            </a>
          </nav>
        </aside>

        {/* Main Content */}
        <main className="flex-1 overflow-auto">
          {children}
        </main>
      </div>
    </div>
  )
}
