"use client";
import { useEffect, useRef, useState, useCallback } from "react";
import * as Tone from "tone";
import { Midi } from "@tonejs/midi";
import { usePlayer } from "@/contexts/PlayerContext";

interface MidiPlayerProps {
  url: string;
}

export default function MidiPlayer({ url }: MidiPlayerProps) {
  const [isPlaying, setIsPlaying] = useState(false);
  const [isLoaded, setIsLoaded] = useState(false);
  const [isDark, setIsDark] = useState(() => {
    if (typeof window !== 'undefined') {
      return document.documentElement.classList.contains("dark");
    }
    return false;
  });
  
  const { activePlayerId, setActivePlayer } = usePlayer();
  const playerId = useRef(url);

  const samplerRef = useRef<Tone.Sampler | null>(null);
  const midiDataRef = useRef<Midi | null>(null);
  const partRef = useRef<Tone.Part | null>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);

  const stopPlayback = useCallback(() => {
    Tone.Transport.stop();
    Tone.Transport.cancel();

    if (partRef.current) {
      partRef.current.dispose();
      partRef.current = null;
    }

    if (samplerRef.current) {
      samplerRef.current.releaseAll();
    }

    setIsPlaying(false);
  }, []);

  const startPlayback = useCallback(async () => {
    if (!midiDataRef.current || !samplerRef.current) return;

    await Tone.start();
    stopPlayback();

    const notes: any[] = [];
    midiDataRef.current.tracks.forEach(track => {
      track.notes.forEach(note => {
        notes.push({
          time: note.time,
          note: note.name,
          duration: note.duration,
          velocity: note.velocity
        });
      });
    });

    const part = new Tone.Part((time, value) => {
      samplerRef.current?.triggerAttackRelease(
        value.note,
        value.duration,
        time,
        value.velocity
      );
    }, notes).start(0);

    partRef.current = part;

    Tone.Transport.start();
    setIsPlaying(true);

    const totalDuration = midiDataRef.current.duration;
    Tone.Transport.scheduleOnce(() => {
      setIsPlaying(false);
      setActivePlayer(null);
      Tone.Transport.stop();
    }, totalDuration + 0.5);
  }, [stopPlayback, setActivePlayer]);

  useEffect(() => {
    if (activePlayerId === playerId.current) {
      if (isLoaded && midiDataRef.current && !isPlaying) {
        startPlayback();
      }
    } else {
      if (isPlaying) {
        stopPlayback();
      }
    }
  }, [activePlayerId, isLoaded, startPlayback, stopPlayback, isPlaying]);

  const drawPianoRoll = (midi: Midi) => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    const dpr = window.devicePixelRatio || 1;
    const rect = canvas.getBoundingClientRect();
    canvas.width = rect.width * dpr;
    canvas.height = rect.height * dpr;
    ctx.scale(dpr, dpr);

    const currentIsDark = document.documentElement.classList.contains("dark");
    const bgColor = currentIsDark ? "rgba(15, 15, 15, 0.5)" : "rgba(248, 249, 250, 0.5)";
    ctx.fillStyle = bgColor;
    ctx.fillRect(0, 0, rect.width, rect.height);

    let minNote = 127, maxNote = 0;
    midi.tracks.forEach(track => {
      track.notes.forEach(note => {
        minNote = Math.min(minNote, note.midi);
        maxNote = Math.max(maxNote, note.midi);
      });
    });
    minNote -= 2; maxNote += 2;
    const noteRange = maxNote - minNote;
    const noteHeight = rect.height / noteRange;
    const pxPerSecond = rect.width / midi.duration;

    const noteColor = currentIsDark
      ? "rgba(251, 146, 60, 0.85)"
      : "rgba(249, 115, 22, 0.9)";
    const noteBorderColor = currentIsDark
      ? "rgba(255, 193, 7, 0.6)"
      : "rgba(234, 88, 12, 0.7)";

    midi.tracks.forEach(track => {
      track.notes.forEach(note => {
        const x = note.time * pxPerSecond;
        const y = rect.height - ((note.midi - minNote) * noteHeight);
        const width = note.duration * pxPerSecond;

        ctx.fillStyle = noteColor;
        ctx.strokeStyle = noteBorderColor;
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.roundRect(x, y - noteHeight, Math.max(width - 2, 4), noteHeight - 2, 4);
        ctx.fill();
        ctx.stroke();
      });
    });
  };

  useEffect(() => {
    const checkTheme = () => {
      setIsDark(document.documentElement.classList.contains("dark"));
    };

    checkTheme();

    const observer = new MutationObserver(checkTheme);
    observer.observe(document.documentElement, {
      attributes: true,
      attributeFilter: ["class"],
    });

    return () => observer.disconnect();
  }, []);

  useEffect(() => {
    const sampler = new Tone.Sampler({
      urls: {
        "C4": "C4.mp3",
        "D#4": "Ds4.mp3",
        "F#4": "Fs4.mp3",
        "A4": "A4.mp3",
      },
      release: 1,
      baseUrl: "https://tonejs.github.io/audio/salamander/",
      onload: () => {
        console.log("🎹 Piano Samples Loaded!");
        setIsLoaded(true);
      }
    }).toDestination();

    samplerRef.current = sampler;

    return () => {
      sampler.dispose();
    };
  }, []);

  useEffect(() => {
    if (!url) return;

    stopPlayback();

    const loadMidi = async () => {
      try {
        const response = await fetch(url);
        const arrayBuffer = await response.arrayBuffer();
        const midi = new Midi(arrayBuffer);
        midiDataRef.current = midi;
        drawPianoRoll(midi);
      } catch (error) {
        console.error("Error loading MIDI:", error);
      }
    };

    loadMidi();
  }, [url, stopPlayback]);

  useEffect(() => {
    if (midiDataRef.current) {
      drawPianoRoll(midiDataRef.current);
    }
  }, [isDark]);

  const isActivePlayer = activePlayerId === playerId.current;

  const togglePlay = async () => {
    if (!midiDataRef.current || !samplerRef.current) return;

    if (isPlaying && activePlayerId === playerId.current) {
      stopPlayback();
      setActivePlayer(null);
    } else {
      setActivePlayer(playerId.current);
    }
  };

  return (
    <div className="w-full flex flex-col gap-3">
      <div className="w-full bg-muted/30 dark:bg-muted/40 rounded-md p-2 border border-border/50 dark:border-border/60 h-[120px] relative overflow-hidden">
        <canvas 
          ref={canvasRef} 
          style={{ width: "100%", height: "100%" }}
          className="w-full h-full" 
        />
      </div>

      <button
        onClick={togglePlay}
        disabled={!isLoaded}
        className={`w-full h-10 rounded-md font-medium transition-all flex items-center justify-center gap-2 text-sm
          ${isActivePlayer && isPlaying
            ? "bg-muted text-foreground hover:bg-muted/80 border border-border/50" 
            : "bg-primary text-primary-foreground hover:bg-primary/90"
          } ${!isLoaded ? "opacity-50 cursor-not-allowed animate-pulse" : ""}`}
      >
        {isActivePlayer && isPlaying ? "Stop" : (isLoaded ? "Play Preview" : "Loading Audio...")}
      </button>
    </div>
  );
}