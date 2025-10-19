#!/usr/bin/env python3
"""
Script para adicionar 100 registros de alertas com datas e horários aleatórios
em 3 sensores diferentes.

Uso:
    python add_random_alerts.py

Requisitos:
    - requests
    - datetime
    - random
"""

import requests
import random
from datetime import datetime, timedelta
import time
import json

# Configurações
API_BASE_URL = "http://localhost:8000"
ENDPOINT = "/api/sensors/alerts"

# Lista de sensores
SENSORS = [
    "SENSOR-001",
    "SENSOR-002", 
    "SENSOR-003"
]

# Lista de títulos de alertas variados
ALERT_TITLES = [
    "Alerta! Sensor ativado",
    "Movimento detectado",
    "Objeto próximo identificado",
    "Sensor de proximidade ativado",
    "Presença detectada",
    "Alerta de segurança",
    "Sensor acionado",
    "Detecção de movimento",
    "Alerta de proximidade",
    "Sensor ativo"
]

def generate_random_datetime():
    """
    Gera uma data e hora aleatória nos últimos 30 dias
    """
    now = datetime.now()
    # Últimos 30 dias
    start_date = now - timedelta(days=30)
    
    # Gera timestamp aleatório entre start_date e now
    random_timestamp = start_date + timedelta(
        seconds=random.randint(0, int((now - start_date).total_seconds()))
    )
    
    return random_timestamp.strftime("%Y-%m-%d %H:%M:%S")

def create_alert_data():
    """
    Cria dados de alerta aleatórios
    """
    return {
        "sensor_id": random.choice(SENSORS),
        "titulo": random.choice(ALERT_TITLES),
        "data_hora": generate_random_datetime()
    }

def send_alert(alert_data):
    """
    Envia um alerta para a API
    """
    try:
        response = requests.post(
            f"{API_BASE_URL}{ENDPOINT}",
            headers={
                "accept": "application/json",
                "Content-Type": "application/json"
            },
            json=alert_data,
            timeout=10
        )
        
        if response.status_code == 201:
            return True, response.json()
        else:
            return False, f"Erro HTTP {response.status_code}: {response.text}"
            
    except requests.exceptions.RequestException as e:
        return False, f"Erro de conexão: {str(e)}"

def main():
    """
    Função principal que adiciona 100 alertas aleatórios
    """
    print("🚀 Iniciando adição de 100 alertas aleatórios...")
    print(f"📡 API: {API_BASE_URL}{ENDPOINT}")
    print(f"🔧 Sensores: {', '.join(SENSORS)}")
    print("-" * 50)
    
    success_count = 0
    error_count = 0
    errors = []
    
    # Estatísticas por sensor
    sensor_stats = {sensor: 0 for sensor in SENSORS}
    
    for i in range(100):
        # Gerar dados aleatórios
        alert_data = create_alert_data()
        
        # Enviar alerta
        success, result = send_alert(alert_data)
        
        if success:
            success_count += 1
            sensor_stats[alert_data["sensor_id"]] += 1
            print(f"✅ [{i+1:3d}/100] {alert_data['sensor_id']} - {alert_data['data_hora']} - {alert_data['titulo']}")
        else:
            error_count += 1
            errors.append(f"Erro {i+1}: {result}")
            print(f"❌ [{i+1:3d}/100] ERRO: {result}")
        
        # Pequena pausa para não sobrecarregar a API
        time.sleep(0.1)
    
    # Relatório final
    print("\n" + "=" * 50)
    print("📊 RELATÓRIO FINAL")
    print("=" * 50)
    print(f"✅ Sucessos: {success_count}")
    print(f"❌ Erros: {error_count}")
    print(f"📈 Taxa de sucesso: {(success_count/100)*100:.1f}%")
    
    print("\n📊 Estatísticas por sensor:")
    for sensor, count in sensor_stats.items():
        print(f"  {sensor}: {count} alertas")
    
    if errors:
        print(f"\n❌ Erros encontrados ({len(errors)}):")
        for error in errors[:5]:  # Mostra apenas os primeiros 5 erros
            print(f"  - {error}")
        if len(errors) > 5:
            print(f"  ... e mais {len(errors) - 5} erros")

def test_api_connection():
    """
    Testa se a API está acessível
    """
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            print("✅ API está acessível")
            return True
        else:
            print(f"❌ API retornou status {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Não foi possível conectar à API: {str(e)}")
        return False

if __name__ == "__main__":
    print("🔍 Testando conexão com a API...")
    
    if test_api_connection():
        print()
        main()
    else:
        print("\n❌ Não foi possível conectar à API. Verifique se o servidor está rodando em http://localhost:8000")
        print("💡 Para iniciar o servidor, execute: docker-compose up -d")
