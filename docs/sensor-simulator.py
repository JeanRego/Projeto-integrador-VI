#!/usr/bin/env python3
"""
Simulador de Sensor de Proximidade IoT

Simula sensores de proximidade enviando alertas quando ativados.
Útil para testar o sistema e visualizar o dashboard em tempo real.
"""

import asyncio
import aiohttp
import random
import time
from datetime import datetime

API_URL = "http://localhost:8000/api/sensors/alerts"


class ProximitySensor:
    """Simulador de sensor de proximidade"""
    
    def __init__(self, sensor_id: str):
        self.sensor_id = sensor_id
        self.session = None
        self.active = False
    
    async def generate_alert(self) -> dict:
        """Gera um alerta quando o sensor detecta proximidade"""
        timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
        
        payload = {
            "sensor_id": self.sensor_id,
            "titulo": "Alerta! Sensor ativado",
            "data_hora": timestamp
        }
        
        return payload
    
    async def send_alert(self) -> bool:
        """Envia um alerta para a API"""
        if not self.session:
            self.session = aiohttp.ClientSession()
        
        alert = await self.generate_alert()
        
        try:
            async with self.session.post(API_URL, json=alert) as resp:
                if resp.status == 201:
                    data = await resp.json()
                    print(f"✅ Alerta #{data['id']} enviado | Sensor: {alert['sensor_id']} | {alert['titulo']} | {alert['data_hora']}")
                    return True
                else:
                    print(f"❌ Erro: Status {resp.status}")
                    return False
        except Exception as e:
            print(f"❌ Erro: {e}")
            return False
    
    async def run_continuous(self, min_interval: float = 2.0, max_interval: float = 10.0):
        """
        Executa o sensor continuamente com intervalos aleatórios
        
        Simula detecções aleatórias de proximidade
        """
        print(f"🔌 Sensor iniciado - Enviando alertas a cada {min_interval}-{max_interval}s")
        
        try:
            while True:
                await self.send_alert()
                # Intervalo aleatório entre min e max
                interval = random.uniform(min_interval, max_interval)
                await asyncio.sleep(interval)
        except KeyboardInterrupt:
            print(f"\n🔴 Sensor desligado")
        finally:
            if self.session:
                await self.session.close()
    
    async def run_burst(self, count: int, interval: float = 1.0):
        """
        Envia uma sequência rápida de alertas
        
        Simula detecções múltiplas rápidas
        """
        print(f"🚨 Modo burst: {count} alertas a cada {interval}s")
        
        try:
            for i in range(count):
                success = await self.send_alert()
                if success:
                    print(f"   Progresso: {i+1}/{count}")
                await asyncio.sleep(interval)
        finally:
            if self.session:
                await self.session.close()


async def simulate_normal_operation(duration_minutes: int = 60):
    """
    Simula operação normal do sensor
    
    Args:
        duration_minutes: Duração da simulação em minutos
    """
    print("\n" + "=" * 60)
    print("🏢 SIMULAÇÃO - OPERAÇÃO NORMAL")
    print("=" * 60)
    print(f"Duração: {duration_minutes} minutos")
    print(f"Alertas aleatórios a cada 5-15 segundos\n")
    
    sensor = ProximitySensor("SENSOR-001")
    
    try:
        await asyncio.wait_for(
            sensor.run_continuous(5.0, 15.0),
            timeout=duration_minutes * 60
        )
    except asyncio.TimeoutError:
        print("\n✅ Simulação concluída")
    except KeyboardInterrupt:
        print("\n⚠️  Simulação interrompida")
    finally:
        if sensor.session:
            await sensor.session.close()


