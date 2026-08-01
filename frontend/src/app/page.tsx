import { Button } from '@/components/ui/button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { motion } from 'framer-motion'
import { Link } from 'next/link'
import { 
  Search, 
  BarChart3, 
  Lightbulb, 
  ArrowRight,
  CheckCircle2,
  Zap,
  Shield
} from 'lucide-react'

export default function LandingPage() {
  return (
    <div className="min-h-screen">
      {/* Header */}
      <header className="border-b border-border/50 backdrop-blur-lg bg-background/50 sticky top-0 z-50">
        <div className="container mx-auto px-4 py-4 flex items-center justify-between">
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 bg-primary rounded-lg flex items-center justify-center">
              <Lightbulb className="w-5 h-5 text-primary-foreground" />
            </div>
            <span className="text-xl font-bold">InnovaLens</span>
          </div>
          <nav className="hidden md:flex items-center gap-6">
            <Link href="#features" className="text-sm hover:text-primary transition-colors">Features</Link>
            <Link href="#how-it-works" className="text-sm hover:text-primary transition-colors">How It Works</Link>
            <Link href="/login" className="text-sm hover:text-primary transition-colors">Login</Link>
            <Link href="/signup">
              <Button>Get Started</Button>
            </Link>
          </nav>
        </div>
      </header>

      {/* Hero Section */}
      <section className="container mx-auto px-4 py-20 md:py-32">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5 }}
          className="max-w-4xl mx-auto text-center"
        >
          <h1 className="text-4xl md:text-6xl font-bold mb-6 bg-gradient-to-r from-primary to-primary/60 bg-clip-text text-transparent">
            Transform Ideas into Innovation
          </h1>
          <p className="text-xl md:text-2xl text-muted-foreground mb-8">
            AI-powered innovation intelligence platform for startups, researchers, and inventors
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link href="/signup">
              <Button size="lg" className="text-lg px-8">
                Start Free Trial
                <ArrowRight className="ml-2 w-5 h-5" />
              </Button>
            </Link>
            <Link href="#how-it-works">
              <Button size="lg" variant="outline" className="text-lg px-8">
                Learn More
              </Button>
            </Link>
          </div>
        </motion.div>
      </section>

      {/* Features Section */}
      <section id="features" className="container mx-auto px-4 py-20">
        <h2 className="text-3xl md:text-4xl font-bold text-center mb-12">
          Powerful Features for Innovation
        </h2>
        <div className="grid md:grid-cols-3 gap-8">
          {[
            {
              icon: Search,
              title: 'Patent Search',
              description: 'Search millions of patents with semantic similarity analysis to find relevant prior art.'
            },
            {
              icon: BarChart3,
              title: 'Product Analysis',
              description: 'Analyze existing products in the market to identify gaps and opportunities.'
            },
            {
              icon: Lightbulb,
              title: 'AI Insights',
              description: 'Get AI-powered suggestions for improvements, technologies, and business models.'
            }
          ].map((feature, index) => (
            <motion.div
              key={feature.title}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.1 }}
            >
              <Card className="glass h-full hover:border-primary/50 transition-colors">
                <CardHeader>
                  <feature.icon className="w-12 h-12 text-primary mb-4" />
                  <CardTitle>{feature.title}</CardTitle>
                </CardHeader>
                <CardContent>
                  <CardDescription className="text-base">{feature.description}</CardDescription>
                </CardContent>
              </Card>
            </motion.div>
          ))}
        </div>
      </section>

      {/* How It Works */}
      <section id="how-it-works" className="container mx-auto px-4 py-20 bg-secondary/30">
        <h2 className="text-3xl md:text-4xl font-bold text-center mb-12">
          How It Works
        </h2>
        <div className="max-w-4xl mx-auto">
          {[
            {
              step: 1,
              title: 'Describe Your Idea',
              description: 'Enter your product idea in natural language with as much detail as possible.'
            },
            {
              step: 2,
              title: 'AI Analysis',
              description: 'Our AI analyzes your idea against patents, products, and research papers.'
            },
            {
              step: 3,
              title: 'Get Insights',
              description: 'Receive a comprehensive report with innovation score, gaps, and recommendations.'
            },
            {
              step: 4,
              title: 'Iterate & Improve',
              description: 'Use the insights to refine your idea and increase its innovation potential.'
            }
          ].map((item, index) => (
            <div key={item.step} className="flex gap-6 mb-8">
              <div className="flex-shrink-0 w-12 h-12 bg-primary rounded-full flex items-center justify-center text-primary-foreground font-bold">
                {item.step}
              </div>
              <div>
                <h3 className="text-xl font-semibold mb-2">{item.title}</h3>
                <p className="text-muted-foreground">{item.description}</p>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* Benefits */}
      <section className="container mx-auto px-4 py-20">
        <h2 className="text-3xl md:text-4xl font-bold text-center mb-12">
          Why Choose InnovaLens?
        </h2>
        <div className="grid md:grid-cols-3 gap-8">
          {[
            {
              icon: Zap,
              title: 'Fast & Accurate',
              description: 'Get comprehensive analysis in minutes, not days.'
            },
            {
              icon: Shield,
              title: 'Data Privacy',
              description: 'Your ideas are secure and never shared with third parties.'
            },
            {
              icon: CheckCircle2,
              title: 'Easy to Use',
              description: 'No technical expertise required. Just describe your idea.'
            }
          ].map((benefit, index) => (
            <motion.div
              key={benefit.title}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.1 }}
            >
              <Card className="glass h-full">
                <CardHeader>
                  <benefit.icon className="w-12 h-12 text-primary mb-4" />
                  <CardTitle>{benefit.title}</CardTitle>
                </CardHeader>
                <CardContent>
                  <CardDescription className="text-base">{benefit.description}</CardDescription>
                </CardContent>
              </Card>
            </motion.div>
          ))}
        </div>
      </section>

      {/* CTA Section */}
      <section className="container mx-auto px-4 py-20">
        <Card className="glass text-center py-16">
          <CardHeader>
            <CardTitle className="text-3xl md:text-4xl mb-4">
              Ready to Innovate?
            </CardTitle>
            <CardDescription className="text-xl">
              Start analyzing your ideas today with our free trial
            </CardDescription>
          </CardHeader>
          <CardContent>
            <Link href="/signup">
              <Button size="lg" className="text-lg px-8">
                Start Free Trial
                <ArrowRight className="ml-2 w-5 h-5" />
              </Button>
            </Link>
          </CardContent>
        </Card>
      </section>

      {/* Footer */}
      <footer className="border-t border-border/50 py-8">
        <div className="container mx-auto px-4 text-center text-muted-foreground">
          <p>&copy; 2024 InnovaLens. All rights reserved.</p>
        </div>
      </footer>
    </div>
  )
}
