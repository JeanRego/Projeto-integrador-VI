'use client'

import { format } from 'date-fns'
import { ptBR } from 'date-fns/locale'
import { AlertTriangle, Calendar, Clock } from 'lucide-react'
import type { SensorAlert } from '@/types'

interface AlertsTableProps {
  alerts: SensorAlert[]
}

export default function AlertsTable({ alerts }: AlertsTableProps) {
  if (alerts.length === 0) {
    return (
      <div className="p-12 text-center">
        <AlertTriangle className="w-16 h-16 text-gray-300 mx-auto mb-4" />
        <p className="text-gray-700 font-semibold text-lg">Nenhum alerta encontrado</p>
        <p className="text-gray-500 text-sm mt-2">Ajuste os filtros ou aguarde novos alertas</p>
      </div>
    )
  }

  return (
    <div className="overflow-x-auto">
      <table className="min-w-full">
        <thead>
          <tr className="bg-gradient-to-r from-slate-50 to-slate-100 border-b-2 border-slate-200">
            <th className="px-6 py-4 text-left text-xs font-black text-slate-700 uppercase tracking-wider">
              ID
            </th>
            <th className="px-6 py-4 text-left text-xs font-black text-slate-700 uppercase tracking-wider">
              Sensor ID
            </th>
            <th className="px-6 py-4 text-left text-xs font-black text-slate-700 uppercase tracking-wider">
              Título do Alerta
            </th>
            <th className="px-6 py-4 text-left text-xs font-black text-slate-700 uppercase tracking-wider">
              <div className="flex items-center gap-2">
                <Calendar className="w-4 h-4" />
                Data e Hora
              </div>
            </th>
            <th className="px-6 py-4 text-left text-xs font-black text-slate-700 uppercase tracking-wider">
              <div className="flex items-center gap-2">
                <Clock className="w-4 h-4" />
                Registrado em
              </div>
            </th>
          </tr>
        </thead>
        <tbody className="divide-y divide-slate-100">
          {alerts.map((alert, index) => (
            <tr 
              key={alert.id} 
              className="group hover:bg-green-50/30 transition-all duration-200 animate-fadeIn"
              style={{ animationDelay: `${index * 0.03}s` }}
            >
              <td className="px-6 py-4 whitespace-nowrap">
                <span className="text-sm font-bold text-gray-600 group-hover:text-gray-900">
                  #{alert.id}
                </span>
              </td>
              <td className="px-6 py-4 whitespace-nowrap">
                <span className="inline-flex items-center px-3 py-1 bg-gradient-to-r from-green-100 to-emerald-100 border border-green-300 rounded-lg text-sm font-black text-green-800 group-hover:scale-105 transition-transform">
                  📡 {alert.sensor_id}
                </span>
              </td>
              <td className="px-6 py-4 whitespace-nowrap">
                <div className="flex items-center gap-3">
                  <div className="relative">
                    <div className="absolute inset-0 bg-gradient-to-r from-green-500 to-emerald-500 rounded-lg blur opacity-40 group-hover:opacity-60 transition-opacity"></div>
                    <span className="relative inline-flex items-center justify-center w-8 h-8 bg-gradient-to-br from-green-600 to-emerald-600 rounded-lg shadow-lg group-hover:scale-110 transition-transform">
                      <span className="text-white font-bold">🚨</span>
                    </span>
                  </div>
                  <span className="text-sm font-bold text-gray-800 group-hover:text-green-600 transition-colors">
                    {alert.titulo}
                  </span>
                </div>
              </td>
              <td className="px-6 py-4 whitespace-nowrap">
                <div className="text-sm font-semibold text-gray-900">
                  {format(new Date(alert.data_hora), 'dd/MM/yyyy', { locale: ptBR })}
                </div>
                <div className="text-xs text-gray-600 mt-0.5">
                  {format(new Date(alert.data_hora), 'HH:mm:ss', { locale: ptBR })}
                </div>
              </td>
              <td className="px-6 py-4 whitespace-nowrap">
                <div className="text-sm font-semibold text-gray-700">
                  {format(new Date(alert.created_at), 'dd/MM/yyyy', { locale: ptBR })}
                </div>
                <div className="text-xs text-gray-500 mt-0.5">
                  {format(new Date(alert.created_at), 'HH:mm:ss', { locale: ptBR })}
                </div>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

