"use client"

import { useState } from 'react'
import { useRouter } from 'next/navigation'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Textarea } from '@/components/ui/textarea'
import { motion } from 'framer-motion'
import { ArrowLeft, Save, Send } from 'lucide-react'
import Link from 'next/link'
import { ideasService } from '@/lib/api/ideas'

export default function NewIdeaPage() {
  const router = useRouter()
  const [loading, setLoading] = useState(false)
  const [formData, setFormData] = useState({
    title: '',
    description: '',
    category_id: '',
    is_draft: true
  })

  const handleSubmit = async (saveOnly: boolean = true) => {
    setLoading(true)
    try {
      const idea = await ideasService.createIdea({
        ...formData,
        is_draft: saveOnly
      })
      
      if (!saveOnly) {
        // Trigger analysis
        await ideasService.analyzeIdea(idea.id)
        router.push(`/ideas/${idea.id}`)
      } else {
        router.push('/ideas')
      }
    } catch (error) {
      console.error('Error creating idea:', error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="container mx-auto px-4 py-8 max-w-4xl">
      <div className="flex items-center gap-4 mb-8">
        <Link href="/ideas">
          <Button variant="ghost" size="icon">
            <ArrowLeft className="w-4 h-4" />
          </Button>
        </Link>
        <div>
          <h1 className="text-3xl font-bold">New Idea</h1>
          <p className="text-muted-foreground">Describe your innovation idea</p>
        </div>
      </div>

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
      >
        <Card className="glass">
          <CardHeader>
            <CardTitle>Idea Details</CardTitle>
          </CardHeader>
          <CardContent className="space-y-6">
            <div>
              <label className="block text-sm font-medium mb-2">Title</label>
              <Input
                placeholder="Enter your idea title"
                value={formData.title}
                onChange={(e) => setFormData({ ...formData, title: e.target.value })}
              />
            </div>

            <div>
              <label className="block text-sm font-medium mb-2">Description</label>
              <Textarea
                placeholder="Describe your idea in detail. What problem does it solve? How does it work? Who is it for?"
                rows={8}
                value={formData.description}
                onChange={(e) => setFormData({ ...formData, description: e.target.value })}
              />
            </div>

            <div>
              <label className="block text-sm font-medium mb-2">Category</label>
              <Input
                placeholder="Select a category"
                value={formData.category_id}
                onChange={(e) => setFormData({ ...formData, category_id: e.target.value })}
              />
            </div>

            <div className="flex gap-4 pt-4">
              <Button
                onClick={() => handleSubmit(true)}
                disabled={loading}
                variant="outline"
              >
                <Save className="w-4 h-4 mr-2" />
                Save Draft
              </Button>
              <Button
                onClick={() => handleSubmit(false)}
                disabled={loading}
              >
                <Send className="w-4 h-4 mr-2" />
                Analyze Idea
              </Button>
            </div>
          </CardContent>
        </Card>
      </motion.div>

      {/* Tips Section */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.2 }}
        className="mt-6"
      >
        <Card className="glass border-primary/20">
          <CardContent className="pt-6">
            <h3 className="font-semibold mb-4 flex items-center gap-2">
              💡 Tips for a great idea description
            </h3>
            <ul className="space-y-2 text-sm text-muted-foreground">
              <li>• Describe the problem you're solving</li>
              <li>• Explain how your solution works</li>
              <li>• Mention target users and use cases</li>
              <li>• Include technical details if applicable</li>
              <li>• Describe the unique value proposition</li>
            </ul>
          </CardContent>
        </Card>
      </motion.div>
    </div>
  )
}
