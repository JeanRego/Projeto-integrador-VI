'use client'

import { useMemo } from 'react'
import { Bell, Clock, TrendingUp, Activity } from 'lucide-react'
import type { SensorAlert, SensorStats } from '@/types'
import StatsCard from './StatsCard'
import AlertsTable from './AlertsTable'
import TimeSeriesChart from './TimeSeriesChart'

interface DashboardProps {
  alerts: SensorAlert[]
  stats: SensorStats | null
  loading: boolean
  selectedSensor?: string | null
}

export default function Dashboard({ alerts, stats, loading, selectedSensor }: DashboardProps) {
  // Agregar alertas por hora
  const alertsByHour = useMemo(() => {
    const grouped = alerts.reduce((acc, alert) => {
      const date = new Date(alert.data_hora)
      const hour = `${date.getHours().toString().padStart(2, '0')}:00`
      acc[hour] = (acc[hour] || 0) + 1
      return acc
    }, {} as Record<string, number>)
    
    return Object.entries(grouped)
      .map(([time, count]) => ({ time, count }))
      .sort((a, b) => a.time.localeCompare(b.time))
  }, [alerts])

  // Alertas recentes (última hora)
  const recentAlerts = useMemo(() => {
    const oneHourAgo = new Date()
    oneHourAgo.setHours(oneHourAgo.getHours() - 1)
    
    return alerts.filter(alert => 
      new Date(alert.data_hora) >= oneHourAgo
    ).length
  }, [alerts])

  if (loading) {
    return (
      <div className="flex flex-col items-center justify-center h-64 glass-effect rounded-2xl">
        <div className="relative">
          <div className="animate-spin rounded-full h-16 w-16 border-4 border-purple-200"></div>
          <div className="animate-spin rounded-full h-16 w-16 border-4 border-t-purple-600 border-r-transparent border-b-transparent border-l-transparent absolute top-0"></div>
        </div>
        <p className="mt-4 text-slate-600 font-semibold animate-pulse">Carregando dados...</p>
      </div>
    )
  }

  return (
    <div className="space-y-6">
      {/* Indicador de Sensor Selecionado */}
      {selectedSensor && (
        <div className="glass-effect p-5 rounded-2xl border-2 border-green-500/30 shadow-lg animate-fadeIn">
          <div className="flex items-center gap-3">
            <div className="p-2 bg-gradient-to-br from-green-600 to-emerald-600 rounded-lg">
              <Activity className="w-5 h-5 text-white" />
            </div>
            <div>
              <p className="text-sm font-bold text-gray-600 uppercase tracking-wider">Visualizando Sensor</p>
              <p className="text-xl font-black text-gray-900">{selectedSensor}</p>
            </div>
          </div>
        </div>
      )}

      {/* Cards de Estatísticas */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <StatsCard
          title={selectedSensor ? `Alertas - ${selectedSensor}` : "Total de Alertas"}
          value={stats?.total_alerts || 0}
          icon={<Bell className="w-6 h-6" />}
          color="blue"
          description={selectedSensor ? "Deste sensor" : "Todos os sensores"}
        />
        <StatsCard
          title="Última Hora"
          value={stats?.alerts_last_hour || 0}
          icon={<Clock className="w-6 h-6" />}
          color="green"
          description="Alertas recentes"
        />
        <StatsCard
          title="Últimas 24h"
          value={stats?.alerts_last_24h || 0}
          icon={<TrendingUp className="w-6 h-6" />}
          color="purple"
        />
        <StatsCard
          title="Alertas Visualizados"
          value={alerts.length}
          icon={<Activity className="w-6 h-6" />}
          color="yellow"
          description="No período filtrado"
        />
      </div>

      {/* Gráfico de Alertas ao Longo do Tempo */}
      <div className="glass-effect p-8 rounded-2xl shadow-xl hover-lift animate-fadeIn border-2 border-green-500/20">
        <div className="flex items-center gap-3 mb-6">
          <div className="w-1 h-8 bg-gradient-to-b from-green-600 to-emerald-600 rounded-full"></div>
          <div>
            <h2 className="text-2xl font-black text-gray-900">
              📊 Alertas ao Longo do Tempo
            </h2>
            {selectedSensor && (
              <p className="text-sm font-semibold text-gray-600 mt-1">
                Sensor: {selectedSensor}
              </p>
            )}
          </div>
        </div>
        <TimeSeriesChart data={alertsByHour} />
      </div>

      {/* Estatísticas Adicionais */}
      {stats && (
        <div className="glass-effect p-8 rounded-2xl shadow-xl hover-lift animate-slideInRight border-2 border-green-500/20">
          <div className="flex items-center gap-3 mb-6">
            <div className="w-1 h-8 bg-gradient-to-b from-green-600 to-emerald-600 rounded-full"></div>
            <h2 className="text-2xl font-black text-gray-900">
              📈 Estatísticas do Período
            </h2>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="group relative p-6 bg-gray-50 rounded-xl border-2 border-gray-200 hover:border-green-500 transition-all duration-300 overflow-hidden">
              <div className="absolute inset-0 bg-gradient-to-br from-green-500 to-emerald-500 opacity-0 group-hover:opacity-5 transition-opacity"></div>
              <p className="text-xs font-bold text-gray-600 uppercase tracking-wider mb-2">⏰ Primeiro Alerta</p>
              <p className="text-lg font-black text-gray-900 relative z-10">
                {stats.first_alert 
                  ? new Date(stats.first_alert).toLocaleString('pt-BR')
                  : 'N/A'}
              </p>
            </div>
            <div className="group relative p-6 bg-green-50 rounded-xl border-2 border-green-200 hover:border-green-500 transition-all duration-300 overflow-hidden">
              <div className="absolute inset-0 bg-gradient-to-br from-green-500 to-emerald-500 opacity-0 group-hover:opacity-10 transition-opacity"></div>
              <p className="text-xs font-bold text-green-700 uppercase tracking-wider mb-2">🔔 Último Alerta</p>
              <p className="text-lg font-black text-gray-900 relative z-10">
                {stats.last_alert 
                  ? new Date(stats.last_alert).toLocaleString('pt-BR')
                  : 'N/A'}
              </p>
            </div>
            <div className="group relative p-6 bg-gray-50 rounded-xl border-2 border-gray-200 hover:border-green-500 transition-all duration-300 overflow-hidden">
              <div className="absolute inset-0 bg-gradient-to-br from-emerald-500 to-green-500 opacity-0 group-hover:opacity-5 transition-opacity"></div>
              <p className="text-xs font-bold text-gray-600 uppercase tracking-wider mb-2">⚡ Taxa (última hora)</p>
              <p className="text-lg font-black text-gray-900 relative z-10">
                {stats.alerts_last_hour} alertas/h
              </p>
            </div>
          </div>
        </div>
      )}

      {/* Tabela de Alertas */}
      <div className="glass-effect rounded-2xl shadow-xl hover-lift animate-fadeIn border-2 border-green-500/20 overflow-hidden">
        <div className="p-6 border-b-2 border-green-500/20">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="w-1 h-8 bg-gradient-to-b from-green-600 to-emerald-600 rounded-full"></div>
              <div>
                <h2 className="text-2xl font-black text-gray-900">
                  🚨 Alertas Recentes
                </h2>
                <p className="text-sm font-semibold text-gray-600 mt-1">
                  {alerts.length} alerta(s) encontrado(s)
                  {selectedSensor && ` • Sensor: ${selectedSensor}`}
                </p>
              </div>
            </div>
            <div className="flex items-center gap-2 px-4 py-2 bg-gradient-to-r from-green-600 to-emerald-600 text-white rounded-xl font-bold text-sm shadow-lg">
              <span className="w-2 h-2 bg-white rounded-full animate-pulse"></span>
              Live
            </div>
          </div>
        </div>
        <AlertsTable alerts={alerts} />
      </div>
    </div>
  )
}
