"""
Operações CRUD assíncronas para o banco de dados
"""
from sqlalchemy import select, func, and_
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timedelta
from typing import List, Optional

from models import SensorAlertDB, SensorAlert


async def create_sensor_alert(db: AsyncSession, alert: SensorAlert) -> SensorAlertDB:
    """
    Criar novo alerta de sensor no banco de dados
    
    Operação assíncrona otimizada para alta concorrência
    """
    # Converter string para datetime
    try:
        data_hora = datetime.strptime(alert.data_hora, '%Y-%m-%d %H:%M:%S')
    except ValueError:
        # Tentar formato alternativo com microsegundos
        try:
            data_hora = datetime.strptime(alert.data_hora, '%Y-%m-%d %H:%M:%S.%f')
        except ValueError:
            # Usar datetime atual se formato inválido
            data_hora = datetime.utcnow()
    
    db_alert = SensorAlertDB(
        sensor_id=alert.sensor_id,
        titulo=alert.titulo,
        data_hora=data_hora
    )
    
    db.add(db_alert)
    await db.flush()
    await db.refresh(db_alert)
    
    return db_alert


async def get_sensor_alerts(
    db: AsyncSession,
    sensor_id: Optional[str] = None,
    titulo: Optional[str] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    limit: int = 100
) -> List[SensorAlertDB]:
    """
    Buscar alertas com filtros opcionais
    
    Suporta filtros por título e período
    """
    query = select(SensorAlertDB)
    
    # Aplicar filtros
    conditions = []
    if sensor_id:
        conditions.append(SensorAlertDB.sensor_id == sensor_id)
    if titulo:
        conditions.append(SensorAlertDB.titulo.ilike(f'%{titulo}%'))
    if start_date:
        conditions.append(SensorAlertDB.data_hora >= start_date)
    if end_date:
        conditions.append(SensorAlertDB.data_hora <= end_date)
    
    if conditions:
        query = query.where(and_(*conditions))
    
    query = query.order_by(SensorAlertDB.data_hora.desc()).limit(limit)
    
    result = await db.execute(query)
    return result.scalars().all()


async def get_sensor_stats(
    db: AsyncSession,
    sensor_id: Optional[str] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None
) -> dict:
    """
    Obter estatísticas agregadas dos alertas
    
    Retorna contagem total, última hora, últimas 24h
    """
    now = datetime.utcnow()
    one_hour_ago = now - timedelta(hours=1)
    one_day_ago = now - timedelta(days=1)
    
    # Total de alertas
    query_total = select(func.count(SensorAlertDB.id))
    if sensor_id:
        query_total = query_total.where(SensorAlertDB.sensor_id == sensor_id)
    if start_date:
        query_total = query_total.where(SensorAlertDB.data_hora >= start_date)
    if end_date:
        query_total = query_total.where(SensorAlertDB.data_hora <= end_date)
    
    result_total = await db.execute(query_total)
    total = result_total.scalar() or 0
    
    # Alertas na última hora
    query_hour = select(func.count(SensorAlertDB.id)).where(
        SensorAlertDB.data_hora >= one_hour_ago
    )
    if sensor_id:
        query_hour = query_hour.where(SensorAlertDB.sensor_id == sensor_id)
    result_hour = await db.execute(query_hour)
    alerts_last_hour = result_hour.scalar() or 0
    
    # Alertas nas últimas 24h
    query_day = select(func.count(SensorAlertDB.id)).where(
        SensorAlertDB.data_hora >= one_day_ago
    )
    if sensor_id:
        query_day = query_day.where(SensorAlertDB.sensor_id == sensor_id)
    result_day = await db.execute(query_day)
    alerts_last_24h = result_day.scalar() or 0
    
    # Primeiro e último alerta
    query_dates = select(
        func.min(SensorAlertDB.data_hora).label('first'),
        func.max(SensorAlertDB.data_hora).label('last')
    )
    if sensor_id:
        query_dates = query_dates.where(SensorAlertDB.sensor_id == sensor_id)
    if start_date:
        query_dates = query_dates.where(SensorAlertDB.data_hora >= start_date)
    if end_date:
        query_dates = query_dates.where(SensorAlertDB.data_hora <= end_date)
    
    result_dates = await db.execute(query_dates)
    dates = result_dates.first()
    
    return {
        "total_alerts": total,
        "alerts_last_hour": alerts_last_hour,
        "alerts_last_24h": alerts_last_24h,
        "first_alert": dates.first if dates else None,
        "last_alert": dates.last if dates else None
    }

