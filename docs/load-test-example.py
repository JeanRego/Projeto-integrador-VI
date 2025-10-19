#!/usr/bin/env python3
"""
Script de Teste de Carga para a Plataforma IoT

Envia múltiplas requisições em paralelo para testar a escalabilidade
e performance do sistema.
"""

import asyncio
import aiohttp
import random
import time
from datetime import datetime
from typing import List, Dict

API_URL = "http://localhost:8000"
LOCATIONS = [
    "Entrada Principal",
    "Saída Lateral",
    "Corredor A",
    "Corredor B",
    "Estacionamento",
    "Recepção"
]
READING_TYPES = ["entrada", "saida", "movimento"]


async def send_reading(session: aiohttp.ClientSession, sensor_id: int) -> Dict:
    """Envia uma leitura de sensor para a API"""
    data = {
        "sensor_id": f"SENSOR-{sensor_id:03d}",
        "location": random.choice(LOCATIONS),
        "reading_type": random.choice(READING_TYPES),
        "value": random.uniform(0, 10),
        "timestamp": datetime.utcnow().isoformat()
    }
    
    try:
        async with session.post(f"{API_URL}/api/sensors/readings", json=data) as resp:
            if resp.status == 201:
                return {"success": True, "data": await resp.json()}
            else:
                return {"success": False, "error": f"Status {resp.status}"}
    except Exception as e:
        return {"success": False, "error": str(e)}


async def send_batch_readings(session: aiohttp.ClientSession, batch_size: int) -> Dict:
    """Envia múltiplas leituras em uma única requisição"""
    readings = []
    for i in range(batch_size):
        readings.append({
            "sensor_id": f"SENSOR-{random.randint(1, 50):03d}",
            "location": random.choice(LOCATIONS),
            "reading_type": random.choice(READING_TYPES),
            "value": random.uniform(0, 10)
        })
    
    try:
        async with session.post(f"{API_URL}/api/sensors/readings/batch", json=readings) as resp:
            if resp.status == 201:
                return {"success": True, "data": await resp.json()}
            else:
                return {"success": False, "error": f"Status {resp.status}"}
    except Exception as e:
        return {"success": False, "error": str(e)}


async def load_test_single_requests(num_requests: int, concurrent: int = 100):
    """
    Teste de carga com requisições individuais
    
    Args:
        num_requests: Número total de requisições
        concurrent: Número de requisições simultâneas
    """
    print(f"\n🚀 Iniciando teste de carga: {num_requests} requisições individuais")
    print(f"   Concorrência: {concurrent} requisições simultâneas\n")
    
    start_time = time.time()
    success_count = 0
    error_count = 0
    
    async with aiohttp.ClientSession() as session:
        for batch_start in range(0, num_requests, concurrent):
            batch_end = min(batch_start + concurrent, num_requests)
            tasks = [
                send_reading(session, random.randint(1, 50))
                for _ in range(batch_end - batch_start)
            ]
            
            results = await asyncio.gather(*tasks)
            
            for result in results:
                if result["success"]:
                    success_count += 1
                else:
                    error_count += 1
            
            # Progresso
            progress = (batch_end / num_requests) * 100
            print(f"   Progresso: {progress:.1f}% ({batch_end}/{num_requests})")
    
    elapsed = time.time() - start_time
    
    print(f"\n📊 Resultados:")
    print(f"   Tempo total: {elapsed:.2f}s")
    print(f"   Requisições/segundo: {num_requests/elapsed:.2f}")
    print(f"   Sucessos: {success_count}")
    print(f"   Erros: {error_count}")
    print(f"   Taxa de sucesso: {(success_count/num_requests)*100:.2f}%")


async def load_test_batch_requests(num_batches: int, batch_size: int = 100):
    """
    Teste de carga com requisições em batch
    
    Args:
        num_batches: Número de batches a enviar
        batch_size: Tamanho de cada batch
    """
    print(f"\n🚀 Iniciando teste de carga: {num_batches} batches de {batch_size} leituras")
    print(f"   Total: {num_batches * batch_size} leituras\n")
    
    start_time = time.time()
    success_count = 0
    error_count = 0
    
    async with aiohttp.ClientSession() as session:
        tasks = [send_batch_readings(session, batch_size) for _ in range(num_batches)]
        results = await asyncio.gather(*tasks)
        
        for result in results:
            if result["success"]:
                success_count += 1
            else:
                error_count += 1
    
    elapsed = time.time() - start_time
    total_readings = num_batches * batch_size
    
    print(f"\n📊 Resultados:")
    print(f"   Tempo total: {elapsed:.2f}s")
    print(f"   Leituras/segundo: {total_readings/elapsed:.2f}")
    print(f"   Batches enviados: {num_batches}")
    print(f"   Sucessos: {success_count}")
    print(f"   Erros: {error_count}")
    print(f"   Taxa de sucesso: {(success_count/num_batches)*100:.2f}%")


