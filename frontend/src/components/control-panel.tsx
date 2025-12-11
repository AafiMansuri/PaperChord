"use client"

import type React from "react"

import { useState } from "react"
import { Wand2, Sparkles } from "lucide-react"
import { Button } from "@/components/ui/button"
import { Select } from "@/components/ui/select"

const KEY_ROOTS = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
const SCALES = ["Major", "Minor"]
const STYLES = [
    { label: "Basic", value: "basic" },
    { label: "Strum", value: "strum" },
    { label: "Rhythmic Pop 1", value: "rhythmic_1" },
    { label: "Rhythmic Pop 2", value: "rhythmic_2" },
    { label: "Pulse", value: "pulse" },
  ]

interface ControlPanelProps {
  onGenerate: (params: {
    prompt: string
    key_root: string
    key_type: string
    style: string
  }) => void
  isLoading: boolean
}

export function ControlPanel({ onGenerate, isLoading }: ControlPanelProps) {
  const [prompt, setPrompt] = useState("")
  const [keyRoot, setKeyRoot] = useState("C")
  const [scale, setScale] = useState("Minor")
  const [style, setStyle] = useState("Ambient")

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    if (!prompt.trim()) return

    onGenerate({
      prompt: prompt.trim(),
      key_root: keyRoot,
      key_type: scale.toLowerCase(),
      style,
    })
  }

  return (
    <form onSubmit={handleSubmit} className="glass-panel p-8 space-y-6 relative">
      <div className="flex items-center gap-3 mb-2">
        <Sparkles className="w-5 h-5 text-primary" />
        <div>
          <h2 className="text-xl font-bold text-foreground">Create Progression</h2>
          <p className="text-sm text-muted-foreground">Describe the mood and vibe you want</p>
        </div>
      </div>

      <div>
        <label className="block text-sm font-semibold text-foreground mb-3">Your Vision</label>
        <textarea
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
          placeholder="E.g., A dark, moody trap chord progression."
          className="glass-input w-full h-32 p-4 font-sans resize-none text-foreground placeholder-muted-foreground/60"
        />
        <p className="text-xs text-muted-foreground mt-2">
          Be as detailed as you'd like. The AI will generate variations based on your description.
        </p>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
        <div>
          <label className="block text-sm font-semibold text-foreground mb-2">Key</label>
          <Select
            value={keyRoot}
            onChange={(e) => setKeyRoot(e.target.value)}
          >
            {KEY_ROOTS.map((key) => (
              <option key={key} value={key}>
                {key}
              </option>
            ))}
          </Select>
        </div>

        <div>
          <label className="block text-sm font-semibold text-foreground mb-2">Scale</label>
          <Select
            value={scale}
            onChange={(e) => setScale(e.target.value)}
          >
            {SCALES.map((s) => (
              <option key={s} value={s}>
                {s}
              </option>
            ))}
          </Select>
        </div>

        <div>
          <label className="block text-sm font-semibold text-foreground mb-2">Style</label>
          <Select
            value={style}
            onChange={(e) => setStyle(e.target.value)}
          >
            {STYLES.map((s) => (
              <option key={s.value} value={s.value}>{s.label}</option>
            ))}
          </Select>
        </div>
      </div>

      <Button
        type="submit"
        disabled={isLoading || !prompt.trim()}
        className="w-full bg-primary hover:bg-primary/90 active:bg-primary/80 text-primary-foreground font-semibold py-6 rounded-lg transition-all duration-200 flex items-center justify-center gap-2 group disabled:opacity-50 disabled:cursor-not-allowed shadow-lg shadow-primary/20 hover:shadow-xl hover:shadow-primary/30"
      >
        <Wand2 className={`w-5 h-5 ${isLoading ? "animate-spin" : "group-hover:scale-110 transition-transform"}`} />
        {isLoading ? "Generating..." : "Generate Progressions"}
      </Button>
    </form>
  )
}
