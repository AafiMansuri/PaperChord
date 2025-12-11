"use client"

import { createContext, useContext, useState, useCallback, ReactNode } from "react"

interface PlayerContextType {
  activePlayerId: string | null
  setActivePlayer: (id: string | null) => void
}

const PlayerContext = createContext<PlayerContextType | undefined>(undefined)

export function PlayerProvider({ children }: { children: ReactNode }) {
  const [activePlayerId, setActivePlayerId] = useState<string | null>(null)

  const setActivePlayer = useCallback((id: string | null) => {
    setActivePlayerId(id)
  }, [])

  return (
    <PlayerContext.Provider value={{ activePlayerId, setActivePlayer }}>
      {children}
    </PlayerContext.Provider>
  )
}

export function usePlayer() {
  const context = useContext(PlayerContext)
  if (context === undefined) {
    throw new Error("usePlayer must be used within a PlayerProvider")
  }
  return context
}

