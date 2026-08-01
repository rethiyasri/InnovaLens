"use client"

import { useQuery } from '@tanstack/react-query'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Badge } from '@/components/ui/badge'
import { motion } from 'framer-motion'
import { Link } from 'next/link'
import { Plus, Search, Filter } from 'lucide-react'
import { ideasService } from '@/lib/api/ideas'

export default function IdeasPage() {
  const { data: ideasData, isLoading } = useQuery({
    queryKey: ['ideas'],
    queryFn: () => ideasService.getIdeas({ page: 1, limit: 20 })
  })

  const ideas = ideasData?.items || []

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="flex items-center justify-between mb-8">
        <div>
          <h1 className="text-3xl font-bold">Ideas</h1>
          <p className="text-muted-foreground">Manage your innovation ideas</p>
        </div>
        <Link href="/ideas/new">
          <Button>
            <Plus className="w-4 h-4 mr-2" />
            New Idea
          </Button>
        </Link>
      </div>

      {/* Filters */}
      <Card className="glass mb-6">
        <CardContent className="pt-6">
          <div className="flex gap-4">
            <div className="flex-1 relative">
              <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
              <Input placeholder="Search ideas..." className="pl-10" />
            </div>
            <Button variant="outline" size="icon">
              <Filter className="w-4 h-4" />
            </Button>
          </div>
        </CardContent>
      </Card>

      {/* Ideas Grid */}
      {isLoading ? (
        <div className="text-center py-8">Loading...</div>
      ) : ideas.length === 0 ? (
        <Card className="glass">
          <CardContent className="py-12 text-center">
            <div className="text-muted-foreground mb-4">
              No ideas yet. Create your first idea to get started!
            </div>
            <Link href="/ideas/new">
              <Button>
                <Plus className="w-4 h-4 mr-2" />
                Create Idea
              </Button>
            </Link>
          </CardContent>
        </Card>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {ideas.map((idea: any, index: number) => (
            <motion.div
              key={idea.id}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.1 }}
            >
              <Link href={`/ideas/${idea.id}`}>
                <Card className="glass hover:border-primary/50 transition-colors cursor-pointer h-full">
                  <CardHeader>
                    <CardTitle className="text-lg line-clamp-2">{idea.title}</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-3">
                      <div className="flex items-center justify-between">
                        <Badge variant="outline">{idea.status}</Badge>
                        {idea.innovation_score && (
                          <Badge variant="secondary">
                            Score: {idea.innovation_score.toFixed(1)}
                          </Badge>
                        )}
                      </div>
                      <p className="text-sm text-muted-foreground line-clamp-2">
                        {idea.description}
                      </p>
                      <div className="text-xs text-muted-foreground">
                        {idea.files_count} file{idea.files_count !== 1 ? 's' : ''}
                      </div>
                    </div>
                  </CardContent>
                </Card>
              </Link>
            </motion.div>
          ))}
        </div>
      )}
    </div>
  )
}
