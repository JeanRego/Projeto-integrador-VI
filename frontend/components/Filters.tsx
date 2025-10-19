'use client'

import { useState } from 'react'
import { Filter, X } from 'lucide-react'
import type { FilterOptions } from '@/types'

interface FiltersProps {
  filters: FilterOptions
  onFilterChange: (filters: FilterOptions) => void
}

export default function Filters({ filters, onFilterChange }: FiltersProps) {
  const [showFilters, setShowFilters] = useState(false)
  const [localFilters, setLocalFilters] = useState<FilterOptions>(filters)

  const handleApplyFilters = () => {
    onFilterChange(localFilters)
  }

  const handleClearFilters = () => {
    const emptyFilters = { limit: 50 }
    setLocalFilters(emptyFilters)
    onFilterChange(emptyFilters)
  }

  const activeFiltersCount = Object.keys(filters).filter(k => k !== 'limit').length

  return (
    <div className="mb-8 animate-fadeIn">
      <button
        onClick={() => setShowFilters(!showFilters)}
        className="group flex items-center space-x-3 px-6 py-3 glass-effect border-2 border-green-500/30 rounded-xl hover:shadow-xl transition-all duration-300 transform hover:scale-105 font-bold"
      >
        <div className="p-2 bg-gradient-to-br from-green-600 to-emerald-600 rounded-lg group-hover:rotate-12 transition-transform duration-300">
          <Filter className="w-4 h-4 text-white" />
        </div>
        <span className="text-gray-900">Filtros Avançados</span>
        {activeFiltersCount > 0 && (
          <span className="px-3 py-1 bg-gradient-to-r from-green-600 to-emerald-600 text-white text-xs font-black rounded-full shadow-lg animate-pulse">
            {activeFiltersCount}
          </span>
        )}
      </button>

      {showFilters && (
        <div className="mt-5 p-8 glass-effect rounded-2xl shadow-xl animate-scaleIn border-2 border-green-500/20">
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            <div>
              <label className="block text-xs font-black text-gray-700 uppercase tracking-wider mb-3">
                📡 ID do Sensor
              </label>
              <input
                type="text"
                value={localFilters.sensor_id || ''}
                onChange={(e) => setLocalFilters({ ...localFilters, sensor_id: e.target.value })}
                placeholder="SENSOR-001"
                className="w-full px-4 py-3 bg-white border-2 border-gray-200 rounded-xl focus:ring-4 focus:ring-green-300 focus:border-green-500 transition-all font-semibold text-gray-900 placeholder:text-gray-400"
              />
            </div>

            <div>
              <label className="block text-xs font-black text-gray-700 uppercase tracking-wider mb-3">
                🔍 Buscar no Título
              </label>
              <input
                type="text"
                value={localFilters.titulo || ''}
                onChange={(e) => setLocalFilters({ ...localFilters, titulo: e.target.value })}
                placeholder="Alerta! Sensor"
                className="w-full px-4 py-3 bg-white border-2 border-gray-200 rounded-xl focus:ring-4 focus:ring-green-300 focus:border-green-500 transition-all font-semibold text-gray-900 placeholder:text-gray-400"
              />
            </div>

            <div>
              <label className="block text-xs font-black text-gray-700 uppercase tracking-wider mb-3">
                📊 Limite de Resultados
              </label>
              <select
                value={localFilters.limit || 50}
                onChange={(e) => setLocalFilters({ ...localFilters, limit: parseInt(e.target.value) })}
                className="w-full px-4 py-3 bg-white border-2 border-gray-200 rounded-xl focus:ring-4 focus:ring-green-300 focus:border-green-500 transition-all font-bold text-gray-900 cursor-pointer"
              >
                <option value="50">50 (padrão)</option>
                <option value="100">100</option>
                <option value="200">200</option>
                <option value="500">500</option>
                <option value="1000">1000</option>
              </select>
            </div>

            <div>
              <label className="block text-xs font-black text-gray-700 uppercase tracking-wider mb-3">
                📅 Data Inicial
              </label>
              <input
                type="datetime-local"
                value={localFilters.start_date || ''}
                onChange={(e) => setLocalFilters({ ...localFilters, start_date: e.target.value })}
                className="w-full px-4 py-3 bg-white border-2 border-gray-200 rounded-xl focus:ring-4 focus:ring-green-300 focus:border-green-500 transition-all font-semibold text-gray-900"
              />
            </div>

            <div>
              <label className="block text-xs font-black text-gray-700 uppercase tracking-wider mb-3">
                📅 Data Final
              </label>
              <input
                type="datetime-local"
                value={localFilters.end_date || ''}
                onChange={(e) => setLocalFilters({ ...localFilters, end_date: e.target.value })}
                className="w-full px-4 py-3 bg-white border-2 border-gray-200 rounded-xl focus:ring-4 focus:ring-green-300 focus:border-green-500 transition-all font-semibold text-gray-900"
              />
            </div>
          </div>

          <div className="flex justify-end space-x-4 mt-8 pt-6 border-t-2 border-green-500/20">
            <button
              onClick={handleClearFilters}
              className="group flex items-center space-x-2 px-6 py-3 bg-gray-800 border-2 border-gray-700 rounded-xl hover:bg-gray-900 transition-all duration-300 transform hover:scale-105 font-bold text-white shadow-lg"
            >
              <X className="w-4 h-4 group-hover:rotate-90 transition-transform duration-300" />
              <span>Limpar Tudo</span>
            </button>
            <button
              onClick={handleApplyFilters}
              className="group flex items-center space-x-2 px-8 py-3 bg-gradient-to-r from-green-600 to-emerald-600 text-white rounded-xl hover:from-green-700 hover:to-emerald-700 transition-all duration-300 transform hover:scale-105 font-black shadow-xl hover:shadow-green-500/50"
            >
              <Filter className="w-4 h-4 group-hover:rotate-12 transition-transform duration-300" />
              <span>Aplicar Filtros</span>
            </button>
          </div>
        </div>
      )}
    </div>
  )
}

