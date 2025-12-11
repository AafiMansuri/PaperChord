"use client"

import { VariationCard } from "./variation-card"

interface Variation {
  id: number
  roman: string
  chords: string[]
  midi_filename: string
  style: string
}

interface ResultsGridProps {
  results: {
    variations: Variation[]
  }
}

export function ResultsGrid({ results }: ResultsGridProps) {
  if (!results?.variations?.length) {
    return null
  }

  return (
    <div className="animate-in fade-in slide-in-from-bottom-4 duration-500">
      <div className="mb-8 relative">
        <div className="absolute -left-4 top-0 w-1 h-full bg-gradient-to-b from-primary/50 to-transparent rounded-full" />
        <h2 className="text-2xl font-bold text-foreground">
          <span className="text-primary">Your</span> Variations
        </h2>
        <p className="text-sm text-muted-foreground mt-1">Click play to hear each progression</p>
      </div>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {results.variations.map((variation, index) => (
          <VariationCard key={variation.id} variation={variation} index={index} />
        ))}
      </div>
    </div>
  )
}
