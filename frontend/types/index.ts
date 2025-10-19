export interface SensorAlert {
  id: number
  sensor_id: string
  titulo: string
  data_hora: string
  created_at: string
}

export interface SensorStats {
  total_alerts: number
  alerts_last_hour: number
  alerts_last_24h: number
  first_alert: string | null
  last_alert: string | null
}

export interface FilterOptions {
  sensor_id?: string
  titulo?: string
  start_date?: string
  end_date?: string
  limit?: number
}

export interface ChartDataPoint {
  time: string
  count: number
}

export interface AggregatedData {
  label: string
  value: number
  color: string
}

export interface SensorInfo {
  sensor_id: string
  total_alerts: number
  last_alert: string | null
}

export interface SensorListResponse {
  total_sensors: number
  sensors: SensorInfo[]
}

