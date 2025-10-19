'use client'

import { useState, useEffect } from 'react'
import Dashboard from '@/components/Dashboard'
import Header from '@/components/Header'
import Filters from '@/components/Filters'
import SensorSelector from '@/components/SensorSelector'
import { fetchAlerts, fetchStats, fetchSensors } from '@/lib/api'
import type { SensorAlert, SensorStats, FilterOptions, SensorInfo } from '@/types'

export default function Home() {
  const [alerts, setAlerts] = useState<SensorAlert[]>([])
  const [stats, setStats] = useState<SensorStats | null>(null)
  const [sensors, setSensors] = useState<SensorInfo[]>([])
  const [selectedSensor, setSelectedSensor] = useState<string | null>(null)
  const [loading, setLoading] = useState(true)
  const [filters, setFilters] = useState<FilterOptions>({ limit: 50 })
  const [autoRefresh, setAutoRefresh] = useState(true)

  // Carregar dados
  const loadData = async () => {
    try {
      setLoading(true)
      const currentFilters = { ...filters, sensor_id: selectedSensor || undefined }
      const [alertsData, statsData, sensorsData] = await Promise.all([
        fetchAlerts(currentFilters),
        fetchStats(currentFilters),
        fetchSensors(),
      ])
      setAlerts(alertsData)
      setStats(statsData)
      if (sensorsData) {
        setSensors(sensorsData.sensors)
      }
    } catch (error) {
      console.error('Erro ao carregar dados:', error)
    } finally {
      setLoading(false)
    }
  }

  // Carregar dados na montagem e quando filtros ou sensor selecionado mudam
  useEffect(() => {
    loadData()
  }, [filters, selectedSensor])

  // Auto-refresh a cada 10 segundos (sensores de proximidade são tempo real)
  useEffect(() => {
    if (!autoRefresh) return

    const interval = setInterval(() => {
      loadData()
    }, 10000)

    return () => clearInterval(interval)
  }, [autoRefresh, filters, selectedSensor])

  const handleFilterChange = (newFilters: FilterOptions) => {
    setFilters(newFilters)
  }

  const toggleAutoRefresh = () => {
    setAutoRefresh(!autoRefresh)
  }

  const handleSensorSelect = (sensorId: string | null) => {
    setSelectedSensor(sensorId)
  }

  return (
    <div className="min-h-screen">
      <Header 
        autoRefresh={autoRefresh} 
        onToggleAutoRefresh={toggleAutoRefresh}
        onRefresh={loadData}
      />
      
      <main className="container mx-auto px-4 py-8 space-y-6">
        <SensorSelector 
          sensors={sensors}
          selectedSensor={selectedSensor}
          onSelectSensor={handleSensorSelect}
        />
        
        <Filters 
          filters={filters}
          onFilterChange={handleFilterChange}
        />
        
        <Dashboard 
          alerts={alerts}
          stats={stats}
          loading={loading}
          selectedSensor={selectedSensor}
        />
      </main>
    </div>
  )
}

