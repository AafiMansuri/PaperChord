"use client"

import { useState } from "react"
import { ControlPanel } from "@/components/control-panel"
import { ResultsGrid } from "@/components/results-grid"
import { Header } from "@/components/header"

export default function Page() {
  const [results, setResults] = useState(null)
  const [isLoading, setIsLoading] = useState(false)

  const handleGenerate = async (params: {
    prompt: string
    key_root: string
    key_type: string
    style: string
  }) => {
    setIsLoading(true)
    try {
      const response = await fetch("http://127.0.0.1:8000/api/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(params),
      })
      if (!response.ok) {
        const errorText = await response.text()
        throw new Error(`Backend Error ${response.status}: ${errorText}`)
      }
      const data = await response.json()
      setResults(data)
    } catch (error) {
      console.error("Generation failed:", error)
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <main className="min-h-screen relative">
      {/* Decorative floating elements - unified theme */}
      <div className="fixed inset-0 pointer-events-none overflow-hidden z-0">
        <div className="absolute top-20 left-10 w-64 h-64 bg-primary/4 rounded-full blur-3xl animate-pulse dark:bg-primary/5" style={{ animationDuration: '12s' }} />
        <div className="absolute top-40 right-20 w-80 h-80 bg-accent/4 rounded-full blur-3xl animate-pulse dark:bg-accent/5" style={{ animationDuration: '15s', animationDelay: '3s' }} />
        <div className="absolute bottom-20 left-1/4 w-72 h-72 bg-primary/3 rounded-full blur-3xl animate-pulse dark:bg-primary/4" style={{ animationDuration: '18s', animationDelay: '6s' }} />
        <div className="absolute top-1/2 right-1/3 w-96 h-96 bg-primary/2 rounded-full blur-3xl animate-pulse dark:bg-primary/3" style={{ animationDuration: '20s', animationDelay: '9s' }} />
        <div className="absolute bottom-1/3 left-1/2 w-56 h-56 bg-accent/3 rounded-full blur-3xl animate-pulse dark:bg-accent/4" style={{ animationDuration: '14s', animationDelay: '5s' }} />
      </div>
      
      {/* Additional background visual elements */}
      <div className="fixed inset-0 pointer-events-none overflow-hidden z-0">
        {/* Geometric shapes */}
        <div className="absolute top-0 left-0 w-full h-full opacity-20 dark:opacity-15">
          {/* Large circles */}
          <div className="absolute top-1/4 left-1/5 w-96 h-96 rounded-full border border-primary/10 dark:border-primary/15" />
          <div className="absolute bottom-1/4 right-1/5 w-80 h-80 rounded-full border border-accent/10 dark:border-accent/15" />
          
          {/* Medium circles */}
          <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-64 h-64 rounded-full border border-primary/8 dark:border-primary/12" />
          <div className="absolute top-3/4 right-1/4 w-48 h-48 rounded-full border border-accent/8 dark:border-accent/12" />
          
          {/* Small accent circles */}
          <div className="absolute top-1/3 right-1/3 w-32 h-32 rounded-full border border-primary/6 dark:border-primary/10" />
          <div className="absolute bottom-1/3 left-2/3 w-40 h-40 rounded-full border border-accent/6 dark:border-accent/10" />
        </div>
        
        {/* Wave-like curved lines */}
        <div className="absolute top-0 left-0 w-full h-full opacity-15 dark:opacity-10">
          <svg className="absolute top-20 left-0 w-full h-64" viewBox="0 0 1200 200" preserveAspectRatio="none">
            <path d="M0,100 Q300,50 600,100 T1200,100" stroke="currentColor" strokeWidth="1" fill="none" className="text-primary/20 dark:text-primary/30" />
          </svg>
          <svg className="absolute bottom-40 right-0 w-full h-64" viewBox="0 0 1200 200" preserveAspectRatio="none">
            <path d="M0,100 Q300,150 600,100 T1200,100" stroke="currentColor" strokeWidth="1" fill="none" className="text-accent/20 dark:text-accent/30" />
          </svg>
        </div>
        
        {/* Subtle diagonal lines */}
        <div className="absolute top-0 left-0 w-full h-full opacity-10 dark:opacity-8">
          <div className="absolute top-20 left-10 w-1 h-64 bg-primary/15 dark:bg-primary/20 transform rotate-12" />
          <div className="absolute top-40 right-20 w-1 h-48 bg-accent/15 dark:bg-accent/20 transform -rotate-12" />
          <div className="absolute bottom-32 left-1/4 w-1 h-56 bg-primary/12 dark:bg-primary/18 transform rotate-6" />
          <div className="absolute bottom-20 right-1/3 w-1 h-40 bg-accent/12 dark:bg-accent/18 transform -rotate-6" />
        </div>
      </div>

      <Header />
      <div className="mx-auto max-w-7xl px-4 py-12 sm:px-6 lg:px-8 relative z-10">
        <div className="space-y-8">
          <ControlPanel onGenerate={handleGenerate} isLoading={isLoading} />
          {results && <ResultsGrid results={results} />}
        </div>
      </div>
    </main>
  )
}
