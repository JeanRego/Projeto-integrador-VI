#!/usr/bin/env python3
"""
Exemplo de Integração - Sensor de Proximidade com a Plataforma IoT

Este arquivo demonstra como integrar um sensor de proximidade real
com a plataforma IoT desenvolvida.

Use este código como base para seu próprio sensor.
"""

import requests
import time
from datetime import datetime
import logging

# Configuração
API_URL = "http://localhost:8000/api/sensors/alerts"
RETRY_ATTEMPTS = 3
RETRY_DELAY = 2  # segundos

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class SensorIntegration:
    """Classe para integração do sensor com a API"""
    
    def __init__(self, sensor_id: str, api_url: str = API_URL):
        self.sensor_id = sensor_id
        self.api_url = api_url
        self.session = requests.Session()
        self.session.headers.update({'Content-Type': 'application/json'})
    
    def enviar_alerta(self, titulo: str = "Alerta! Sensor ativado") -> bool:
        """
        Envia um alerta para a plataforma IoT
        
        Args:
            titulo: Título do alerta
            
        Returns:
            bool: True se enviado com sucesso, False caso contrário
        """
        # Gerar timestamp no formato correto
        timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
        
        # Payload EXATO esperado pela API
        payload = {
            "sensor_id": self.sensor_id,
            "titulo": titulo,
            "data_hora": timestamp
        }
        
        # Tentar enviar com retry
        for attempt in range(RETRY_ATTEMPTS):
            try:
                response = self.session.post(self.api_url, json=payload)
                
                if response.status_code == 201:
                    data = response.json()
                    logger.info(f"✅ Alerta enviado com sucesso! ID: {data['id']}")
                    return True
                else:
                    logger.warning(f"⚠️  Tentativa {attempt + 1}: Status {response.status_code}")
                    
            except requests.exceptions.ConnectionError:
                logger.error(f"❌ Erro de conexão. Tentativa {attempt + 1}/{RETRY_ATTEMPTS}")
                
            except Exception as e:
                logger.error(f"❌ Erro inesperado: {e}")
            
            # Aguardar antes de tentar novamente
            if attempt < RETRY_ATTEMPTS - 1:
                time.sleep(RETRY_DELAY)
        
        logger.error("❌ Falha ao enviar alerta após todas as tentativas")
        return False
    
    def verificar_api_disponivel(self) -> bool:
        """
        Verifica se a API está disponível
        
        Returns:
            bool: True se API está acessível
        """
        try:
            health_url = self.api_url.replace('/api/sensors/alerts', '/health')
            response = self.session.get(health_url, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                logger.info(f"✅ API disponível - Status: {data.get('status')}")
                return True
            else:
                logger.warning(f"⚠️  API respondeu com status {response.status_code}")
                return False
                
        except Exception as e:
            logger.error(f"❌ API não disponível: {e}")
            return False


# ============================================================================
# EXEMPLO 1: Uso Simples
# ============================================================================

def exemplo_simples():
    """Exemplo mais simples possível"""
    print("\n" + "="*60)
    print("EXEMPLO 1: Uso Simples")
    print("="*60)
    
    sensor = SensorIntegration(sensor_id="SENSOR-001")
    
    # Verificar se API está disponível
    if not sensor.verificar_api_disponivel():
        print("❌ API não está disponível. Inicie a plataforma primeiro:")
        print("   docker compose up -d")
        return
    
    # Enviar um alerta
    sucesso = sensor.enviar_alerta()
    
    if sucesso:
        print("✅ Alerta enviado com sucesso!")
    else:
        print("❌ Falha ao enviar alerta")


# ============================================================================
# EXEMPLO 2: Loop Contínuo (Sensor Real)
# ============================================================================

def exemplo_sensor_continuo():
    """Exemplo de sensor rodando continuamente"""
    print("\n" + "="*60)
    print("EXEMPLO 2: Sensor Contínuo")
    print("="*60)
    print("Pressione Ctrl+C para parar\n")
    
    sensor = SensorIntegration(sensor_id="SENSOR-001")
    
    # Verificar API antes de iniciar
    if not sensor.verificar_api_disponivel():
        print("❌ API não disponível")
        return
    
    print("🔌 Sensor iniciado - Aguardando detecções...")
    
    try:
        while True:
            # AQUI: Substitua por lógica real do seu sensor
            # Exemplo: detectou = seu_sensor.detectar_proximidade()
            detectou = True  # Simulação
            
            if detectou:
                logger.info("🚨 Proximidade detectada!")
                sensor.enviar_alerta()
                
                # Aguardar um pouco para evitar múltiplos alertas
                time.sleep(2)
            
            # Pequeno delay entre verificações
            time.sleep(0.1)
            
    except KeyboardInterrupt:
        print("\n🛑 Sensor desligado pelo usuário")


# ============================================================================
# EXEMPLO 3: Com GPIO (Raspberry Pi)
# ============================================================================

def exemplo_com_gpio():
    """
    Exemplo de integração com GPIO (Raspberry Pi)
    
    NOTA: Requer biblioteca RPi.GPIO instalada
    """
    print("\n" + "="*60)
    print("EXEMPLO 3: Integração com GPIO (Raspberry Pi)")
    print("="*60)
    
    try:
        import RPi.GPIO as GPIO
    except ImportError:
        print("❌ RPi.GPIO não instalado. Este exemplo requer Raspberry Pi.")
        print("   Para instalar: pip install RPi.GPIO")
        return
    
    # Configuração do GPIO
    SENSOR_PIN = 17  # GPIO17 - Ajuste conforme seu sensor
    
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(SENSOR_PIN, GPIO.IN)
    
    sensor = SensorIntegration(sensor_id="SENSOR-001")
    
    print(f"🔌 Sensor configurado no GPIO {SENSOR_PIN}")
    print("Aguardando detecções...\n")
    
    try:
        while True:
            # Ler estado do sensor
            if GPIO.input(SENSOR_PIN) == GPIO.HIGH:
                logger.info("🚨 Proximidade detectada!")
                sensor.enviar_alerta()
                
                # Debounce - aguardar 2 segundos
                time.sleep(2)
            
            time.sleep(0.1)
            
    except KeyboardInterrupt:
        print("\n🛑 Sensor desligado")
    finally:
        GPIO.cleanup()


# ============================================================================
# EXEMPLO 4: Com diferentes tipos de alertas
# ============================================================================

def exemplo_tipos_alertas():
    """Exemplo com diferentes tipos de alertas"""
    print("\n" + "="*60)
    print("EXEMPLO 4: Diferentes Tipos de Alertas")
    print("="*60)
    
    sensor = SensorIntegration(sensor_id="SENSOR-001")
    
    # Diferentes contextos/títulos de alerta
    alertas = [
        "Alerta! Sensor ativado",
        "Detecção de movimento",
        "Presença identificada",
        "Acesso não autorizado",
    ]
    
    for i, titulo in enumerate(alertas, 1):
        print(f"\n{i}. Enviando: {titulo}")
        sensor.enviar_alerta(titulo=titulo)
        time.sleep(1)  # Aguardar entre alertas


# ============================================================================
# EXEMPLO 5: Com tratamento de erros robusto
# ============================================================================

def exemplo_robusto():
    """Exemplo com tratamento de erros completo"""
    print("\n" + "="*60)
    print("EXEMPLO 5: Integração Robusta")
    print("="*60)
    
    sensor = SensorIntegration(sensor_id="SENSOR-001")
    alertas_enviados = 0
    falhas = 0
    
    try:
        while True:
            # Simular detecção
            time.sleep(random.randint(2, 5))
            
            # Tentar enviar alerta
            sucesso = sensor.enviar_alerta()
            
            if sucesso:
                alertas_enviados += 1
            else:
                falhas += 1
            
            # Log de estatísticas a cada 10 tentativas
            if (alertas_enviados + falhas) % 10 == 0:
                taxa_sucesso = (alertas_enviados / (alertas_enviados + falhas)) * 100
                logger.info(f"📊 Estatísticas: {alertas_enviados} enviados, {falhas} falhas ({taxa_sucesso:.1f}% sucesso)")
            
    except KeyboardInterrupt:
        print(f"\n📊 Resumo Final:")
        print(f"   Alertas enviados: {alertas_enviados}")
        print(f"   Falhas: {falhas}")


# ============================================================================
# MAIN - Menu de Exemplos
# ============================================================================

def main():
    """Menu principal"""
    print("\n" + "="*60)
    print("🤖 EXEMPLOS DE INTEGRAÇÃO - SENSOR DE PROXIMIDADE")
    print("="*60)
    
    print("\nEscolha um exemplo:")
    print("1. Uso simples (um alerta)")
    print("2. Sensor contínuo (loop)")
    print("3. Com GPIO (Raspberry Pi)")
    print("4. Diferentes tipos de alertas")
    print("5. Integração robusta com estatísticas")
    
    escolha = input("\nEscolha [1-5]: ").strip()
    
    exemplos = {
        '1': exemplo_simples,
        '2': exemplo_sensor_continuo,
        '3': exemplo_com_gpio,
        '4': exemplo_tipos_alertas,
        '5': exemplo_robusto,
    }
    
    funcao = exemplos.get(escolha)
    
    if funcao:
        funcao()
    else:
        print("❌ Opção inválida")


if __name__ == "__main__":
    # Importações adicionais para exemplos
    import random
    
    main()

