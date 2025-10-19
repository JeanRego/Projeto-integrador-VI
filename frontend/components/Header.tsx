'use client'

import { Activity, RefreshCw, Zap } from 'lucide-react'

interface HeaderProps {
  autoRefresh: boolean
  onToggleAutoRefresh: () => void
  onRefresh: () => void
}

export default function Header({ autoRefresh, onToggleAutoRefresh, onRefresh }: HeaderProps) {
  return (
    <header className="glass-effect shadow-xl border-b border-green-500/20 sticky top-0 z-50 animate-fadeIn">
      <div className="container mx-auto px-4 py-5">
        <div className="flex items-center justify-between">
          <div className="flex items-center space-x-4">
            <div className="relative">
              <div className="absolute inset-0 bg-gradient-to-r from-green-600 to-emerald-600 rounded-2xl blur-lg opacity-60 animate-pulse-slow"></div>
              <div className="relative bg-gradient-to-r from-green-600 to-emerald-600 p-3 rounded-2xl shadow-lg">
                <Activity className="w-7 h-7 text-white" strokeWidth={2.5} />
              </div>
            </div>
            <div>
              <h1 className="text-3xl font-black gradient-text flex items-center gap-2">
                IoT Platform
                <Zap className="w-6 h-6 text-green-500 animate-pulse" />
              </h1>
              <p className="text-sm font-medium text-slate-700 mt-0.5">
                🚀 Dashboard de Monitoramento em Tempo Real
              </p>
            </div>
          </div>

          <div className="flex items-center space-x-3">
            <button
              onClick={onToggleAutoRefresh}
              className={`group px-5 py-2.5 rounded-xl font-bold text-sm transition-all duration-300 transform hover:scale-105 shadow-lg ${
                autoRefresh
                  ? 'bg-gradient-to-r from-green-600 to-emerald-600 text-white hover:shadow-green-500/50'
                  : 'bg-gradient-to-r from-gray-700 to-gray-800 text-white hover:shadow-gray-700/50'
              }`}
            >
              <span className="flex items-center gap-2">
                <span className={`w-2 h-2 rounded-full ${autoRefresh ? 'bg-white animate-pulse' : 'bg-gray-400'}`}></span>
                {autoRefresh ? 'Auto-Refresh ON' : 'Auto-Refresh OFF'}
              </span>
            </button>

            <button
              onClick={onRefresh}
              className="group flex items-center space-x-2 px-5 py-2.5 bg-gradient-to-r from-gray-900 to-black text-white rounded-xl hover:from-black hover:to-gray-900 transition-all duration-300 transform hover:scale-105 shadow-lg hover:shadow-green-500/30 font-bold text-sm border border-green-500/30"
            >
              <RefreshCw className="w-4 h-4 group-hover:rotate-180 transition-transform duration-500" />
              <span>Atualizar</span>
            </button>
          </div>
        </div>
      </div>
    </header>
  )
}

