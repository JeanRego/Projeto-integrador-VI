"""
Cliente Elasticsearch para indexação e busca de alertas de sensores
"""
from elasticsearch import AsyncElasticsearch
from datetime import datetime
from typing import Optional
import os

# Configuração do Elasticsearch
ELASTICSEARCH_URL = os.getenv("ELASTICSEARCH_URL", "http://elasticsearch:9200")

# Cliente assíncrono do Elasticsearch
es_client = AsyncElasticsearch([ELASTICSEARCH_URL])

# Nome do índice
INDEX_NAME = "sensor-alerts"


async def create_index_if_not_exists():
    """
    Criar índice no Elasticsearch se não existir
    
    Define mappings otimizados para alertas de sensores
    """
    if not await es_client.indices.exists(index=INDEX_NAME):
        mapping = {
            "mappings": {
                "properties": {
                    "sensor_id": {"type": "keyword"},
                    "titulo": {"type": "text", "fields": {"keyword": {"type": "keyword"}}},
                    "data_hora": {"type": "date"}
                }
            },
            "settings": {
                "number_of_shards": 3,
                "number_of_replicas": 1,
                "refresh_interval": "5s"
            }
        }
        
        await es_client.indices.create(index=INDEX_NAME, body=mapping)
        print(f"✅ Índice '{INDEX_NAME}' criado no Elasticsearch")


async def index_sensor_alert(
    sensor_id: str,
    titulo: str,
    data_hora: datetime
):
    """
    Indexar alerta de sensor no Elasticsearch
    
    Operação assíncrona para não bloquear a API
    """
    try:
        await create_index_if_not_exists()
        
        document = {
            "sensor_id": sensor_id,
            "titulo": titulo,
            "data_hora": data_hora.isoformat()
        }
        
        await es_client.index(
            index=INDEX_NAME,
            document=document
        )
    except Exception as e:
        print(f"❌ Erro ao indexar no Elasticsearch: {e}")
        # Não propagar erro para não afetar a operação principal


async def search_sensor_alerts(
    query: Optional[str] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    size: int = 100
):
    """
    Buscar alertas no Elasticsearch
    
    Suporta filtros e agregações complexas
    """
    must_clauses = []
    
    if query:
        must_clauses.append({"match": {"titulo": query}})
    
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
    
    response = await es_client.search(index=INDEX_NAME, body=search_query)
    return response


async def close_elasticsearch():
    """Fechar conexão com Elasticsearch"""
    await es_client.close()