async def stress_test(duration_seconds: int = 60, rps: int = 100):
    """
    Teste de stress contínuo
    
    Args:
        duration_seconds: Duração do teste em segundos
        rps: Requisições por segundo alvo
    """
    print(f"\n🔥 Iniciando teste de stress")
    print(f"   Duração: {duration_seconds}s")
    print(f"   Taxa alvo: {rps} req/s\n")
    
    start_time = time.time()
    success_count = 0
    error_count = 0
    interval = 1.0 / rps
    
    async with aiohttp.ClientSession() as session:
        while time.time() - start_time < duration_seconds:
            task_start = time.time()
            
            result = await send_reading(session, random.randint(1, 50))
            
            if result["success"]:
                success_count += 1
            else:
                error_count += 1
            
            # Aguardar para manter a taxa
            elapsed = time.time() - task_start
            if elapsed < interval:
                await asyncio.sleep(interval - elapsed)
            
            # Status a cada 5 segundos
            if int(time.time() - start_time) % 5 == 0:
                current_elapsed = time.time() - start_time
                current_rps = success_count / current_elapsed
                print(f"   {current_elapsed:.0f}s - RPS: {current_rps:.2f} | Sucessos: {success_count} | Erros: {error_count}")
    
    elapsed = time.time() - start_time
    
    print(f"\n📊 Resultados:")
    print(f"   Tempo total: {elapsed:.2f}s")
    print(f"   Requisições/segundo: {success_count/elapsed:.2f}")
    print(f"   Sucessos: {success_count}")
    print(f"   Erros: {error_count}")
    print(f"   Taxa de sucesso: {(success_count/(success_count+error_count))*100:.2f}%")


async def check_health():
    """Verifica o health da API antes dos testes"""
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(f"{API_URL}/health") as resp:
                if resp.status == 200:
                    data = await resp.json()
                    print("✅ API está saudável")
                    print(f"   Status: {data.get('status')}")
                    print(f"   Database: {data.get('database')}")
                    print(f"   Elasticsearch: {data.get('elasticsearch')}")
                    return True
                else:
                    print("❌ API não está respondendo corretamente")
                    return False
    except Exception as e:
        print(f"❌ Erro ao conectar com a API: {e}")
        return False


async def main():
    """Menu principal"""
    print("=" * 60)
    print("🧪 TESTE DE CARGA - PLATAFORMA IOT")
    print("=" * 60)
    
    # Verificar health da API
    if not await check_health():
        print("\n⚠️  API não disponível. Certifique-se de que a aplicação está rodando.")
        return
    
    print("\nEscolha o tipo de teste:")
    print("1. Requisições individuais (padrão: 1000 req)")
    print("2. Requisições em batch (padrão: 10 batches de 100)")
    print("3. Teste de stress (padrão: 60s @ 100 req/s)")
    print("4. Teste completo (todos os acima)")
    print("5. Personalizado")
    
    choice = input("\nOpção [1-5]: ").strip()
    
    if choice == "1":
        await load_test_single_requests(1000, 100)
    elif choice == "2":
        await load_test_batch_requests(10, 100)
    elif choice == "3":
        await stress_test(60, 100)
    elif choice == "4":
        await load_test_single_requests(1000, 100)
        await asyncio.sleep(2)
        await load_test_batch_requests(10, 100)
        await asyncio.sleep(2)
        await stress_test(60, 100)
    elif choice == "5":
        test_type = input("Tipo (single/batch/stress): ").strip()
        if test_type == "single":
            num = int(input("Número de requisições: "))
            conc = int(input("Concorrência: "))
            await load_test_single_requests(num, conc)
        elif test_type == "batch":
            num = int(input("Número de batches: "))
            size = int(input("Tamanho do batch: "))
            await load_test_batch_requests(num, size)
        elif test_type == "stress":
            duration = int(input("Duração (segundos): "))
            rps = int(input("Requisições/segundo: "))
            await stress_test(duration, rps)
    else:
        print("Opção inválida")


if __name__ == "__main__":
    asyncio.run(main())

