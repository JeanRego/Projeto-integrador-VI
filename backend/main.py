"""
Plataforma IoT - API Backend
FastAPI com suporte assíncrono para sensores de proximidade
"""
from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from datetime import datetime, timedelta
from typing import List, Optional
import uvicorn

from models import SensorAlert, SensorAlertResponse, SensorStats
from database import engine, get_db, Base, SessionLocal
from elasticsearch_client import es_client, index_sensor_alert
from crud import create_sensor_alert, get_sensor_alerts, get_sensor_stats

# Lifespan context manager para inicialização e limpeza
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Criar tabelas do banco de dados
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    print("✅ Database initialized")
    print("✅ Application started")
    
    yield
    
    # Shutdown
    await engine.dispose()
    print("✅ Application shutdown complete")


app = FastAPI(
    title="IoT Sensor Platform API - Sensores de Proximidade",
    description="API escalável para coleta e processamento de alertas de sensores de proximidade",
    version="1.0.0",
    lifespan=lifespan
)

# Configuração CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em produção, especificar domínios permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Endpoint de health check"""
    return {
        "status": "online",
        "service": "IoT Sensor Platform - Proximidade",
        "timestamp": datetime.utcnow().isoformat()
    }


@app.get("/health")
async def health_check():
    """Health check detalhado para monitoramento"""
    try:
        # Verificar conexão com Elasticsearch
        es_healthy = await es_client.ping()
        
        return {
            "status": "healthy",
            "database": "connected",
            "elasticsearch": "connected" if es_healthy else "disconnected",
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        return {
            "status": "degraded",
            "error": str(e),
            "timestamp": datetime.utcnow().isoformat()
        }


@app.post("/api/sensors/alerts", response_model=SensorAlertResponse, status_code=status.HTTP_201_CREATED)
async def create_alert(alert: SensorAlert, db: SessionLocal = Depends(get_db)):
    """
    Endpoint para receber alertas de sensores de proximidade
    
    Payload esperado:
    {
        "titulo": "Alerta! Sensor ativado",
        "data_hora": "2025-10-19 14:30:00"
    }
    
    Suporta alta concorrência através de operações assíncronas
    Armazena dados no PostgreSQL e indexa no Elasticsearch
    """
    try:
        # Inserção assíncrona no banco de dados
        db_alert = await create_sensor_alert(db, alert)
        
        # Indexação assíncrona no Elasticsearch (não bloqueante)
        await index_sensor_alert(
            sensor_id=alert.sensor_id,
            titulo=alert.titulo,
            data_hora=db_alert.data_hora
        )
        
        return db_alert
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro ao processar alerta: {str(e)}"
        )


@app.post("/api/sensors/alerts/batch", status_code=status.HTTP_201_CREATED)
async def create_alerts_batch(alerts: List[SensorAlert], db: SessionLocal = Depends(get_db)):
    """
    Endpoint para receber múltiplos alertas de uma vez
    
    Otimizado para cenários de alta carga
    """
    try:
        results = []
        for alert in alerts:
            db_alert = await create_sensor_alert(db, alert)
            results.append(db_alert)
            
            # Indexar no Elasticsearch
            await index_sensor_alert(
                sensor_id=alert.sensor_id,
                titulo=alert.titulo,
                data_hora=db_alert.data_hora
            )
        
        return {
            "status": "success",
            "count": len(results),
            "message": f"{len(results)} alertas processados com sucesso"
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro ao processar alertas em batch: {str(e)}"
        )


@app.get("/api/sensors/alerts", response_model=List[SensorAlertResponse])
async def get_alerts(
    sensor_id: Optional[str] = None,
    titulo: Optional[str] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    limit: int = 100,
    db: SessionLocal = Depends(get_db)
):
    """
    Consultar alertas com filtros
    
    Suporta filtros por sensor_id, título e período
    """
    alerts = await get_sensor_alerts(
        db,
        sensor_id=sensor_id,
        titulo=titulo,
        start_date=start_date,
        end_date=end_date,
        limit=limit
    )
    return alerts


@app.get("/api/sensors/stats")
async def get_stats(
    sensor_id: Optional[str] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    db: SessionLocal = Depends(get_db)
):
    """
    Obter estatísticas agregadas dos sensores
    
    Retorna métricas como total de alertas, alertas na última hora, últimas 24h
    Filtre por sensor_id para estatísticas de um sensor específico
    """
    stats = await get_sensor_stats(
        db,
        sensor_id=sensor_id,
        start_date=start_date,
        end_date=end_date
    )
    return stats


@app.get("/api/sensors/list")
async def list_sensors(db: SessionLocal = Depends(get_db)):
    """
    Listar todos os sensores únicos e suas estatísticas
    
    Retorna lista de sensores com contagens de alertas
    """
    from sqlalchemy import func, distinct, select as sql_select
    from models import SensorAlertDB
    
    # Buscar sensores únicos com contagem de alertas
    query = sql_select(
        SensorAlertDB.sensor_id,
        func.count(SensorAlertDB.id).label('total_alerts'),
        func.max(SensorAlertDB.data_hora).label('last_alert')
    ).group_by(SensorAlertDB.sensor_id).order_by(func.count(SensorAlertDB.id).desc())
    
    result = await db.execute(query)
    sensors = result.all()
    
    sensor_list = [
        {
            "sensor_id": sensor.sensor_id,
            "total_alerts": sensor.total_alerts,
            "last_alert": sensor.last_alert
        }
        for sensor in sensors
    ]
    
    return {
        "total_sensors": len(sensor_list),
        "sensors": sensor_list
    }


@app.get("/api/sensors/alerts/recent")
async def get_recent_alerts(
    minutes: int = 60,
    db: SessionLocal = Depends(get_db)
):
    """
    Obter alertas recentes dos últimos X minutos
    
    Útil para visualização em tempo real
    """
    start_date = datetime.utcnow() - timedelta(minutes=minutes)
    alerts = await get_sensor_alerts(
        db,
        start_date=start_date,
        limit=200
    )
    
    return {
        "period_minutes": minutes,
        "count": len(alerts),
        "alerts": alerts
    }


@app.get("/api/sensors/elasticsearch/search")
async def search_elasticsearch(
    query: str = "",
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    size: int = 100
):
    """
    Busca avançada usando Elasticsearch
    
    Permite consultas complexas e análises históricas
    """
    try:
        # Construir query do Elasticsearch
        must_clauses = []
        
        if query:
            must_clauses.append({
                "match": {
                    "titulo": {
                        "query": query,
                        "fuzziness": "AUTO"
                    }
                }
            })
        
        if start_date or end_date:
            range_query = {"range": {"data_hora": {}}}
            if start_date:
                range_query["range"]["data_hora"]["gte"] = start_date
            if end_date:
                range_query["range"]["data_hora"]["lte"] = end_date
            must_clauses.append(range_query)
        
        search_query = {
            "query": {
                "bool": {
                    "must": must_clauses if must_clauses else [{"match_all": {}}]
                }
            },
            "size": size,
            "sort": [{"data_hora": {"order": "desc"}}]
        }
        
        response = await es_client.search(
            index="sensor-alerts",
            body=search_query
        )
        
        return {
            "total": response["hits"]["total"]["value"],
            "results": [hit["_source"] for hit in response["hits"]["hits"]]
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro na busca Elasticsearch: {str(e)}"
        )


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        workers=4  # Múltiplos workers para alta concorrência
    )
