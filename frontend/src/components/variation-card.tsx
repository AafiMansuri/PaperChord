"use client"

import { Download } from "lucide-react"
import { Button } from "@/components/ui/button"
import dynamic from "next/dynamic"

const MidiPlayer = dynamic(() => import("@/components/MidiPlayer"), {
  ssr: false,
  loading: () => (
    <div className="h-[160px] w-full bg-white/5 animate-pulse rounded-xl flex items-center justify-center text-xs text-muted-foreground">
      Loading Piano Engine...
    </div>
  ),
})

interface Variation {
  id: number
  roman: string
  chords: string[]
  midi_filename: string
  style: string
}

interface VariationCardProps {
  variation: Variation
  index: number
}

export function VariationCard({ variation, index }: VariationCardProps) {
  const handleDownload = () => {
    window.open(`http://localhost:8000/api/download/${variation.midi_filename}`)
  }

  return (
    <div className="glass-panel p-6 space-y-6 group hover:border-primary/70 transition-all duration-300 hover:shadow-xl hover:shadow-primary/20 hover:-translate-y-1 flex flex-col h-full dark:hover:shadow-primary/30">
      
      {/* Header */}
      <div className="flex justify-between items-start">
        <div>
          <h3 className="text-lg font-semibold text-foreground">Variation {index + 1}</h3>
        </div>
        <div className="bg-primary/10 text-primary px-3 py-1 rounded-full text-xs font-mono font-bold border border-primary/20">
          {variation.roman}
        </div>
      </div>

      {/* Visual Chords */}
      <div className="flex flex-wrap gap-2">
        {variation.chords.map((chord, i) => (
          <div 
            key={i} 
            className="h-12 w-12 rounded-lg bg-primary border border-border/50 flex items-center justify-center text-sm font-bold text-primary-foreground shadow-sm backdrop-blur-sm"
          >
            {chord}
          </div>
        ))}
      </div>

      <div className="rounded-lg overflow-hidden bg-muted/20 dark:bg-black/40 border border-border/50 dark:border-border/60 pt-2 px-2 pb-2">
         <MidiPlayer url={`http://localhost:8000/api/download/${variation.midi_filename}`} />
      </div>

      {/* Footer Actions */}
      <div className="pt-2 mt-auto">
        <Button
          onClick={handleDownload}
          variant="outline"
          className="w-full border-border dark:border-border/70 hover:border-primary/70 hover:bg-primary/10 dark:hover:bg-primary/20 text-foreground hover:text-primary transition-all font-medium bg-transparent dark:bg-input/30 gap-2"
        >
          <Download className="w-4 h-4" />
          Download MIDI
        </Button>
      </div>
    </div>
  )
}