async def simulate_high_activity(duration_seconds: int = 60):
    """
    Simula alta atividade (muitas detecções)
    
    Args:
        duration_seconds: Duração em segundos
    """
    print("\n" + "=" * 60)
    print("🔥 SIMULAÇÃO - ALTA ATIVIDADE")
    print("=" * 60)
    print(f"Duração: {duration_seconds}s")
    print(f"Alertas frequentes a cada 0.5-2s\n")
    
    sensor = ProximitySensor("SENSOR-001")
    
    try:
        await asyncio.wait_for(
            sensor.run_continuous(0.5, 2.0),
            timeout=duration_seconds
        )
    except asyncio.TimeoutError:
        print("\n✅ Simulação de alta atividade concluída")
    except KeyboardInterrupt:
        print("\n⚠️  Simulação interrompida")
    finally:
        if sensor.session:
            await sensor.session.close()


async def simulate_burst_event(count: int = 20):
    """
    Simula um evento de burst (detecções rápidas e consecutivas)
    
    Args:
        count: Número de alertas a enviar
    """
    print("\n" + "=" * 60)
    print("💥 SIMULAÇÃO - EVENTO BURST")
    print("=" * 60)
    print(f"Enviando {count} alertas em sequência\n")
    
    sensor = ProximitySensor("SENSOR-001")
    await sensor.run_burst(count, 0.5)


async def test_single_alert():
    """Testa envio de um único alerta"""
    print("\n" + "=" * 60)
    print("🧪 TESTE - ALERTA ÚNICO")
    print("=" * 60 + "\n")
    
    sensor = ProximitySensor("SENSOR-001")
    success = await sensor.send_alert()
    
    if success:
        print("\n✅ Teste concluído com sucesso")
    else:
        print("\n❌ Teste falhou")
    
    if sensor.session:
        await sensor.session.close()


async def check_api_health():
    """Verifica se a API está acessível"""
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get("http://localhost:8000/health") as resp:
                if resp.status == 200:
                    data = await resp.json()
                    print("✅ API está saudável")
                    print(f"   Status: {data.get('status')}")
                    print(f"   Database: {data.get('database')}")
                    print(f"   Elasticsearch: {data.get('elasticsearch')}")
                    return True
                else:
                    print(f"❌ API respondeu com status {resp.status}")
                    return False
    except Exception as e:
        print(f"❌ Erro ao conectar com a API: {e}")
        print("   Certifique-se de que a API está rodando em http://localhost:8000")
        return False


async def main():
    """Menu principal"""
    print("=" * 60)
    print("🤖 SIMULADOR DE SENSOR DE PROXIMIDADE IoT")
    print("=" * 60)
    
    # Verificar health da API
    if not await check_api_health():
        print("\n⚠️  API não disponível. Certifique-se de que a aplicação está rodando.")
        return
    
    print("\nModos de simulação:")
    print("1. Operação normal (5-15s entre alertas, 60 min)")
    print("2. Alta atividade (0.5-2s entre alertas, 60s)")
    print("3. Evento burst (20 alertas rápidos)")
    print("4. Teste único (1 alerta)")
    print("5. Contínuo (até interromper)")
    print("6. Personalizado")
    
    choice = input("\nEscolha o modo [1-6]: ").strip()
    
    try:
        if choice == "1":
            await simulate_normal_operation(60)
        elif choice == "2":
            await simulate_high_activity(60)
        elif choice == "3":
            await simulate_burst_event(20)
        elif choice == "4":
            await test_single_alert()
        elif choice == "5":
            print("\n🔄 Modo contínuo ativado (Ctrl+C para parar)\n")
            await simulate_normal_operation(999999)
        elif choice == "6":
            print("\nOpções personalizadas:")
            print("a) Normal com duração custom")
            print("b) Alta atividade com duração custom")
            print("c) Burst com quantidade custom")
            
            sub_choice = input("Escolha [a-c]: ").strip()
            
            if sub_choice == "a":
                duration = int(input("Duração (minutos): "))
                await simulate_normal_operation(duration)
            elif sub_choice == "b":
                duration = int(input("Duração (segundos): "))
                await simulate_high_activity(duration)
            elif sub_choice == "c":
                count = int(input("Número de alertas: "))
                await simulate_burst_event(count)
        else:
            print("Opção inválida")
    except KeyboardInterrupt:
        print("\n\n👋 Simulação encerrada")


if __name__ == "__main__":
    asyncio.run(main())
