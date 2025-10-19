'use client'

import { ReactNode } from 'react'
import { TrendingUp } from 'lucide-react'

interface StatsCardProps {
  title: string
  value: number
  icon: ReactNode
  color: 'blue' | 'green' | 'red' | 'purple' | 'yellow'
  description?: string
}

const colorConfig = {
  blue: {
    gradient: 'from-green-500 to-emerald-500',
    shadow: 'shadow-green-500/50',
    glow: 'bg-green-500/20',
  },
  green: {
    gradient: 'from-green-600 to-emerald-600',
    shadow: 'shadow-green-600/50',
    glow: 'bg-green-600/20',
  },
  red: {
    gradient: 'from-green-400 to-emerald-400',
    shadow: 'shadow-green-400/50',
    glow: 'bg-green-400/20',
  },
  purple: {
    gradient: 'from-emerald-500 to-green-500',
    shadow: 'shadow-emerald-500/50',
    glow: 'bg-emerald-500/20',
  },
  yellow: {
    gradient: 'from-emerald-600 to-teal-600',
    shadow: 'shadow-emerald-600/50',
    glow: 'bg-emerald-600/20',
  },
}

export default function StatsCard({ title, value, icon, color, description }: StatsCardProps) {
  const config = colorConfig[color]
  
  return (
    <div className="group relative glass-effect p-6 rounded-2xl shadow-xl hover-lift animate-scaleIn overflow-hidden">
      {/* Glow effect on hover */}
      <div className={`absolute inset-0 ${config.glow} opacity-0 group-hover:opacity-100 transition-opacity duration-500 blur-xl`}></div>
      
      {/* Content */}
      <div className="relative z-10">
        <div className="flex items-start justify-between mb-4">
          <div className={`relative bg-gradient-to-br ${config.gradient} p-4 rounded-xl shadow-lg ${config.shadow} group-hover:scale-110 transition-transform duration-300`}>
            <div className="text-white">
              {icon}
            </div>
            {/* Icon glow */}
            <div className={`absolute inset-0 bg-gradient-to-br ${config.gradient} rounded-xl blur-md opacity-60 -z-10`}></div>
          </div>
          <div className={`flex items-center gap-1 text-xs font-bold px-2 py-1 bg-gradient-to-r ${config.gradient} text-white rounded-full opacity-0 group-hover:opacity-100 transition-opacity duration-300`}>
            <TrendingUp className="w-3 h-3" />
            <span>Live</span>
          </div>
        </div>
        
        <h3 className="text-sm font-bold text-gray-600 mb-2 uppercase tracking-wide">{title}</h3>
        <p className="text-4xl font-black text-gray-900 mb-1 tabular-nums">
          {value.toLocaleString('pt-BR')}
        </p>
        
        {description && (
          <p className="text-xs font-medium text-gray-500 mt-2 flex items-center gap-1">
            <span className="w-1.5 h-1.5 bg-green-500 rounded-full animate-pulse"></span>
            {description}
          </p>
        )}
      </div>
      
      {/* Border gradient */}
      <div className={`absolute inset-0 rounded-2xl bg-gradient-to-r ${config.gradient} opacity-0 group-hover:opacity-20 transition-opacity duration-300 pointer-events-none`}></div>
    </div>
  )
}

