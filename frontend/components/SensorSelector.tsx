'use client'

import { Activity, TrendingUp } from 'lucide-react'
import type { SensorInfo } from '@/types'
import { format } from 'date-fns'
import { ptBR } from 'date-fns/locale'

interface SensorSelectorProps {
  sensors: SensorInfo[]
  selectedSensor: string | null
  onSelectSensor: (sensorId: string | null) => void
}

export default function SensorSelector({ sensors, selectedSensor, onSelectSensor }: SensorSelectorProps) {
  if (sensors.length === 0) {
    return (
      <div className="glass-effect p-6 rounded-2xl shadow-xl border-2 border-green-500/20 animate-fadeIn">
        <div className="text-center text-gray-500">
          <Activity className="w-12 h-12 mx-auto mb-2 text-gray-300" />
          <p className="font-semibold">Nenhum sensor registrado ainda</p>
        </div>
      </div>
    )
  }

  return (
    <div className="glass-effect p-6 rounded-2xl shadow-xl border-2 border-green-500/20 animate-fadeIn">
      <div className="flex items-center gap-3 mb-5">
        <div className="w-1 h-8 bg-gradient-to-b from-green-600 to-emerald-600 rounded-full"></div>
        <div>
          <h2 className="text-xl font-black text-gray-900">📡 Sensores Ativos</h2>
          <p className="text-sm text-gray-600 font-semibold">{sensors.length} sensor(es) registrado(s)</p>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4">
        {/* Card "Todos os Sensores" */}
        <button
          onClick={() => onSelectSensor(null)}
          className={`group relative p-5 rounded-xl border-2 transition-all duration-300 transform hover:scale-105 ${
            selectedSensor === null
              ? 'bg-gradient-to-br from-green-600 to-emerald-600 border-green-500 shadow-xl shadow-green-500/30'
              : 'bg-white border-gray-200 hover:border-green-300 hover:shadow-lg'
          }`}
        >
          <div className="flex items-center justify-between mb-3">
            <div className={`p-2 rounded-lg ${
              selectedSensor === null
                ? 'bg-white/20'
                : 'bg-gradient-to-br from-green-100 to-emerald-100'
            }`}>
              <Activity className={`w-5 h-5 ${
                selectedSensor === null ? 'text-white' : 'text-green-600'
              }`} strokeWidth={2.5} />
            </div>
            {selectedSensor === null && (
              <span className="px-2 py-1 bg-white/20 rounded-full text-xs font-black text-white">
                ATIVO
              </span>
            )}
          </div>
          
          <h3 className={`text-lg font-black mb-1 ${
            selectedSensor === null ? 'text-white' : 'text-gray-900'
          }`}>
            Todos os Sensores
          </h3>
          
          <p className={`text-sm font-semibold ${
            selectedSensor === null ? 'text-white/80' : 'text-gray-600'
          }`}>
            {sensors.reduce((sum, s) => sum + s.total_alerts, 0)} alertas totais
          </p>
        </button>

        {/* Cards dos Sensores */}
        {sensors.map((sensor, index) => (
          <button
            key={sensor.sensor_id}
            onClick={() => onSelectSensor(sensor.sensor_id)}
            className={`group relative p-5 rounded-xl border-2 transition-all duration-300 transform hover:scale-105 animate-scaleIn ${
              selectedSensor === sensor.sensor_id
                ? 'bg-gradient-to-br from-green-600 to-emerald-600 border-green-500 shadow-xl shadow-green-500/30'
                : 'bg-white border-gray-200 hover:border-green-300 hover:shadow-lg'
            }`}
            style={{ animationDelay: `${index * 0.05}s` }}
          >
            <div className="flex items-center justify-between mb-3">
              <div className={`p-2 rounded-lg ${
                selectedSensor === sensor.sensor_id
                  ? 'bg-white/20'
                  : 'bg-gradient-to-br from-green-100 to-emerald-100'
              }`}>
                <TrendingUp className={`w-5 h-5 ${
                  selectedSensor === sensor.sensor_id ? 'text-white' : 'text-green-600'
                }`} strokeWidth={2.5} />
              </div>
              {selectedSensor === sensor.sensor_id && (
                <span className="px-2 py-1 bg-white/20 rounded-full text-xs font-black text-white">
                  ATIVO
                </span>
              )}
            </div>
            
            <h3 className={`text-lg font-black mb-1 ${
              selectedSensor === sensor.sensor_id ? 'text-white' : 'text-gray-900'
            }`}>
              {sensor.sensor_id}
            </h3>
            
            <div className={`text-sm font-semibold ${
              selectedSensor === sensor.sensor_id ? 'text-white/80' : 'text-gray-600'
            }`}>
              <p className="mb-1">{sensor.total_alerts} alerta(s)</p>
              {sensor.last_alert && (
                <p className="text-xs opacity-75">
                  Último: {format(new Date(sensor.last_alert), 'dd/MM HH:mm', { locale: ptBR })}
                </p>
              )}
            </div>
          </button>
        ))}
      </div>
    </div>
  )
}

