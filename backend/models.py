"""
Modelos de dados (Pydantic e SQLAlchemy)
"""
from sqlalchemy import Column, Integer, String, DateTime, Index
from sqlalchemy.sql import func
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

from database import Base


# Modelo SQLAlchemy para o banco de dados
class SensorAlertDB(Base):
    __tablename__ = "sensor_alerts"
    
    id = Column(Integer, primary_key=True, index=True)
    sensor_id = Column(String(50), nullable=False, index=True)
    titulo = Column(String(200), nullable=False, index=True)
    data_hora = Column(DateTime, nullable=False, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Índices para otimizar queries
    __table_args__ = (
        Index('idx_sensor_id', 'sensor_id'),
        Index('idx_data_hora', 'data_hora'),
        Index('idx_titulo', 'titulo'),
        Index('idx_sensor_data', 'sensor_id', 'data_hora'),
    )


# Modelos Pydantic para validação de API
class SensorAlert(BaseModel):
    """Modelo de entrada para alerta de sensor de proximidade"""
    sensor_id: str = Field(..., description="ID do sensor", example="SENSOR-001", min_length=1, max_length=50)
    titulo: str = Field(..., description="Título do alerta", example="Alerta! Sensor ativado")
    data_hora: str = Field(..., description="Data e hora do alerta", example="2025-10-19 14:30:00")
    
    class Config:
        json_schema_extra = {
            "example": {
                "sensor_id": "SENSOR-001",
                "titulo": "Alerta! Sensor ativado",
                "data_hora": "2025-10-19 14:30:00"
            }
        }


class SensorAlertResponse(BaseModel):
    """Modelo de resposta incluindo ID gerado"""
    id: int
    sensor_id: str
    titulo: str
    data_hora: datetime
    created_at: datetime
    
    class Config:
        from_attributes = True


class SensorStats(BaseModel):
    """Modelo para estatísticas agregadas"""
    total_alerts: int
    alerts_last_hour: int
    alerts_last_24h: int
    first_alert: Optional[datetime] = None
    last_alert: Optional[datetime] = None

