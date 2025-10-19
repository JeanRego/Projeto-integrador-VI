'use client'

import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell } from 'recharts'
import { TrendingUp } from 'lucide-react'
import type { ChartDataPoint } from '@/types'

interface TimeSeriesChartProps {
  data: ChartDataPoint[]
}

// Cores em tons de verde
const COLORS = [
  '#10b981', '#059669', '#34d399', '#6ee7b7', '#14b8a6',
  '#0d9488', '#2dd4bf', '#5eead4', '#0f766e', '#047857'
]

export default function TimeSeriesChart({ data }: TimeSeriesChartProps) {
  if (data.length === 0) {
    return (
      <div className="h-64 flex flex-col items-center justify-center">
        <TrendingUp className="w-16 h-16 text-gray-300 mb-4" />
        <p className="text-gray-700 font-semibold text-lg">Nenhum dado disponível</p>
        <p className="text-gray-500 text-sm mt-2">Aguardando alertas para gerar o gráfico</p>
      </div>
    )
  }

  return (
    <div className="relative">
      <ResponsiveContainer width="100%" height={320}>
        <BarChart 
          data={data}
          margin={{ top: 10, right: 10, left: 10, bottom: 10 }}
        >
          <defs>
            <linearGradient id="barGradient" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#10b981" stopOpacity={1} />
              <stop offset="100%" stopColor="#059669" stopOpacity={0.8} />
            </linearGradient>
          </defs>
          <CartesianGrid strokeDasharray="5 5" stroke="#e2e8f0" strokeOpacity={0.5} />
          <XAxis 
            dataKey="time" 
            stroke="#64748b"
            style={{ 
              fontSize: '13px', 
              fontWeight: '700',
              fill: '#475569'
            }}
            tickLine={{ stroke: '#cbd5e1' }}
          />
          <YAxis 
            stroke="#64748b"
            style={{ 
              fontSize: '13px', 
              fontWeight: '700',
              fill: '#475569'
            }}
            tickLine={{ stroke: '#cbd5e1' }}
            label={{ 
              value: 'Alertas', 
              angle: -90, 
              position: 'insideLeft',
              style: { fontWeight: '800', fill: '#475569' }
            }}
          />
          <Tooltip 
            cursor={{ fill: 'rgba(16, 185, 129, 0.1)' }}
            contentStyle={{
              backgroundColor: 'rgba(255, 255, 255, 0.98)',
              backdropFilter: 'blur(10px)',
              border: '2px solid #10b981',
              borderRadius: '12px',
              boxShadow: '0 10px 25px rgba(0, 0, 0, 0.15)',
              padding: '12px',
              fontWeight: '700'
            }}
            labelStyle={{
              color: '#111827',
              fontWeight: '800',
              fontSize: '14px',
              marginBottom: '4px'
            }}
            formatter={(value: number) => [
              <span key="value" style={{ color: '#10b981', fontSize: '16px', fontWeight: '900' }}>
                {value} {value === 1 ? 'alerta' : 'alertas'}
              </span>, 
              'Quantidade'
            ]}
          />
          <Bar 
            dataKey="count" 
            name="Alertas"
            radius={[8, 8, 0, 0]}
            animationDuration={800}
            animationEasing="ease-out"
          >
            {data.map((entry, index) => (
              <Cell 
                key={`cell-${index}`} 
                fill={COLORS[index % COLORS.length]}
                opacity={0.9}
              />
            ))}
          </Bar>
        </BarChart>
      </ResponsiveContainer>
      
      {/* Legenda moderna */}
      <div className="mt-4 flex items-center justify-center gap-2 text-xs font-bold text-gray-700">
        <div className="flex items-center gap-2 px-3 py-1.5 bg-green-100 rounded-full">
          <div className="w-3 h-3 rounded-full bg-gradient-to-r from-green-600 to-emerald-600"></div>
          <span>Alertas por Hora</span>
        </div>
      </div>
    </div>
  )
}

