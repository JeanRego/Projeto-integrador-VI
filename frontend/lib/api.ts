import axios from 'axios'
import type { SensorAlert, SensorStats, FilterOptions, SensorListResponse } from '@/types'

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: API_URL,
  timeout: 30000,
})

export async function fetchAlerts(filters: FilterOptions = {}): Promise<SensorAlert[]> {
  try {
    const params = new URLSearchParams()
    
    if (filters.sensor_id) params.append('sensor_id', filters.sensor_id)
    if (filters.titulo) params.append('titulo', filters.titulo)
    if (filters.start_date) params.append('start_date', filters.start_date)
    if (filters.end_date) params.append('end_date', filters.end_date)
    if (filters.limit) params.append('limit', filters.limit.toString())

    const response = await api.get<SensorAlert[]>('/api/sensors/alerts', { params })
    return response.data
  } catch (error) {
    console.error('Erro ao buscar alertas:', error)
    return []
  }
}

export async function fetchStats(filters: FilterOptions = {}): Promise<SensorStats | null> {
  try {
    const params = new URLSearchParams()
    
    if (filters.sensor_id) params.append('sensor_id', filters.sensor_id)
    if (filters.start_date) params.append('start_date', filters.start_date)
    if (filters.end_date) params.append('end_date', filters.end_date)

    const response = await api.get<SensorStats>('/api/sensors/stats', { params })
    return response.data
  } catch (error) {
    console.error('Erro ao buscar estatísticas:', error)
    return null
  }
}

export async function createAlert(alert: { titulo: string; data_hora: string }): Promise<SensorAlert | null> {
  try {
    const response = await api.post<SensorAlert>('/api/sensors/alerts', alert)
    return response.data
  } catch (error) {
    console.error('Erro ao criar alerta:', error)
    return null
  }
}

export async function fetchSensors(): Promise<SensorListResponse | null> {
  try {
    const response = await api.get<SensorListResponse>('/api/sensors/list')
    return response.data
  } catch (error) {
    console.error('Erro ao buscar lista de sensores:', error)
    return null
  }
}

export async function checkHealth(): Promise<boolean> {
  try {
    const response = await api.get('/health')
    return response.data.status === 'healthy'
  } catch (error) {
    return false
  }
}

