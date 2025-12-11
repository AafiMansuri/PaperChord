"use client"

import * as React from "react"
import { ChevronDown } from "lucide-react"
import { cn } from "@/lib/utils"

interface SelectProps extends React.SelectHTMLAttributes<HTMLSelectElement> {
  children: React.ReactNode
}

const Select = React.forwardRef<HTMLSelectElement, SelectProps>(
  ({ className, children, ...props }, ref) => {
    return (
      <div className="relative">
        <select
          ref={ref}
          className={cn(
            "appearance-none w-full px-4 py-2.5 pr-10 rounded-lg",
            "bg-input/90 backdrop-blur-sm border border-border/70",
            "text-foreground cursor-pointer font-medium",
            "transition-all duration-200",
            "hover:border-primary/70 hover:bg-input hover:shadow-md hover:shadow-primary/10",
            "focus:outline-none focus:ring-2 focus:ring-primary/40 focus:border-primary",
            "disabled:opacity-50 disabled:cursor-not-allowed",
            "dark:bg-input/95 dark:border-border/80 dark:hover:border-primary/80",
            className
          )}
          {...props}
        >
          {children}
        </select>
        <ChevronDown className="absolute right-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground pointer-events-none transition-colors" />
      </div>
    )
  }
)
Select.displayName = "Select"

export { Select }

