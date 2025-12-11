"use client"

import { Send, Moon, Sun } from "lucide-react"
import { useState, useEffect } from "react"

export function Header() {
  const [isDark, setIsDark] = useState(false)
  const [mounted, setMounted] = useState(false)

  useEffect(() => {
    setMounted(true)
    const theme = localStorage.getItem("theme")
    const prefersDark = window.matchMedia("(prefers-color-scheme: dark)").matches
    const currentDark = theme ? theme === "dark" : prefersDark
    setIsDark(currentDark)
  }, [])

  const toggleTheme = () => {
    const newTheme = !isDark ? "dark" : "light"
    setIsDark(!isDark)
    localStorage.setItem("theme", newTheme)
    document.documentElement.classList.toggle("dark")
  }

  return (
    <header className="border-b border-border/70 bg-card/80 backdrop-blur-lg sticky top-0 z-50 shadow-lg shadow-black/10 dark:bg-card/90 dark:border-border/80 dark:shadow-black/30">
      <div className="mx-auto max-w-7xl px-4 py-5 sm:px-6 lg:px-8 flex items-center justify-between">
        <div className="flex items-center gap-3">
          <div className="p-2.5 rounded-lg bg-primary/15 border border-primary/30 hover:bg-primary/25 transition-colors">
            <Send className="w-6 h-6 text-primary" />
          </div>
          <div>
            <h1 className="text-2xl font-bold text-primary">
              PaperChord
            </h1>
            <p className="text-xs text-muted-foreground">Where your words become music.</p>
          </div>
        </div>

        {mounted && (
          <button
            onClick={toggleTheme}
            className="p-2.5 rounded-lg border border-border hover:bg-input/50 hover:border-primary/50 transition-all duration-200"
            aria-label="Toggle theme"
          >
            {isDark ? <Sun className="w-5 h-5 text-primary" /> : <Moon className="w-5 h-5 text-primary" />}
          </button>
        )}
      </div>
    </header>
  )
}
